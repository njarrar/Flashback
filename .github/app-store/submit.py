"""Gets the App Store version for the app in this repo ready and sends it for review,
through the App Store Connect API.

The version and build number come from the Xcode project. If App Store Connect has no
version by that number yet, the script renames a version that was never released (one
being prepared, or one Apple sent back), or makes a new one after a release. A version
still waiting for review is pulled back first only when REPLACE is "true". It then picks
the uploaded build with that number, the "What's New" text, description and keywords from
app-store/listing, and the App Review contact and notes. A language folder in
app-store/listing that App Store Connect doesn't have yet is added, with its name,
subtitle and store page.

    python submit.py

Settings come from the environment:
    ASC_KEY_ID, ASC_ISSUER_ID, ASC_KEY_P8   the App Store Connect API key (see app-store/README.md)
    REVIEW_PHONE                            the phone number App Review can call
    REVIEW_EMAIL, REVIEW_NAME               who App Review contacts

The App Review notes come from app-store/review-notes.txt.
    SUBMIT                                  "true" sends the version for review
    REPLACE                                 "true" pulls back a version waiting for review
    ATTACHMENT                              a file (such as a screen recording) to attach to the App
                                            Review details, in place of any attached before
    SCREENSHOTS                             "true" puts app-store/screenshots/<lang>/ on the version,
                                            in place of the iPhone screenshots there
    PREVIEWS                                a folder of flashback-app-store-preview-<lang>.mp4 files (from
                                            the video-ad release) to put on the version as app previews

The build must already be uploaded. Apple says what is
still missing when the submission fails.
"""
import hashlib
import os
import pathlib
import re
import sys
import time

import jwt
import requests

BUNDLE_ID = "com.njarrar.backthen"
API = "https://api.appstoreconnect.apple.com"
ROOT = pathlib.Path(__file__).parents[2]
NOTES = (ROOT / "app-store" / "review-notes.txt").read_text(encoding="utf-8").strip()
# Apple takes at most 4000 characters of App Review notes.
assert len(NOTES) <= 4000, f"app-store/review-notes.txt has {len(NOTES)} characters; Apple takes 4000."
SUPPORT_URL = (ROOT / "app-store" / "support-url.txt").read_text(encoding="utf-8").strip()
PROJECT = (ROOT / "ios" / "BackThen.xcodeproj" / "project.pbxproj").read_text(encoding="utf-8")
VERSION = re.search(r"MARKETING_VERSION = ([0-9.]+);", PROJECT).group(1)
BUILD = re.search(r"CURRENT_PROJECT_VERSION = ([0-9]+);", PROJECT).group(1)
LISTING = ROOT / "app-store" / "listing"
SHOTS = ROOT / "app-store" / "screenshots"
# 6.9" and 6.7" iPhones share this type. Apple scales it down for smaller iPhones.
SHOT_TYPE = "APP_IPHONE_67"
PREVIEW_TYPE = "IPHONE_67"
# Versions Apple has released, or approved for release.
RELEASED = {"READY_FOR_SALE", "READY_FOR_DISTRIBUTION", "PROCESSING_FOR_DISTRIBUTION", "PENDING_DEVELOPER_RELEASE",
            "PENDING_APPLE_RELEASE", "ACCEPTED", "REPLACED_WITH_NEW_VERSION", "REMOVED_FROM_SALE",
            "DEVELOPER_REMOVED_FROM_SALE"}
EDITABLE = {"PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED", "INVALID_BINARY"}
WAITING = {"WAITING_FOR_REVIEW", "IN_REVIEW"}


def token():
    now = int(time.time())
    return jwt.encode(
        {"iss": os.environ["ASC_ISSUER_ID"], "iat": now, "exp": now + 1200, "aud": "appstoreconnect-v1"},
        os.environ["ASC_KEY_P8"],
        algorithm="ES256",
        headers={"kid": os.environ["ASC_KEY_ID"], "typ": "JWT"},
    )


