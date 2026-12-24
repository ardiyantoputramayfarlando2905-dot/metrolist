# Metrolist Community Build

Unofficial Android community build of [Metrolist](https://github.com/MetrolistGroup/Metrolist), maintained under the public alias **KaeLDravén**.

This repository contains the reproducible customization patch and GitHub Actions workflow. The upstream Metrolist source is checked out for each build, patched without removing original contributor credits, compiled, verified, and published as a **new prerelease**. Existing releases are not overwritten.

## What this community build changes

- Adds a clearly labeled **Community build maintainer** entry to About.
- Adds links to this community-build repository and the public WhatsApp announcement channel.
- Keeps the original Metrolist creator, lead, collaborator credits, and upstream community links.
- Builds from the current upstream main by default, so upstream performance and bug-fix work is carried forward.

## Install notes

The workflow builds the Android standardDebug variant. It is a debug-signed test build with the package suffix .debug, so it can be installed alongside the official Metrolist package. It is a prerelease and may be unstable.

GitHub-hosted runners generate a temporary debug signing key. For later community builds, Android may require uninstalling the previous community-debug build before installing the next one. Back up app data before uninstalling.

## Releases

Open [Releases](https://github.com/ardiyantoputramayfarlando2905-dot/metrolist/releases). Every successful run creates a unique metrolist-community-nightly prerelease and keeps earlier releases intact.

## Attribution and license

This is an unofficial community build and is not affiliated with or endorsed by MetrolistGroup or YouTube. The application is based on Metrolist, whose source and this derivative are distributed under **GNU GPL-3.0**. Original upstream copyright and contributor attributions are retained. See [SOURCE.md](SOURCE.md) and [LICENSE](LICENSE).

Only a public WhatsApp announcement channel is linked in the app. Personal phone numbers, school details, and direct personal contact accounts are intentionally not embedded in the public build.
