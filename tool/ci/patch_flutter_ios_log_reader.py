"""Backport Flutter's simulator log-readiness barrier on hosted macOS only.

Upstream: https://github.com/flutter/flutter/pull/193142
Commit: c3ed85ef987759ee54a6bce275490cde2a238dc1
Adapt the readiness edits to 3.41.9's DeviceLogReader without its later refactor.
Remove this helper when the selected SDK contains and validates the upstream fix.
"""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

FLUTTER_VERSION = "3.41.9"
FRAMEWORK_REVISION = "00b0c91f06209d9e4a41f71b7a512d6eb3b9c694"
SOURCE_SHA256 = "0ee46405f3d6e1533192e0df28b5da222648ed66272b554e98d7cebb1db539e8"
UPSTREAM_COMMIT = "c3ed85ef987759ee54a6bce275490cde2a238dc1"
SOURCE_PATH = Path("packages/flutter_tools/lib/src/ios/simulators.dart")
CACHE_FILES = ("flutter_tools.snapshot", "flutter_tools.stamp")

# Match complete, unique contexts in the pinned source. No network access or
# fuzzy matching is used when applying this patch.
REPLACEMENTS = (
    (
        "  final _logReaders = <IOSApp?, DeviceLogReader>{};\n",
        "  final _logReaders = <IOSApp?, _IOSSimulatorLogReader>{};\n",
    ),
    (
        """    ProtocolDiscovery? vmServiceDiscovery;
    if (debuggingOptions.debuggingEnabled) {
      vmServiceDiscovery = ProtocolDiscovery.vmService(
        getLogReader(app: package),
        ipv6: debuggingOptions.ipv6,
        hostPort: debuggingOptions.hostVmServicePort,
        devicePort: debuggingOptions.deviceVmServicePort,
        logger: globals.logger,
      );
    }

    // Launch the updated application in the simulator.
""",
        """    ProtocolDiscovery? vmServiceDiscovery;
    if (debuggingOptions.debuggingEnabled) {
      final _IOSSimulatorLogReader logReader = getLogReader(app: package);
      vmServiceDiscovery = ProtocolDiscovery.vmService(
        logReader,
        ipv6: debuggingOptions.ipv6,
        hostPort: debuggingOptions.hostVmServicePort,
        devicePort: debuggingOptions.deviceVmServicePort,
        logger: globals.logger,
      );
      globals.printTrace('[qfli-ios-log-reader] waiting for log stream before launch');
      const warningDelay = Duration(seconds: 30);
      final timer = Timer(warningDelay, () {
        globals.printError(
          'The iOS simulator log stream did not start after ${warningDelay.inSeconds} seconds. '
          'This is taking much longer than expected...',
        );
      });
      await logReader._ready.future;
      timer.cancel();
      globals.printTrace('[qfli-ios-log-reader] readiness wait completed');
    }

    // Launch the updated application in the simulator.
""",
    ),
    (
        "  DeviceLogReader getLogReader({covariant IOSApp? app, bool includePastLogs = false}) {\n",
        "  _IOSSimulatorLogReader getLogReader({covariant IOSApp? app, bool includePastLogs = false}) {\n",
    ),
    (
        """  late final _linesController = StreamController<String>.broadcast(
    onListen: _start,
    onCancel: _stop,
  );

  // We log from two files: the device and the system log.
""",
        """  late final _linesController = StreamController<String>.broadcast(
    onListen: _start,
    onCancel: _stop,
  );

  // Each listener waits for its first stdout line or its log process to exit.
  var _ready = Completer<void>();

  // We log from two files: the device and the system log.
""",
    ),
    (
        """  Future<void> _start() async {
    // Unified logging iOS 11 and greater (introduced in iOS 10).
    if (await device.sdkMajorVersion >= 11) {
      _deviceProcess = await launchDeviceUnifiedLogging(device, _appName);
      _deviceProcess?.stdout.transform(utf8LineDecoder).listen(_onUnifiedLoggingLine);
      _deviceProcess?.stderr.transform(utf8LineDecoder).listen(_onUnifiedLoggingLine);
""",
        """  Future<void> _start() async {
    _ready = Completer<void>();
    final Completer<void> ready = _ready;
    // Unified logging iOS 11 and greater (introduced in iOS 10).
    if (await device.sdkMajorVersion >= 11) {
      _deviceProcess = await launchDeviceUnifiedLogging(device, _appName);
      _deviceProcess?.stdout.transform(utf8LineDecoder).listen((String line) {
        if (!ready.isCompleted) {
          globals.printTrace('[qfli-ios-log-reader] stream ready: first stdout line');
          ready.complete();
        }
        _onUnifiedLoggingLine(line);
      });
      _deviceProcess?.stderr.transform(utf8LineDecoder).listen(_onUnifiedLoggingLine);
""",
    ),
    (
        """      _deviceProcess?.exitCode.whenComplete(() {
        if (_linesController.hasListener) {
          _linesController.close();
        }
      }),
""",
        """      _deviceProcess?.exitCode.whenComplete(() {
        if (!ready.isCompleted) {
          globals.printTrace('[qfli-ios-log-reader] log process exited before readiness');
          ready.complete();
        }
        if (_linesController.hasListener) {
          _linesController.close();
        }
      }),
""",
    ),
)


