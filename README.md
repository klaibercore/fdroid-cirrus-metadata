# F-Droid metadata for Cirrus

Staging area for the [F-Droid](https://f-droid.org) build recipe for
**[klaibercore/cirrus](https://github.com/klaibercore/cirrus)** — an Android Ollama client.

The app itself lives in that repository. This one holds only
[`metadata/dev.klaiber.cirrus.yml`](metadata/dev.klaiber.cirrus.yml), kept here so the recipe can
be reviewed and iterated on before it is proposed upstream.

## Where this actually has to go

F-Droid does not read third-party metadata repositories. Inclusion means opening a merge request
against **[gitlab.com/fdroid/fdroiddata](https://gitlab.com/fdroid/fdroiddata)** that adds this
file at the same path. This repository is a working copy, not a submission.

```bash
git clone https://gitlab.com/fdroid/fdroiddata.git
cp metadata/dev.klaiber.cirrus.yml fdroiddata/metadata/
cd fdroiddata
# Validate before proposing it — this is what CI runs.
fdroid lint dev.klaiber.cirrus
fdroid readmeta
git checkout -b add-dev.klaiber.cirrus
git commit -am "New app: Cirrus"
```

Then open the merge request. The
[Inclusion Policy](https://f-droid.org/docs/Inclusion_Policy/) and
[Build Metadata Reference](https://f-droid.org/docs/Build_Metadata_Reference/) are the documents
that decide whether it is accepted.

## Prerequisites, and what is not met yet

| | Status |
|---|---|
| Apache-2.0, `LICENSE` present in the repo | ✅ |
| No proprietary dependencies (no Play Services, no Firebase) | ✅ |
| Builds from source with the upstream Gradle build | ✅ |
| No analytics, crash reporter or telemetry | ✅ |
| **A `v1.0.0` tag to build from** | ❌ not yet pushed |

`Builds[0].commit` names the tag `v1.0.0`. **That tag does not exist yet**, so the recipe cannot
be submitted as it stands — `fdroid build` would fail to resolve it. Cut the release first (see
[docs/RELEASING.md](https://github.com/klaibercore/cirrus/blob/HEAD/docs/RELEASING.md)), then
submit.

Naming the tag rather than a SHA is deliberate: it is what `UpdateCheckMode: Tags` and
`AutoUpdateMode: Version` expect, so later releases are picked up without editing this file. A
reviewer may still ask for the SHA pinned; both are accepted.

## Known review risks

Worth anticipating rather than discovering in the merge request:

- **`compileSdk` 37, AGP 9.3.1, Gradle 9.7.** F-Droid's buildserver has to have all three. If it
  does not yet, the recipe will need to wait or pin lower — this is the most likely reason for a
  delay, and nothing about the app itself can fix it.
- **`AntiFeatures`.** None are declared. Cirrus runs entirely against a self-hosted Ollama
  instance, so it does not require a non-free network service; the GitHub integration and the
  hosted Ollama API are both optional and off until configured. A reviewer may still argue for
  `NonFreeNet`. The counter-argument is that the app is fully functional without ever touching a
  non-free service.
- **`RECORD_AUDIO`.** Used for dictation, via Android's on-device recogniser. No audio is
  uploaded by the app.

## Licence

The metadata here is offered under Apache-2.0, matching the app.
