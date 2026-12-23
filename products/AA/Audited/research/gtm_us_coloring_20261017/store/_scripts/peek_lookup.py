import json, sys, glob, os

# usage: python -I peek_lookup.py <dir_with_json> [glob]
d = sys.argv[1]
pat = sys.argv[2] if len(sys.argv) > 2 else "*.json"
for f in sorted(glob.glob(os.path.join(d, pat))):
    try:
        j = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        print(os.path.basename(f), "PARSE-ERR", e)
        continue
    rc = j.get("resultCount")
    print("==", os.path.basename(f), "resultCount=", rc)
    for r in j.get("results", []):
        print("  trackId=%s | %s | bundle=%s | seller=%s | artist=%s | price=%s | genre=%s | rel=%s | curVer=%s (%s) | ratingCnt=%s avg=%s | curCnt=%s curAvg=%s | adv=%s | langs=%s | ipad_ss=%s ss=%s" % (
            r.get("trackId"), r.get("trackName"), r.get("bundleId"), r.get("sellerName"), r.get("artistName"),
            r.get("price"), r.get("primaryGenreName"), (r.get("releaseDate") or "")[:10],
            r.get("version"), (r.get("currentVersionReleaseDate") or "")[:10],
            r.get("userRatingCount"), r.get("averageUserRating"),
            r.get("userRatingCountForCurrentVersion"), r.get("averageUserRatingForCurrentVersion"),
            r.get("contentAdvisoryRating"), len(r.get("languageCodesISO2A") or []),
            len(r.get("ipadScreenshotUrls") or []), len(r.get("screenshotUrls") or [])))
