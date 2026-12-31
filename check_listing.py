"""Verify the pinned Cirrus release with F-Droid's own Fastlane importer."""

import argparse
import re
import shutil
import subprocess
import tarfile
from contextlib import chdir
from pathlib import Path
from tempfile import TemporaryDirectory

from fdroidserver import common, metadata, update

PACKAGE = "dev.klaiber.cirrus"
RECIPE = Path(__file__).resolve().parent / "metadata" / f"{PACKAGE}.yml"
LISTINGS = Path("fastlane/metadata/android")


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def check(checkout):
    # The importer writes a repo/ directory. Keep both checkouts untouched.
    Path("metadata").mkdir()
    shutil.copyfile(RECIPE, Path("metadata") / RECIPE.name)
    Path("config.yml").write_text("{}\n")
    update.config = common.read_config()
    apps = metadata.read_metadata()
    app = apps[PACKAGE]
    build = app.Builds[-1]
    version, code = app.CurrentVersion, app.CurrentVersionCode
    require(re.fullmatch(r"\d+\.\d+\.\d+", version), "Expected a stable version")
    require((build.versionName, build.versionCode) == (version, code),
            "Latest build and CurrentVersion fields disagree")

    git = ["git", "-C", str(checkout)]
    release = f"refs/tags/v{version}^{{commit}}"
    commit = subprocess.check_output(git + ["rev-parse", "--verify", release], text=True).strip()
    require(build.commit == commit, f"v{version} points to {commit}, not {build.commit}")
    source = Path("build") / PACKAGE
    archive = Path("listing.tar").resolve()
    subprocess.run(git + ["archive", "-o", str(archive), commit, str(LISTINGS)], check=True)
    with tarfile.open(archive) as tar:
        tar.extractall(source, filter="data")

    Path("repo").mkdir()
    update.insert_localized_app_metadata(apps)
    update.ingest_screenshots_from_repo_dir(apps)
    fields = {
        "name": "title.txt",
        "summary": "short_description.txt",
        "description": "full_description.txt",
        "whatsNew": f"changelogs/{code}.txt",
    }
    for locale in ("en-US", "de-DE"):
        imported = app.localized.get(locale, {})
        for key, filename in fields.items():
            expected = (source / LISTINGS / locale / filename).read_text(encoding="utf-8").strip()
            require(expected and imported.get(key, "").strip() == expected,
                    f"Missing or changed {locale} {key} after import")

    artwork = app.localized["en-US"]
    require(artwork.get("featureGraphic") and artwork.get("icon"), "Missing artwork")
    require(artwork.get("phoneScreenshots") == [f"{i}.png" for i in range(1, 9)],
            "Expected all eight phone screenshots in publication order")
    print(f"Cirrus {version} ({code}) at {commit}: both listings and all graphics imported.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="Local Cirrus repository with release tags")
    checkout = parser.parse_args().checkout.resolve()
    with TemporaryDirectory() as work, chdir(work):
        check(checkout)
