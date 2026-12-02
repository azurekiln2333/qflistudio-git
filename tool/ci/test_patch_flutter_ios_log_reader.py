"""Hosted-only regression coverage for the guarded Flutter SDK backport."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import patch_flutter_ios_log_reader as patcher  # noqa: E402

# Representative original excerpts, kept independently of the replacement table.
# Actual SDK bytes and Dart compilation are checked by the hosted example-ios job.
SOURCE = b"""  final _logReaders = <IOSApp?, DeviceLogReader>{};

    ProtocolDiscovery? vmServiceDiscovery;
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
    await simControl.launch();

  DeviceLogReader getLogReader({covariant IOSApp? app, bool includePastLogs = false}) {
    return _logReaders.putIfAbsent(app, () => _IOSSimulatorLogReader(this, app));
  }

  late final _linesController = StreamController<String>.broadcast(
    onListen: _start,
    onCancel: _stop,
  );

  // We log from two files: the device and the system log.
  Process? _deviceProcess;
  Process? _systemProcess;

  Future<void> _start() async {
    // Unified logging iOS 11 and greater (introduced in iOS 10).
    if (await device.sdkMajorVersion >= 11) {
      _deviceProcess = await launchDeviceUnifiedLogging(device, _appName);
      _deviceProcess?.stdout.transform(utf8LineDecoder).listen(_onUnifiedLoggingLine);
      _deviceProcess?.stderr.transform(utf8LineDecoder).listen(_onUnifiedLoggingLine);
    }
    unawaited(
      _deviceProcess?.exitCode.whenComplete(() {
        if (_linesController.hasListener) {
          _linesController.close();
        }
      }),
    );
  }
