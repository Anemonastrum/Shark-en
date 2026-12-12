# FinaSU versions and the manager handoff

The manager native library name changed between releases.

| release | manager | UAPI | native library |
|---|---|---|---|
| 1.8.3 | 33245 | 6 | `lib/arm64-v8a/libksud.so` |
| 2.0.2 | 33394 | 7 | `lib/arm64-v8a/libksud.so` |

Both official APKs use `libksud.so`. A repacked 1.8.3 APK seen in #122 had
`libsud.so` instead, with the same byte size as the official `libksud.so`.
The manager looks up `nativeLibraryDir/libksud.so`, so a repack that only
renames the file leaves the manager unable to find its own daemon.

## Shark-en resolution

The stage now tries, for `me.yuki.fina`:

```text
libsud.so  (repacked 1.8.3)
libksud.so (official 1.8.3 and 2.0.2)
/data/adb/ksu/bin/ksud (fallback)
```

`libsud.so` first keeps the known repacked layout working; `libksud.so` covers
the official APK.

## UAPI

1.8.3 is UAPI 6 and therefore matches the KernelSU 3.3.1 module used by the
current OP12 chain. 2.0.2 is UAPI 7 and needs a matching FinaSU kernel module;
updating the manager alone is not enough.

## Not verified

The official 1.8.3 layout has not yet been tested on the #122 device. The
repack check (`sha256sum base.apk`) comes first; no further test build is sent
until that result is known.
