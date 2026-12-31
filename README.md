# Cirrus for F-Droid

[Cirrus](https://github.com/klaibercore/cirrus) connects to AI models on your server or a
hosted endpoint. The Android app keeps conversations and a shared project folder on the
device. A local web server can preview a snapshot of a site you choose.

This repository contains the [build recipe](metadata/dev.klaiber.cirrus.yml) for the standard
Android app. It is ready for review here. F-Droid inclusion is a separate submission and
review process. For current downloads use [GitHub Releases](https://github.com/klaibercore/cirrus/releases/latest).

| Field | Value |
|---|---|
| Package | `dev.klaiber.cirrus` |
| Source release | [2.5.1](https://github.com/klaibercore/cirrus/tree/v2.5.1), version code 24 |
| Minimum Android version | Android 10 (API 29) |
| Build | JDK 17, Android SDK 37, Android Gradle Plugin 9.3.1, Gradle 9.7.0 |
| Licence | [Apache 2.0](https://github.com/klaibercore/cirrus/blob/v2.5.1/LICENSE) |

## Listing and privacy

The app repository carries the [English](https://github.com/klaibercore/cirrus/tree/v2.5.1/fastlane/metadata/android/en-US)
and [German](https://github.com/klaibercore/cirrus/tree/v2.5.1/fastlane/metadata/android/de-DE)
listings. Each has a title, short and full descriptions, and versioned release notes.
The [artwork](https://github.com/klaibercore/cirrus/tree/v2.5.1/fastlane/metadata/android/en-US/images)
includes a 512 × 512 icon, a 1024 × 500 feature graphic and eight screenshots from the
Android 15 emulator. The interface and screenshots are in English. The examples use
fictional project data.

The recipe declares `NonFreeNet` because setup offers proprietary services such as
Ollama Cloud. Cirrus also works with a self-hosted Ollama server over HTTPS. The selected
service receives the message, relevant history, attachments and tool results. Focus
turns off tools, skills and memory recall for a chat. It still sends the conversation to
that service. See the [security notes](https://github.com/klaibercore/cirrus/blob/v2.5.1/SECURITY.md)
for credentials, optional integrations and file access.

## Check the recipe

With Python 3.12 and `fdroidserver` 2.4.6 in the same environment, point the
[listing check](check_listing.py) at a local Cirrus checkout that has the release tag.

```sh
python3 check_listing.py ../cirrus
```

The check compares the recipe's source pin with the stable tag. It imports the tagged
Fastlane files in a temporary directory, verifies both languages and release notes,
then checks the icon, feature graphic and order of all eight phone screenshots.
It works offline and leaves both checkouts unchanged.

## Test an unsigned build

Use a working [fdroiddata](https://gitlab.com/fdroid/fdroiddata) checkout configured for
local builds with [fdroidserver](https://f-droid.org/docs/Installing_the_Server_and_Repo_Tools/).
The checkout supplies the official categories and anti-feature definitions. From this
directory, with the two repositories next to one another, run the following commands.

```sh
id=dev.klaiber.cirrus
cp "metadata/$id.yml" ../fdroiddata/metadata/
cd ../fdroiddata
fdroid lint -W error "$id"
fdroid rewritemeta --list "$id"
fdroid readmeta
fdroid scanner -e "$id:24"
fdroid build --test "$id:24"
fdroid scanner -e "tmp/${id}_24.apk"
```

The recipe builds the app from a pinned Git commit with Gradle. A local test build uses
no upstream signing keys. To verify the source pin, run `git rev-parse 'v2.5.1^{commit}'`
in an up-to-date Cirrus checkout and compare the result with `Builds[0].commit`. Run
`python3 scripts/check_metadata.py` in that checkout to validate listing lengths,
image dimensions and the version code.

Only stable tags matching `vX.Y.Z` are eligible for updates. When preparing a new
version, check the package and version against the APK manifest and update the version
code, source pin, listing notes and build checks together.

[Inclusion policy](https://f-droid.org/docs/Inclusion_Policy/) ·
[Build metadata reference](https://f-droid.org/docs/Build_Metadata_Reference/) ·
[Upstream screenshots](https://github.com/klaibercore/cirrus/blob/v2.5.1/docs/screenshots/README.md)

The metadata in this repository is offered under Apache 2.0.
