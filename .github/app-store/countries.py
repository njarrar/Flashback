"""Lists where the app is on sale and turns on the countries in TURN_ON, through the
App Store Connect API.

    python countries.py

Settings come from the environment:
    ASC_KEY_ID, ASC_ISSUER_ID, ASC_KEY_P8   the App Store Connect API key (see app-store/README.md)
    TURN_ON                                 country codes to make available, split by spaces or
                                            commas, or "EU" for the 27 European Union countries.
                                            Empty only lists.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from submit import BUNDLE_ID, call  # noqa: E402

EU = ("AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT NLD POL PRT "
      "ROU SVK SVN ESP SWE").split()


def main():
    want = set()
    for word in re.split(r"[\s,]+", os.environ.get("TURN_ON", "").strip().upper()):
        if word == "EU":
            want |= set(EU)
        elif word:
            want.add(word)
    app = call("GET", "/v1/apps", **{"filter[bundleId]": BUNDLE_ID})["data"][0]
    avail = call("GET", f"/v1/apps/{app['id']}/appAvailabilityV2")["data"]
    print(f"Available in new countries automatically: {avail['attributes'].get('availableInNewTerritories')}")
    rows, path, params = [], f"/v2/appAvailabilities/{avail['id']}/territoryAvailabilities", {"limit": 200, "include": "territory"}
    while path:
        page = call("GET", path, **params)
        rows += page["data"]
        nxt = page.get("links", {}).get("next")
        path, params = (nxt.replace("https://api.appstoreconnect.apple.com", ""), {}) if nxt else (None, {})
    on, off = [], []
    for r in rows:
        code = r["relationships"]["territory"]["data"]["id"]
        a = r["attributes"]
        (on if a.get("available") else off).append(code)
        if code in EU or code in want or a.get("contentStatuses") not in (None, [], ["AVAILABLE"]):
            print(f"  {code}: available={a.get('available')} status={a.get('contentStatuses')}")
        if code in want and not a.get("available"):
            done = call("PATCH", f"/v1/territoryAvailabilities/{r['id']}", {"data": {
                "type": "territoryAvailabilities", "id": r["id"], "attributes": {"available": True}}}, soft=True)
            print(f"    turned on {code}" if done is not None else f"    could not turn on {code}")
    print(f"On in {len(on)} countries, off in {len(off)}: {' '.join(sorted(off))}")
    if want:
        print("After the change:")
        for r in call("GET", path or f"/v2/appAvailabilities/{avail['id']}/territoryAvailabilities",
                      limit=200, include="territory")["data"]:
            code = r["relationships"]["territory"]["data"]["id"]
            if code in want:
                print(f"  {code}: available={r['attributes'].get('available')} status={r['attributes'].get('contentStatuses')}")


if __name__ == "__main__":
    main()
