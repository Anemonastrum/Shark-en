#!/usr/bin/env python3
"""Source contract check; optional APK verifies rebuilt ARM64 runner."""
from pathlib import Path
import sys
import zipfile

root = Path(__file__).resolve().parents[1]
kotlin = (root / 'app/app/src/main/java/com/shark/kty/MainActivity.kt').read_text()
rust = (root / 'exploit/rust-kplant/src/main.rs').read_text()
manifest = (root / 'app/app/src/main/AndroidManifest.xml').read_text()
assert 'STRELITZIA("Strelitzia", "com.anemona.strelitzia", "strelitzia")' in kotlin, 'custom manager missing'
assert '"strelitzia" => "com.anemona.strelitzia"' in rust, 'native selector missing'
assert 'android:name="com.anemona.strelitzia"' in manifest, 'package visibility missing'
assert 'it != ManagerKind.STRELITZIA || exploit == ExploitKind.CVE66118_F7' in kotlin, 'custom manager must be F7-only'
find = rust.split('fn find_ksud(', 1)[1].split('type PlantLog', 1)[0]
assert find.index('if pkg == "com.anemona.strelitzia"') < find.index('let found = shell'), 'custom daemon must reject wildcard package matches'
restore = kotlin.split('val savedManager =', 1)[1].split('hotManager =', 1)[0]
assert 'if (manager !in managerChoices())' in restore, 'restored selection must respect current device profile'
if len(sys.argv) > 1:
    with zipfile.ZipFile(sys.argv[1]) as apk:
        assert apk.testzip() is None
        libs = [n for n in apk.namelist() if n.startswith('lib/')]
        assert {n.split('/')[1] for n in libs} == {'arm64-v8a'}
        runner = apk.read('lib/arm64-v8a/libk66118.so')
        assert b'com.anemona.strelitzia' in runner, 'stale native runner'
        assert runner[:4] == b'\x7fELF' and int.from_bytes(runner[18:20], 'little') == 183
print('Shark Strelitzia checks passed')