def call(method, path, body=None, soft=False, **params):
    r = requests.request(method, API + path, json=body, params=params,
                         headers={"Authorization": f"Bearer {token()}"}, timeout=60)
    if r.status_code >= 400:
        try:
            errors = r.json().get("errors", [])
        except ValueError:
            errors = []
            print(f"  Non-JSON error body: {r.text[:200]}")
        for e in errors:
            print(f"  {e.get('title')}: {e.get('detail')}")
            # Apple lists what blocks a review under associatedErrors.
            for assoc in (e.get("meta") or {}).get("associatedErrors", {}).values():
                for a in assoc:
                    print(f"    - {a.get('title')}: {a.get('detail')}")
        if soft:
            print(f"  {method} {path} answered {r.status_code}")
            return None
        sys.exit(f"{method} {path} failed with {r.status_code}")
    return r.json() if r.content else {}


def editable_app_info(app):
    infos = [i for i in call("GET", f"/v1/apps/{app['id']}/appInfos")["data"]
             if i["attributes"].get("state", i["attributes"].get("appStoreState")) != "READY_FOR_DISTRIBUTION"]
    if not infos:
        sys.exit("No editable appInfo record found in App Store Connect.")
    return infos[0]


def check(app, version):
    """Prints every store field, per language, and says whether all of them are filled in."""
    ok = True

    def show(label, value, required=True):
        nonlocal ok
        filled = value not in (None, "", [], 0)
        if required:
            ok &= filled
        tag = "ok  " if filled else ("MISSING" if required else "opt ")
        text = str(value).replace("\n", " ")
        print(f"  {tag} {label}: {text[:70] + '...' if len(text) > 70 else text}")

    v = version["attributes"]
    print("Version:")
    show("version", v.get("versionString"))
    show("copyright", v.get("copyright"))
    show("release", v.get("releaseType"))
    build = call("GET", f"/v1/appStoreVersions/{version['id']}/build").get("data")
    show("build", build and build["attributes"]["version"])

    info = editable_app_info(app)
    print("App information:")
    show("primaryCategory", (call("GET", f"/v1/appInfos/{info['id']}/primaryCategory").get("data") or {}).get("id"))
    show("secondaryCategory", (call("GET", f"/v1/appInfos/{info['id']}/secondaryCategory").get("data") or {}).get("id"), required=False)
    show("content rights", app["attributes"].get("contentRightsDeclaration"))
    for loc in call("GET", f"/v1/appInfos/{info['id']}/appInfoLocalizations")["data"]:
        a = loc["attributes"]
        print(f"App information, {a['locale']}:")
        show("name", a.get("name"))
        show("subtitle", a.get("subtitle"))
        show("privacy policy URL", a.get("privacyPolicyUrl"))

    for loc in call("GET", f"/v1/appStoreVersions/{version['id']}/appStoreVersionLocalizations")["data"]:
        a = loc["attributes"]
        print(f"Store page, {a['locale']}:")
        show("description", a.get("description"))
        show("keywords", a.get("keywords"))
        show("promotional text", a.get("promotionalText"))
        show("support URL", a.get("supportUrl"))
        sets = call("GET", f"/v1/appStoreVersionLocalizations/{loc['id']}/appScreenshotSets")["data"]
        for s in sets:
            shots = call("GET", f"/v1/appScreenshotSets/{s['id']}/appScreenshots")["data"]
            show(f"screenshots {s['attributes']['screenshotDisplayType']}", len(shots))
        if not sets:
            show("screenshots", 0)
        for s in call("GET", f"/v1/appStoreVersionLocalizations/{loc['id']}/appPreviewSets")["data"]:
            videos = call("GET", f"/v1/appPreviewSets/{s['id']}/appPreviews")["data"]
            print(f"  app previews {s['attributes']['previewType']}: {len(videos)}")
    return ok


def state(version):
    a = version["attributes"]
    return a.get("appVersionState") or a.get("appStoreState")


def versions(app):
    return call("GET", f"/v1/apps/{app['id']}/appStoreVersions", **{"filter[platform]": "IOS", "limit": 50})["data"]


def pull_back(app, version):
    """Cancels the review of a version still waiting for one, so it can be changed."""
    for s in call("GET", "/v1/reviewSubmissions", **{
            "filter[app]": app["id"], "filter[platform]": "IOS",
            "filter[state]": "WAITING_FOR_REVIEW,IN_REVIEW"})["data"]:
        call("PATCH", f"/v1/reviewSubmissions/{s['id']}", {"data": {
            "type": "reviewSubmissions", "id": s["id"], "attributes": {"canceled": True}}})
    for _ in range(30):
        version = call("GET", f"/v1/appStoreVersions/{version['id']}")["data"]
        if state(version) in EDITABLE:
            return version
        time.sleep(10)
    sys.exit(f"Version {version['attributes']['versionString']} is still {state(version)}.")


