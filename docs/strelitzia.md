# Strelitzia compatibility build

Independent modification by Anemonastrum, 2026-12-17; GPL-3.0 notices retained.

Adds Strelitzia (`com.anemona.strelitzia`) to the POCO F7 / onyx root-manager selection only. Its `android15-6.6` ARM64 kernel module and ksud must come from https://github.com/Anemonastrum/SukiSU-Nova and trust that build's persistent certificate. The Actions workflow rebuilds k66118 from source; no exploit primitive or device offset changes.

Target kernel: `6.6.118-android15-8-g0908354dac1b-ab16143355-4k`.
Reported device: `25053RT47C`, fingerprint `Redmi/onyx/onyx:17/CP2A.260605.016/OS4.0.4.0.XOLCNXM:user/release-keys`.
Upstream reports cover the matching kernel, not a physical test of this custom-signed build on that CN firmware.

Use a clean boot for validation: an already loaded driver is not replaced by the new manager. Missing Strelitzia daemon fails instead of choosing a different manager's /data/adb daemon. Existing root and module state may affect results; no automatic device execution is included.

This fork keeps Shark-en's install ID `com.shark.kty` but signs with a separate persistent key. Android will not normally update an upstream installation with this key; uninstalling upstream removes its app data. Back up settings before deciding to switch. Do not replace system files blindly.

Both APKs are built only in GitHub Actions. Private keystores/passwords are repository secrets, not source files or artifacts. APK compilation/signature verification does not establish working root, boot stability, or a DuckDetector pass.