class PatchError(Exception):
    """An unsupported SDK or environment must fail before mutation."""


def _replace_unique(source: bytes, *, reverse: bool = False) -> bytes:
    for number, pair in enumerate(REPLACEMENTS, start=1):
        old, new = (text.encode("utf-8") for text in pair)
        if reverse:
            old, new = new, old
        if source.count(old) != 1:
            raise PatchError(f"patch anchor {number} is missing or duplicated")
        source = source.replace(old, new, 1)
    return source


def transform_source(source: bytes) -> tuple[bytes, bool]:
    """Accept only the exact original or the reversible exact patched image."""
    if hashlib.sha256(source).hexdigest() == SOURCE_SHA256:
        return _replace_unique(source), False
    try:
        original = _replace_unique(source, reverse=True)
    except PatchError as error:
        raise PatchError("unexpected Flutter simulator source SHA256") from error
    if (
        hashlib.sha256(original).hexdigest() != SOURCE_SHA256
        or _replace_unique(original) != source
    ):
        raise PatchError("unexpected patched Flutter simulator source SHA256")
    return source, True


def _directory(value: str, name: str) -> Path:
    path = Path(value)
    if not value or not path.is_absolute() or not path.is_dir():
        raise PatchError(f"{name} must name an existing absolute directory")
    return path.resolve(strict=True)


def patch_sdk(flutter_root: str) -> None:
    required = {
        "GITHUB_ACTIONS": "true",
        "RUNNER_ENVIRONMENT": "github-hosted",
        "RUNNER_OS": "macOS",
    }
    if sys.platform != "darwin" or any(os.environ.get(k) != v for k, v in required.items()):
        raise PatchError("SDK patch requires a GitHub-hosted macOS Actions runner")
    sdk = _directory(flutter_root, "--flutter-root")
    if sdk != _directory(os.environ.get("FLUTTER_ROOT", ""), "FLUTTER_ROOT"):
        raise PatchError("--flutter-root must match FLUTTER_ROOT")
    tool_cache = _directory(os.environ.get("RUNNER_TOOL_CACHE", ""), "RUNNER_TOOL_CACHE")
    if sdk == tool_cache or not sdk.is_relative_to(tool_cache):
        raise PatchError("Flutter SDK must be inside RUNNER_TOOL_CACHE")
    runner_temp = _directory(os.environ.get("RUNNER_TEMP", ""), "RUNNER_TEMP")
    if runner_temp == sdk or runner_temp.is_relative_to(sdk):
        raise PatchError("RUNNER_TEMP must be outside the Flutter SDK")

    revision = subprocess.run(
        ["git", "-C", str(sdk), "rev-parse", "HEAD"],
        check=True, capture_output=True, text=True, timeout=20,
    ).stdout.strip()
    if revision != FRAMEWORK_REVISION:
        raise PatchError(f"unsupported Flutter revision: {revision}")
    source_path = sdk / SOURCE_PATH
    if (
        source_path.is_symlink()
        or not source_path.is_file()
        or not source_path.resolve().is_relative_to(sdk)
    ):
        raise PatchError("simulator source must be a regular file inside the SDK")
    patched, already_patched = transform_source(source_path.read_bytes())
    cache_dir = sdk / "bin/cache"
    if not cache_dir.is_dir() or not cache_dir.resolve().is_relative_to(sdk):
        raise PatchError("Flutter tool cache must be inside the SDK")
    cache_files = []
    for name in CACHE_FILES:
        path = cache_dir / name
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise PatchError(f"unexpected Flutter cache path: {path}")
        if path.exists():
            cache_files.append(path)
    if not all(os.access(path, os.W_OK) for path in (source_path, cache_dir, runner_temp)):
        raise PatchError("source, cache and RUNNER_TEMP must be writable")

    print(f"Flutter {FLUTTER_VERSION}, revision {revision}; upstream {UPSTREAM_COMMIT}")
    print(f"Patched simulator source SHA256: {hashlib.sha256(patched).hexdigest()}")
    if already_patched:
        # The initial application invalidates caches before writing the postimage.
        # Do not discard a tool snapshot rebuilt from that verified source.
        print("Exact readiness patch already present; retain rebuilt tool cache")
        return
    if cache_files:
        backup = Path(tempfile.mkdtemp(prefix="qfli-flutter-log-reader-", dir=runner_temp))
        for path in cache_files:
            shutil.move(str(path), str(backup / path.name))
        print(f"Preserved Flutter tool cache in {backup}")
    source_path.write_bytes(patched)
    print("Applied readiness patch; next Flutter invocation rebuilds the tool snapshot")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--flutter-root", required=True)
    args = parser.parse_args(argv)
    try:
        patch_sdk(args.flutter_root)
    except (PatchError, OSError, subprocess.SubprocessError) as error:
        print(f"::error title=flutter-ios-log-reader::{error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
