#!/usr/bin/env python3
"""Apply the Metrolist community-build About-page patch to a checked-out upstream tree."""

from pathlib import Path
import sys

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path("upstream").resolve()

ABOUT = ROOT / "shared/src/commonMain/kotlin/com/metrolist/shared/ui/screens/AboutContent.kt"
BASE_STRINGS = ROOT / "shared/src/commonMain/composeResources/values/strings.xml"
ID_STRINGS = ROOT / "shared/src/commonMain/composeResources/values-in/strings.xml"

def replace_once(path: Path, old: str, new: str, label: str) -> None:
    text = path.read_text(encoding="utf-8")
    if new in text:
        return
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"Patch stopped: expected one anchor for {label} in {path}, found {count}.")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")

def main() -> None:
    for path in (ABOUT, BASE_STRINGS, ID_STRINGS):
        if not path.is_file():
            raise SystemExit(f"Required upstream source file is missing: {path}")

    replace_once(
        ABOUT,
        "import com.metrolist.shared.generated.resources.credits_creator_section\n",
        "import com.metrolist.shared.generated.resources.credits_creator_section\n"
        "import com.metrolist.shared.generated.resources.credits_custom_build_maintainer\n"
        "import com.metrolist.shared.generated.resources.credits_custom_build_source\n"
        "import com.metrolist.shared.generated.resources.credits_custom_build_updates\n",
        "resource imports",
    )
    replace_once(
        ABOUT,
        "        androidDevelopmentRole = sharedStringResource(Res.string.credits_android_developer),\n",
        "        androidDevelopmentRole = sharedStringResource(Res.string.credits_android_developer),\n"
        "        customBuildMaintainerRole = sharedStringResource(Res.string.credits_custom_build_maintainer),\n"
        "        communityBuildSource = sharedStringResource(Res.string.credits_custom_build_source),\n"
        "        whatsappUpdates = sharedStringResource(Res.string.credits_custom_build_updates),\n",
        "AboutScreenText resource values",
    )
    replace_once(
        ABOUT,
        "    ANDROID_DEVELOPMENT,\n",
        "    ANDROID_DEVELOPMENT,\n    CUSTOM_BUILD_MAINTAINER,\n",
        "maintainer role enum",
    )
    replace_once(
        ABOUT,
        '        listOf(\n            AboutContributor(\n                name = "Show",\n',
        '        listOf(\n'
        '            AboutContributor(\n'
        '                name = "KaeLDravén",\n'
        '                role = AboutContributorRole.CUSTOM_BUILD_MAINTAINER,\n'
        '                websiteUrl = "https://github.com/ardiyantoputramayfarlando2905-dot/metrolist",\n'
        '                avatarShape = AboutAvatarShape.COOKIE_6_SIDED,\n'
        '                customAvatarUrl = "https://raw.githubusercontent.com/MetrolistGroup/Metrolist/main/fastlane/metadata/android/en-US/images/icon.png",\n'
        '            ),\n'
        '            AboutContributor(\n'
        '                name = "Show",\n',
        "community build maintainer card",
    )
    replace_once(
        ABOUT,
        "    val androidDevelopmentRole: String,\n",
        "    val androidDevelopmentRole: String,\n    val customBuildMaintainerRole: String,\n",
        "AboutScreenText maintainer role field",
    )
    replace_once(
        ABOUT,
        "    val telegram: String,\n    val github: String,\n",
        "    val telegram: String,\n    val communityBuildSource: String,\n    val whatsappUpdates: String,\n    val github: String,\n",
        "AboutScreenText community link fields",
    )
    replace_once(
        ABOUT,
        "            AboutContributorRole.ANDROID_DEVELOPMENT -> androidDevelopmentRole\n",
        "            AboutContributorRole.ANDROID_DEVELOPMENT -> androidDevelopmentRole\n"
        "            AboutContributorRole.CUSTOM_BUILD_MAINTAINER -> customBuildMaintainerRole\n",
        "maintainer role label",
    )
    replace_once(
        ABOUT,
        "    TELEGRAM,\n    REPOSITORY,\n",
        "    TELEGRAM,\n    REPOSITORY,\n    CUSTOM_REPOSITORY,\n    WHATSAPP_UPDATES,\n",
        "community link enum",
    )
    replace_once(
        ABOUT,
        '        AboutCommunityLink(AboutCommunityLinkKind.REPOSITORY, "https://github.com/MetrolistGroup/Metrolist"),\n',
        '        AboutCommunityLink(AboutCommunityLinkKind.REPOSITORY, "https://github.com/MetrolistGroup/Metrolist"),\n'
        '        AboutCommunityLink(AboutCommunityLinkKind.CUSTOM_REPOSITORY, "https://github.com/ardiyantoputramayfarlando2905-dot/metrolist"),\n'
        '        AboutCommunityLink(AboutCommunityLinkKind.WHATSAPP_UPDATES, "https://whatsapp.com/channel/0029VbDXay93mFY9Aupwqg0O"),\n',
        "community links",
    )
    replace_once(
        ABOUT,
        '    AboutCommunityLink(AboutCommunityLinkKind.LICENSE, "https://github.com/MetrolistGroup/Metrolist/blob/main/LICENSE")\n',
        '    AboutCommunityLink(AboutCommunityLinkKind.LICENSE, "https://github.com/ardiyantoputramayfarlando2905-dot/metrolist/blob/main/LICENSE")\n',
        "license destination",
    )
    replace_once(
        ABOUT,
        "            AboutContributorRole.ANDROID_DEVELOPMENT -> sharedStringResource(Res.string.credits_android_developer)\n",
        "            AboutContributorRole.ANDROID_DEVELOPMENT -> sharedStringResource(Res.string.credits_android_developer)\n"
        "            AboutContributorRole.CUSTOM_BUILD_MAINTAINER -> sharedStringResource(Res.string.credits_custom_build_maintainer)\n",
        "author sheet role label",
    )
    replace_once(
        ABOUT,
        "            AboutCommunityLinkKind.REPOSITORY -> github\n",
        "            AboutCommunityLinkKind.REPOSITORY -> github\n"
        "            AboutCommunityLinkKind.CUSTOM_REPOSITORY -> communityBuildSource\n"
        "            AboutCommunityLinkKind.WHATSAPP_UPDATES -> whatsappUpdates\n",
        "community link labels",
    )
    replace_once(
        ABOUT,
        "                            AboutCommunityLinkKind.REPOSITORY -> MetrolistIconsBrand.Github\n",
        "                            AboutCommunityLinkKind.REPOSITORY -> MetrolistIconsBrand.Github\n"
        "                            AboutCommunityLinkKind.CUSTOM_REPOSITORY -> MetrolistIconsBrand.Github\n"
        "                            AboutCommunityLinkKind.WHATSAPP_UPDATES -> MetrolistIcons.Outlined.Language\n",
        "community link icons",
    )

    replace_once(
        BASE_STRINGS,
        '    <string name="credits_android_developer">Android developer</string>\n',
        '    <string name="credits_android_developer">Android developer</string>\n'
        '    <string name="credits_custom_build_maintainer">Community build maintainer</string>\n'
        '    <string name="credits_custom_build_source">Community build source</string>\n'
        '    <string name="credits_custom_build_updates">WhatsApp update channel</string>\n',
        "English About labels",
    )
    replace_once(
        ID_STRINGS,
        '    <string name="credits_android_developer">Pengembang Android</string>\n',
        '    <string name="credits_android_developer">Pengembang Android</string>\n'
        '    <string name="credits_custom_build_maintainer">Pengelola build komunitas</string>\n'
        '    <string name="credits_custom_build_source">Sumber build komunitas</string>\n'
        '    <string name="credits_custom_build_updates">Kanal pembaruan WhatsApp</string>\n',
        "Indonesian About labels",
    )

    print("Community About-page patch applied and verified.")

if __name__ == "__main__":
    main()