"""
SOURCE_HASH = hashlib.sha256(SOURCE).hexdigest()


class TransformTests(unittest.TestCase):
    def setUp(self) -> None:
        self.hash_patch = mock.patch.object(patcher, "SOURCE_SHA256", SOURCE_HASH)
        self.hash_patch.start()
        self.addCleanup(self.hash_patch.stop)

    def test_discovery_subscribes_then_waits_before_launch(self) -> None:
        patched, already = patcher.transform_source(SOURCE)
        self.assertFalse(already)
        self.assertLess(
            patched.index(b"ProtocolDiscovery.vmService("),
            patched.index(b"await logReader._ready.future;"),
        )
        self.assertLess(
            patched.index(b"await logReader._ready.future;"),
            patched.index(b"await simControl.launch();"),
        )
        self.assertIn(b"const warningDelay = Duration(seconds: 30);", patched)
        self.assertIn(b"timer.cancel();", patched)

    def test_each_listener_captures_its_own_ready_and_keeps_cleanup(self) -> None:
        patched, _ = patcher.transform_source(SOURCE)
        start = patched.index(b"Future<void> _start() async")
        reset = patched.index(b"_ready = Completer<void>();", start)
        capture = patched.index(b"final Completer<void> ready = _ready;", start)
        launch = patched.index(b"await launchDeviceUnifiedLogging", start)
        self.assertLess(reset, capture)
        self.assertLess(capture, launch)
        stdout = patched[patched.index(b"_deviceProcess?.stdout"):]
        stdout = stdout[:stdout.index(b"_deviceProcess?.stderr")]
        self.assertIn(b"stream ready: first stdout line", stdout)
        self.assertIn(b"if (!ready.isCompleted)", stdout)
        self.assertIn(b"ready.complete();", stdout)
        self.assertIn(b"_onUnifiedLoggingLine(line);", stdout)
        exit_callback = patched[patched.index(b"_deviceProcess?.exitCode"):]
        self.assertIn(b"log process exited before readiness", exit_callback)
        self.assertNotIn(b"stream ready: first stdout line", exit_callback)
        self.assertLess(exit_callback.index(b"ready.complete();"),
                        exit_callback.index(b"_linesController.close();"))
        self.assertNotIn(b"_ready.complete()", patched)

    def test_exact_postimage_is_idempotent_but_modified_postimage_fails(self) -> None:
        patched, _ = patcher.transform_source(SOURCE)
        self.assertEqual(patcher.transform_source(patched), (patched, True))
        with self.assertRaises(patcher.PatchError):
            patcher.transform_source(patched + b"// unexpected modification\n")

    def test_unknown_original_hash_fails(self) -> None:
        with self.assertRaises(patcher.PatchError):
            patcher.transform_source(SOURCE + b"// unexpected modification\n")

    def test_missing_and_duplicate_anchors_fail_even_with_matching_hash(self) -> None:
        declaration = b"  final _logReaders = <IOSApp?, DeviceLogReader>{};\n"
        for source in (SOURCE.replace(declaration, b""), SOURCE + declaration):
            with self.subTest(source=source[-80:]):
                with mock.patch.object(patcher, "SOURCE_SHA256", hashlib.sha256(source).hexdigest()):
                    with self.assertRaisesRegex(patcher.PatchError, "anchor"):
                        patcher.transform_source(source)


class SdkPatchTests(unittest.TestCase):
    def setUp(self) -> None:
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.directory = Path(work.name).resolve()
        self.tool_cache = self.directory / "toolcache"
        self.sdk = self.tool_cache / "flutter"
        self.source = self.sdk / patcher.SOURCE_PATH
        self.source.parent.mkdir(parents=True)
        self.source.write_bytes(SOURCE)
        self.cache = self.sdk / "bin/cache"
        self.cache.mkdir(parents=True)
        self.snapshot = self.cache / "flutter_tools.snapshot"
        self.stamp = self.cache / "flutter_tools.stamp"
        self.snapshot.write_bytes(b"original snapshot")
        self.stamp.write_bytes(b"original stamp")
        self.runner_temp = self.directory / "runner-temp"
        self.runner_temp.mkdir()
        for patch in (
            mock.patch.dict(patcher.os.environ, {
                "GITHUB_ACTIONS": "true",
                "RUNNER_ENVIRONMENT": "github-hosted",
                "RUNNER_OS": "macOS",
                "FLUTTER_ROOT": str(self.sdk),
                "RUNNER_TOOL_CACHE": str(self.tool_cache),
                "RUNNER_TEMP": str(self.runner_temp),
            }),
            mock.patch.object(patcher.sys, "platform", "darwin"),
            mock.patch.object(patcher, "SOURCE_SHA256", SOURCE_HASH),
        ):
            patch.start()
            self.addCleanup(patch.stop)
        command = mock.patch.object(patcher.subprocess, "run", return_value=
                                    subprocess.CompletedProcess([], 0, patcher.FRAMEWORK_REVISION + "\n"))
        self.git = command.start()
        self.addCleanup(command.stop)

    def assert_unchanged(self) -> None:
        self.assertEqual(self.source.read_bytes(), SOURCE)
        self.assertEqual(self.snapshot.read_bytes(), b"original snapshot")
        self.assertEqual(self.stamp.read_bytes(), b"original stamp")
        self.assertEqual(list(self.runner_temp.iterdir()), [])

    def test_patch_preserves_both_cache_files_then_repeat_keeps_rebuilt_cache(self) -> None:
        patcher.patch_sdk(str(self.sdk))
        patched = self.source.read_bytes()
        self.assertNotEqual(patched, SOURCE)
        backups = list(self.runner_temp.iterdir())
        self.assertEqual(len(backups), 1)
        self.assertEqual((backups[0] / self.snapshot.name).read_bytes(), b"original snapshot")
        self.assertEqual((backups[0] / self.stamp.name).read_bytes(), b"original stamp")
        self.assertFalse(self.snapshot.exists())
        self.assertFalse(self.stamp.exists())
        self.git.assert_called_once_with(
            ["git", "-C", str(self.sdk), "rev-parse", "HEAD"],
            check=True, capture_output=True, text=True, timeout=20,
        )
        self.snapshot.write_bytes(b"rebuilt snapshot")
        self.stamp.write_bytes(b"rebuilt stamp")
        patcher.patch_sdk(str(self.sdk))
        self.assertEqual(self.source.read_bytes(), patched)
        self.assertEqual(self.snapshot.read_bytes(), b"rebuilt snapshot")
        self.assertEqual(self.stamp.read_bytes(), b"rebuilt stamp")
        self.assertEqual(list(self.runner_temp.iterdir()), backups)

    def test_wrong_environment_fails_before_git_or_mutation(self) -> None:
        for name, value in (
            ("GITHUB_ACTIONS", "false"), ("RUNNER_ENVIRONMENT", "self-hosted"),
            ("RUNNER_OS", "Linux"),
        ):
            with self.subTest(name=name), mock.patch.dict(patcher.os.environ, {name: value}):
                with self.assertRaises(patcher.PatchError):
                    patcher.patch_sdk(str(self.sdk))
                self.assert_unchanged()
        self.git.assert_not_called()

    def test_wrong_revision_fails_before_mutation(self) -> None:
        self.git.return_value.stdout = "unexpected-revision\n"
        with self.assertRaisesRegex(patcher.PatchError, "revision"):
            patcher.patch_sdk(str(self.sdk))
        self.assert_unchanged()

    def test_wrong_source_preserves_cache(self) -> None:
        wrong = SOURCE + b"// changed SDK\n"
        self.source.write_bytes(wrong)
        with self.assertRaisesRegex(patcher.PatchError, "SHA256"):
            patcher.patch_sdk(str(self.sdk))
        self.assertEqual(self.source.read_bytes(), wrong)
        self.assertEqual(self.snapshot.read_bytes(), b"original snapshot")
        self.assertEqual(self.stamp.read_bytes(), b"original stamp")
        self.assertEqual(list(self.runner_temp.iterdir()), [])

    def test_sdk_mismatch_or_unsafe_temp_fails_before_mutation(self) -> None:
        with mock.patch.dict(patcher.os.environ, {"FLUTTER_ROOT": str(self.tool_cache)}):
            with self.assertRaisesRegex(patcher.PatchError, "match"):
                patcher.patch_sdk(str(self.sdk))
        with mock.patch.dict(patcher.os.environ, {"RUNNER_TEMP": str(self.cache)}):
            with self.assertRaisesRegex(patcher.PatchError, "outside"):
                patcher.patch_sdk(str(self.sdk))
        with mock.patch.dict(patcher.os.environ, {"RUNNER_TOOL_CACHE": str(self.runner_temp)}):
            with self.assertRaisesRegex(patcher.PatchError, "RUNNER_TOOL_CACHE"):
                patcher.patch_sdk(str(self.sdk))
        self.assert_unchanged()

    def test_invalid_cache_entry_fails_before_source_or_snapshot_mutation(self) -> None:
        preserved = self.directory / "preserved-stamp"
        self.stamp.rename(preserved)
        self.stamp.mkdir()
        with self.assertRaisesRegex(patcher.PatchError, "cache path"):
            patcher.patch_sdk(str(self.sdk))
        self.assertEqual(self.source.read_bytes(), SOURCE)
        self.assertEqual(self.snapshot.read_bytes(), b"original snapshot")
        self.assertEqual(preserved.read_bytes(), b"original stamp")
        self.assertEqual(list(self.runner_temp.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
