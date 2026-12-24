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

The nightly workflow builds both supported variants from the same patched upstream checkout:

- `:androidApp:assembleStandardDebug` -> `Metrolist-Community.apk`
- `:androidApp:assembleFossRelease` -> `Metrolist-Community-foss.apk`

The FOSS APK is produced by the actual upstream `foss` product flavor, not by renaming the standard APK. Upstream disables FOSS debug and benchmark variants; FOSS is shipped as the release build type. It retains the upstream FOSS settings, including the disabled in-app updater and excluded Sentry integration.

The standard/debug APK uses package ID `com.metrolist.music.debug`. The FOSS/release APK uses package ID `com.metrolist.music`; the different package IDs allow both to be installed side by side. The standard APK receives the runner's temporary Android debug signature. The FOSS release APK is signed with an ephemeral CI test keystore configured through `KEYSTORE_PATH`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, and `KEY_PASSWORD`. Neither signature is a stable production signing identity, so later builds may require uninstall/reinstall.

Both APKs are ZIP-tested, signature-verified, checked with zipalign, and included in the release SHA-256 manifest.

To reproduce the APKs locally, check out the upstream source, apply the patch, and provide a test keystore through the four signing environment variables above before running:

    python3 scripts/patch_metrolist_about.py /path/to/Metrolist
    ./gradlew -PappVersion=14.2.0+community.LOCAL :androidApp:assembleStandardDebug :androidApp:assembleFossRelease

The Actions workflow performs the same patch/build flow and archives the complete patched upstream source used for each prerelease.
