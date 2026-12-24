# Source and build information

- Upstream project: https://github.com/MetrolistGroup/Metrolist
- Upstream source used by the supplied APK: 73aa21a0c40b58cd248aaaccd2338f1deb96ad26
- The supplied APK SHA-256: 0292e211e640d582b5553cc031377f0e9f54c3b35d446055db85d3ff9c809dd9
- The APK embedded version-control metadata identifies the same upstream source revision.
- Default future builds check out the current upstream main; every release records the exact commit in its release notes and includes a source archive of the patched tree.
- Community patch: scripts/patch_metrolist_about.py
- Application license: GNU GPL version 3.0. See LICENSE.

The custom About entry uses the public alias Zeein and the project's public WhatsApp announcement channel. It does not publish a personal phone number, full legal name, or school/class details.

## Android variants

The nightly workflow builds both variants from the same patched upstream checkout:

- `:androidApp:assembleStandardDebug` -> `Metrolist-Community.apk`
- `:androidApp:assembleFossDebug` -> `Metrolist-Community-foss.apk`

The FOSS APK is produced by the actual upstream `foss` product flavor, not by renaming the standard APK. It retains the upstream FOSS flavor settings, including disabled in-app updater and excluded Sentry integration. Both variants use the debug build type and application ID `com.metrolist.music.debug`; they are alternatives and cannot be installed side by side.

Both APKs are ZIP-tested, signature-verified, checked with zipalign, and included in the release SHA-256 manifest.

To reproduce the APKs locally, check out the upstream source, then run:

    python3 scripts/patch_metrolist_about.py /path/to/Metrolist
    ./gradlew -PappVersion=14.2.0+community.LOCAL :androidApp:assembleStandardDebug :androidApp:assembleFossDebug

The Actions workflow performs the same patch/build flow and archives the complete patched upstream source used for each prerelease.