def target_version(app):
    """The version numbered as in the Xcode project, renamed or made if need be."""
    all_versions = versions(app)
    for v in all_versions:
        if v["attributes"]["versionString"] == VERSION:
            print(f"Version {VERSION} is {state(v)}.")
            return v
    open_ones = [v for v in all_versions if state(v) not in RELEASED]
    if open_ones:
        v = open_ones[0]
        old = v["attributes"]["versionString"]
        print(f"Version {old} was never released and is {state(v)}.")
        if state(v) in WAITING:
            if os.environ.get("REPLACE") != "true":
                sys.exit(f"Version {old} is waiting for review. Run again with replace on to send {VERSION} in its place.")
            v = pull_back(app, v)
            print(f"Pulled version {old} back from review.")
        elif state(v) not in EDITABLE:
            sys.exit(f"Version {old} can't be changed while it is {state(v)}.")
        # Same record, new number: Apple's messages about it and its store page stay.
        v = call("PATCH", f"/v1/appStoreVersions/{v['id']}", {"data": {
            "type": "appStoreVersions", "id": v["id"], "attributes": {"versionString": VERSION}}})["data"]
        print(f"Renamed version {old} to {VERSION}.")
        return v
    v = call("POST", "/v1/appStoreVersions", {"data": {
        "type": "appStoreVersions", "attributes": {"platform": "IOS", "versionString": VERSION, "releaseType": "AFTER_APPROVAL"},
        "relationships": {"app": {"data": {"type": "apps", "id": app["id"]}}}}})["data"]
    print(f"Made version {VERSION}.")
    return v


def attach_build(app, version):
    """Picks the uploaded build with the project's build number, once Apple has processed it."""
    for _ in range(60):
        builds = call("GET", "/v1/builds", **{
            "filter[app]": app["id"], "filter[version]": BUILD,
            "filter[preReleaseVersion.version]": VERSION, "filter[preReleaseVersion.platform]": "IOS"})["data"]
        if builds and builds[0]["attributes"].get("processingState") == "VALID":
            call("PATCH", f"/v1/appStoreVersions/{version['id']}/relationships/build",
                 {"data": {"type": "builds", "id": builds[0]["id"]}})
            print(f"Build {BUILD} picked.")
            return
        print(f"Waiting for build {VERSION} ({BUILD}): {builds[0]['attributes'].get('processingState') if builds else 'not uploaded yet'}")
        time.sleep(30)
    sys.exit(f"Build {VERSION} ({BUILD}) never showed up. Run the App Store workflow first.")


def text(folder, name):
    f = folder / name
    return f.read_text(encoding="utf-8").strip() if f.exists() else None


