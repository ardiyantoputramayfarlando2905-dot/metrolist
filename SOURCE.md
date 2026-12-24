# Source and build information

- Upstream project: https://github.com/MetrolistGroup/Metrolist
- Upstream source used by the supplied APK: 73aa21a0c40b58cd248aaaccd2338f1deb96ad26
- The supplied APK SHA-256: 0292e211e640d582b5553cc031377f0e9f54c3b35d446055db85d3ff9c809dd9
- The APK embedded version-control metadata identifies the same upstream source revision.
- Default future builds check out the current upstream main; every release records the exact commit in its release notes and includes a source archive of the patched tree.
- Community patch: scripts/patch_metrolist_about.py
- Application license: GNU GPL version 3.0. See LICENSE.

The custom About entry uses the public alias KaeLDravén and the project's public WhatsApp announcement channel. It does not publish a personal phone number, full legal name, or school/class details.

To reproduce the APK locally, check out the upstream source, then run:

    python3 scripts/patch_metrolist_about.py /path/to/Metrolist
    ./gradlew -PappVersion=14.2.0+community.LOCAL :androidApp:assembleStandardDebug

The Actions workflow performs the same patch/build flow and archives the complete patched upstream source used for each prerelease.
