# Metrolist Community Build

Unofficial Android community builds of [Metrolist](https://github.com/MetrolistGroup/Metrolist), maintained under the public alias **Zeein**.

This repository contains the reproducible customization patch and GitHub Actions workflow. The upstream Metrolist source is checked out for each build, patched without removing original contributor credits, compiled, verified, and published as a **new prerelease**. Existing releases are not overwritten.

## What this community build changes

- Adds a clearly labeled **Community build maintainer** entry to About.
- Adds links to this community-build repository and the public WhatsApp announcement channel.
- Keeps the original Metrolist creator, lead, collaborator credits, and upstream community links.
- Builds from the current upstream main by default, so upstream performance and bug-fix work is carried forward.
- Publishes both the **standard** and **FOSS** Android flavors.

## APK variants

- `Metrolist-Community.apk`: standard flavor, debug build type, package ID `com.metrolist.music.debug`.
- `Metrolist-Community-foss.apk`: FOSS flavor, release build type, package ID `com.metrolist.music`. It keeps the upstream FOSS configuration, including the disabled in-app updater and excluded Sentry integration.

The upstream build disables the FOSS debug and benchmark variants; the supported FOSS output is `FossRelease`. The standard/debug and FOSS/release APKs have different package IDs and can be installed side by side.

## Install notes

These are community test prereleases, not production-signed updates. The standard debug APK uses the runner's temporary Android debug key; the FOSS release APK uses a temporary CI test keystore created for that run. A later nightly may therefore require uninstalling the earlier APK before installing the new one. Back up app data before uninstalling.

## Releases

Open [Releases](https://github.com/ardiyantoputramayfarlando2905-dot/metrolist/releases). Every successful run creates a unique metrolist-community-nightly prerelease and keeps earlier releases intact. Each release includes both APK variants, SHA-256 checksums, and the complete patched source archive.

## Attribution and license

This is an unofficial community build and is not affiliated with or endorsed by MetrolistGroup or YouTube. The application is based on Metrolist, whose source and this derivative are distributed under **GNU GPL-3.0**. Original upstream copyright and contributor attributions are retained. See [SOURCE.md](SOURCE.md) and [LICENSE](LICENSE).

Only a public WhatsApp announcement channel is linked in the app. Personal phone numbers, school details, and direct personal contact accounts are intentionally not embedded in the public build.