def add_languages(app, version):
    """Adds missing languages and syncs name/subtitle updates from app-store/listing."""
    folders = sorted(p for p in LISTING.iterdir() if p.is_dir())
    info = editable_app_info(app)
    infos = call("GET", f"/v1/appInfos/{info['id']}/appInfoLocalizations")["data"]
    en = next(l for l in infos if l["attributes"]["locale"] == "en-US")["attributes"]
    by_locale = {l["attributes"]["locale"]: l for l in infos}
    for folder in folders:
        want_name = text(folder, "name.txt")
        want_sub = text(folder, "subtitle.txt")
        if folder.name not in by_locale:
            # The App Store takes fewer languages than the app speaks (no Persian), so a
            # language it refuses is skipped and the app still ships in it.
            if call("POST", "/v1/appInfoLocalizations", {"data": {
                "type": "appInfoLocalizations",
                "attributes": {"locale": folder.name, "name": want_name,
                               "subtitle": want_sub, "privacyPolicyUrl": en.get("privacyPolicyUrl")},
                "relationships": {"appInfo": {"data": {"type": "appInfos", "id": info["id"]}}}}},
                    soft=True) is None:
                print(f"The App Store does not take {folder.name}, so it has no store page there.")
                continue
            print(f"Added {folder.name} name and subtitle.")
        else:
            existing = by_locale[folder.name]
            attrs = {}
            if want_name and existing["attributes"].get("name") != want_name:
                attrs["name"] = want_name
            if want_sub and existing["attributes"].get("subtitle") != want_sub:
                attrs["subtitle"] = want_sub
            if attrs:
                call("PATCH", f"/v1/appInfoLocalizations/{existing['id']}", {"data": {
                    "type": "appInfoLocalizations", "id": existing["id"], "attributes": attrs}})
                print(f"Updated {folder.name} {', '.join(attrs)}.")

    pages = call("GET", f"/v1/appStoreVersions/{version['id']}/appStoreVersionLocalizations")["data"]
    en = next(l for l in pages if l["attributes"]["locale"] == "en-US")["attributes"]
    have = {l["attributes"]["locale"] for l in pages}
    for folder in folders:
        if folder.name not in have:
            attributes = {"locale": folder.name, "description": text(folder, "description.txt"),
                          "keywords": text(folder, "keywords.txt"), "supportUrl": SUPPORT_URL}
            if en.get("marketingUrl"):
                attributes["marketingUrl"] = en["marketingUrl"]
            if call("POST", "/v1/appStoreVersionLocalizations", {"data": {
                "type": "appStoreVersionLocalizations", "attributes": attributes,
                "relationships": {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": version["id"]}}}}},
                    soft=True) is None:
                print(f"The App Store does not take {folder.name}, so it has no store page there.")
                continue
            print(f"Added {folder.name} store page.")


def whats_new(app, version):
    """Sets "What's New" from the listing files (the first release has none), and syncs
    description, keywords, and promotional text whenever they differ from git."""
    first = not any(state(v) in RELEASED for v in versions(app))
    pages = call("GET", f"/v1/appStoreVersions/{version['id']}/appStoreVersionLocalizations")["data"]
    for loc in pages:
        folder = LISTING / loc["attributes"]["locale"]
        attributes = {}
        # Every page links to the support page in app-store/support-url.txt.
        if loc["attributes"].get("supportUrl") != SUPPORT_URL:
            attributes["supportUrl"] = SUPPORT_URL
        for field, name in (
            ("description", "description.txt"),
            ("keywords", "keywords.txt"),
            ("promotionalText", "promotional-text.txt"),
        ):
            want = text(folder, name)
            if want and loc["attributes"].get(field) != want:
                attributes[field] = want
        notes = folder / "release-notes.txt"
        if not first and notes.exists():
            attributes["whatsNew"] = notes.read_text(encoding="utf-8").strip()
        if attributes:
            call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {
                "type": "appStoreVersionLocalizations", "id": loc["id"], "attributes": attributes}})
    print("What's New, description, keywords, promotional text and support URL synced.")


def upload(path, kind, relationship, **extra):
    """Reserves, sends and commits one file with Apple's upload operations."""
    data = path.read_bytes()
    a = call("POST", f"/v1/{kind}", {"data": {
        "type": kind, "attributes": {"fileName": path.name, "fileSize": len(data), **extra},
        "relationships": relationship}})["data"]
    for op in a["attributes"]["uploadOperations"]:
        part = data[op["offset"]:op["offset"] + op["length"]]
        headers = {h["name"]: h["value"] for h in op.get("requestHeaders") or []}
        requests.request(op["method"], op["url"], data=part, headers=headers, timeout=300).raise_for_status()
    call("PATCH", f"/v1/{kind}/{a['id']}", {"data": {
        "type": kind, "id": a["id"],
        "attributes": {"uploaded": True, "sourceFileChecksum": hashlib.md5(data).hexdigest()}}})
    return a


def wait(kind, ids, name, tries=40):
    for _ in range(tries):
        states = [(call("GET", f"/v1/{kind}/{i}")["data"]["attributes"].get("assetDeliveryState") or {}).get("state")
                  for i in ids]
        if "FAILED" in states:
            sys.exit(f"Apple could not take {name}.")
        if all(st == "COMPLETE" for st in states):
            return
        time.sleep(15)
    sys.exit(f"Apple is still processing {name}.")


def screenshots(version):
    """Puts each language's screenshots on the version, in file name order, in place of
    the iPhone screenshots there. A language whose shots are already the same is left alone."""
    for loc in call("GET", f"/v1/appStoreVersions/{version['id']}/appStoreVersionLocalizations")["data"]:
        locale = loc["attributes"]["locale"]
        # A folder for the exact locale (zh-Hant, ja) wins over one for the language (en for
        # en-GB, en-AU and en-CA).
        folder = SHOTS / locale if (SHOTS / locale).is_dir() else SHOTS / locale.split("-")[0]
        files = sorted(folder.glob("*.png"))
        if not files:
            print(f"No screenshots for {locale} in the repo, so its screenshots stay.")
            continue
        sets = call("GET", f"/v1/appStoreVersionLocalizations/{loc['id']}/appScreenshotSets")["data"]
        mine = next((s for s in sets if s["attributes"]["screenshotDisplayType"] == SHOT_TYPE), None)
        if mine:
            now = [x["attributes"].get("sourceFileChecksum")
                   for x in call("GET", f"/v1/appScreenshotSets/{mine['id']}/appScreenshots")["data"]]
            if now == [hashlib.md5(f.read_bytes()).hexdigest() for f in files]:
                print(f"Screenshots for {locale} are already up to date.")
                continue
        # Older shots in other iPhone sizes would show on those iPhones in place of the new ones.
        for s in sets:
            if s["attributes"]["screenshotDisplayType"].startswith("APP_IPHONE") and s is not mine:
                call("DELETE", f"/v1/appScreenshotSets/{s['id']}")
        if mine:
            for x in call("GET", f"/v1/appScreenshotSets/{mine['id']}/appScreenshots")["data"]:
                call("DELETE", f"/v1/appScreenshots/{x['id']}")
        else:
            mine = call("POST", "/v1/appScreenshotSets", {"data": {
                "type": "appScreenshotSets", "attributes": {"screenshotDisplayType": SHOT_TYPE},
                "relationships": {"appStoreVersionLocalization": {
                    "data": {"type": "appStoreVersionLocalizations", "id": loc["id"]}}}}})["data"]
        ids = [upload(f, "appScreenshots", {"appScreenshotSet": {
            "data": {"type": "appScreenshotSets", "id": mine["id"]}}})["id"] for f in files]
        wait("appScreenshots", ids, f"the {locale} screenshots")
        print(f"Put {len(ids)} screenshots on {locale}.")


def previews(version, folder):
    """Puts each language's app preview video on the version, in place of the one there.
    A language whose preview is already the same is left alone."""
    for loc in call("GET", f"/v1/appStoreVersions/{version['id']}/appStoreVersionLocalizations")["data"]:
        locale = loc["attributes"]["locale"]
        video = folder / f"flashback-app-store-preview-{locale.split('-')[0]}.mp4"
        if not video.exists():
            print(f"No app preview for {locale}, so its previews stay.")
            continue
        sets = call("GET", f"/v1/appStoreVersionLocalizations/{loc['id']}/appPreviewSets")["data"]
        mine = next((s for s in sets if s["attributes"]["previewType"] == PREVIEW_TYPE), None)
        if mine:
            now = call("GET", f"/v1/appPreviewSets/{mine['id']}/appPreviews")["data"]
            if [x["attributes"].get("sourceFileChecksum") for x in now] == [hashlib.md5(video.read_bytes()).hexdigest()]:
                print(f"App preview for {locale} is already up to date.")
                continue
            for x in now:
                call("DELETE", f"/v1/appPreviews/{x['id']}")
        else:
            mine = call("POST", "/v1/appPreviewSets", {"data": {
                "type": "appPreviewSets", "attributes": {"previewType": PREVIEW_TYPE},
                "relationships": {"appStoreVersionLocalization": {
                    "data": {"type": "appStoreVersionLocalizations", "id": loc["id"]}}}}})["data"]
        # The poster frame: the Today screen, a few seconds in.
        a = upload(video, "appPreviews", {"appPreviewSet": {"data": {"type": "appPreviewSets", "id": mine["id"]}}},
                   mimeType="video/mp4", previewFrameTimeCode="00:00:02:00")
        wait("appPreviews", [a["id"]], f"the {locale} app preview", tries=80)
        print(f"Put the app preview on {locale}.")


def attach(detail, path):
    """Attaches a file to the App Review details, in place of any attached before."""
    for old in call("GET", f"/v1/appStoreReviewDetails/{detail['id']}/appStoreReviewAttachments")["data"]:
        call("DELETE", f"/v1/appStoreReviewAttachments/{old['id']}")
    a = upload(path, "appStoreReviewAttachments", {"appStoreReviewDetail": {
        "data": {"type": "appStoreReviewDetails", "id": detail["id"]}}})
    wait("appStoreReviewAttachments", [a["id"]], path.name)
    print(f"Attached {path.name} for App Review.")


def main():
    app = call("GET", "/v1/apps", **{"filter[bundleId]": BUNDLE_ID})["data"][0]
    print(f"App: {app['attributes']['name']}, project version {VERSION} ({BUILD})")

    version = target_version(app)
    if state(version) not in EDITABLE:
        sys.exit(f"Version {VERSION} is {state(version)}, so there is nothing to send.")
    attach_build(app, version)
    add_languages(app, version)
    whats_new(app, version)
    if os.environ.get("SCREENSHOTS") == "true":
        screenshots(version)
    if os.environ.get("PREVIEWS"):
        previews(version, pathlib.Path(os.environ["PREVIEWS"]))

    name = os.environ.get("REVIEW_NAME", "").split(" ", 1)
    details = {
        "contactFirstName": name[0],
        "contactLastName": name[1] if len(name) > 1 else "",
        "contactEmail": os.environ["REVIEW_EMAIL"],
        "contactPhone": os.environ["REVIEW_PHONE"],
        "demoAccountRequired": False,
        "notes": NOTES,
    }
    existing = call("GET", f"/v1/appStoreVersions/{version['id']}/appStoreReviewDetail").get("data")
    if existing:
        call("PATCH", f"/v1/appStoreReviewDetails/{existing['id']}",
             {"data": {"type": "appStoreReviewDetails", "id": existing["id"], "attributes": details}})
    else:
        existing = call("POST", "/v1/appStoreReviewDetails", {"data": {
            "type": "appStoreReviewDetails", "attributes": details,
            "relationships": {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": version["id"]}}}}})["data"]
    print("App Review contact and notes set.")
    if os.environ.get("ATTACHMENT"):
        attach(existing, pathlib.Path(os.environ["ATTACHMENT"]))

    if not check(app, version):
        sys.exit("Fill in the fields above first. Nothing was sent for review.")

    if os.environ.get("SUBMIT") != "true":
        print("Not sending for review (SUBMIT is off).")
        return

    # A submission that already holds this version (one Apple sent back) is sent again as it
    # is, so Apple's messages stay with it. Apple won't add the version to a second one.
    holding = empty = None
    for sub in call("GET", "/v1/reviewSubmissions", **{
            "filter[app]": app["id"], "filter[platform]": "IOS", "limit": 50})["data"]:
        st = sub["attributes"].get("state")
        its = call("GET", f"/v1/reviewSubmissions/{sub['id']}/items", include="appStoreVersion")["data"]
        mine = any(((i["relationships"].get("appStoreVersion") or {}).get("data") or {}).get("id") == version["id"]
                   for i in its)
        print(f"Submission {sub['id']}: {st}, items {[i['attributes'].get('state') for i in its]}"
              f"{', holds this version' if mine else ''}")
        if mine and st not in ("COMPLETE", "COMPLETING", "CANCELING"):
            holding = (sub, its)
        elif not its and st == "READY_FOR_REVIEW":
            empty = sub
    if holding:
        submission, items = holding
    else:
        submission = empty or call("POST", "/v1/reviewSubmissions", {"data": {
            "type": "reviewSubmissions", "attributes": {"platform": "IOS"},
            "relationships": {"app": {"data": {"type": "apps", "id": app["id"]}}}}})["data"]
        call("POST", "/v1/reviewSubmissionItems", {"data": {
            "type": "reviewSubmissionItems",
            "relationships": {
                "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": submission["id"]}},
                "appStoreVersion": {"data": {"type": "appStoreVersions", "id": version["id"]}}}}})
        items = []
    # Apple won't take a sent-back submission again until its items are marked resolved.
    for item in items:
        if item["attributes"].get("state") not in (None, "READY_FOR_REVIEW", "ACCEPTED", "APPROVED"):
            call("PATCH", f"/v1/reviewSubmissionItems/{item['id']}", {"data": {
                "type": "reviewSubmissionItems", "id": item["id"], "attributes": {"resolved": True}}}, soft=True)
    call("PATCH", f"/v1/reviewSubmissions/{submission['id']}", {"data": {
        "type": "reviewSubmissions", "id": submission["id"], "attributes": {"submitted": True}}})
    print(f"Version {version['attributes']['versionString']} sent for App Review.")


if __name__ == "__main__":
    main()
