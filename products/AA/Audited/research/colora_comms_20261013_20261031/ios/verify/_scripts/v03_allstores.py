"""V03 — ĐƯỜNG ĐỘC LẬP: iTunes Lookup id=6755427681 trên MỌI cửa hàng App Store (≈175), không chỉ 27 cửa hàng của agent thu thập.
Mục tiêu: tìm cửa hàng có app + lượt đánh giá mà agent thu thập chưa kiểm; so phiên bản/ngày phát hành theo từng cửa hàng.
usage: python -I -X utf8 v03_allstores.py
Ghi <verify>/v03_allstores_lookup.csv và <MEDIA>/allstores/lookup_<cc>.json
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

CODES = """ag ai ar bb bm bo br bs bz ca cl co cr dm do ec gd gt gy hn jm kn ky lc mx ms ni pa pe py sr sv tc tt us uy vc ve vg
al am at az be bg by ch cy cz de dk ee es fi fr gb ge gr hr hu ie is it kg kz lt lu lv md me mk mt nl no pl pt ro rs ru se si sk tj tm tr ua uz xk
au bn bt cn fj fm hk id in jp kh kr la lk mm mn mo mv my np nr nz pg ph pk pw sb sg th to tw vn vu
ae ao bf bh bj bw cd cg ci cm cv dz eg ga gh gm gw il iq jo ke kw lb lr ly ma mg ml mr mu mw mz na ne ng om qa rw sa sc sl sn st sz td tn tz ug ye za zm zw""".split()
COLLECTOR = set("us gb ca au nz ie de at ch fr be es mx it nl se fi no dk br pt jp kr sg ph in za".split())
OUT = V.MEDIA / "allstores"
OUT.mkdir(parents=True, exist_ok=True)


def main():
    codes = list(dict.fromkeys(CODES))
    print("storefronts to check:", len(codes))
    rows = []
    for i, cc in enumerate(codes):
        url = f"https://itunes.apple.com/lookup?id={V.APP}&country={cc}"
        st, b = V.get(url, "en-US", tries=3)
        if st in (403, 429) or (isinstance(st, str) and st.startswith("ERR")):
            time.sleep(8)
            st, b = V.get(url, "en-US", tries=2)
        row = {"cc": cc, "in_collector_27": cc in COLLECTOR, "http": st, "bytes": len(b), "resultCount": "",
               "trackName": "", "version": "", "currentVersionReleaseDate": "", "userRatingCount": "",
               "averageUserRating": "", "price": "", "formattedPrice": "", "languages": "", "fetched_utc": V.utcnow()}
        try:
            j = json.loads(b.decode("utf-8"))
            row["resultCount"] = j.get("resultCount")
            if j.get("resultCount"):
                r = j["results"][0]
                (OUT / f"lookup_{cc}.json").write_bytes(b)
                row.update({
                    "trackName": r.get("trackName"), "version": r.get("version"),
                    "currentVersionReleaseDate": r.get("currentVersionReleaseDate"),
                    "userRatingCount": r.get("userRatingCount"), "averageUserRating": r.get("averageUserRating"),
                    "price": r.get("price"), "formattedPrice": r.get("formattedPrice"),
                    "languages": ",".join(r.get("languageCodesISO2A") or []),
                })
        except Exception as e:  # noqa: BLE001
            row["trackName"] = "PARSE_ERR " + repr(e)[:60]
        rows.append(row)
        if row["resultCount"]:
            print(i, cc, row["resultCount"], row["trackName"], row["version"], row["currentVersionReleaseDate"], row["userRatingCount"], flush=True)
        elif (i % 20) == 0:
            print(i, cc, st, "…", flush=True)
        time.sleep(1.3)
    V.write_csv(V.VERIFY / "v03_allstores_lookup.csv", rows)
    have = [r for r in rows if r["resultCount"]]
    print("storefronts with app:", len(have), "of", len(rows))
    tot = sum(int(r["userRatingCount"] or 0) for r in have)
    print("sum userRatingCount all storefronts:", tot)
    new = [r for r in have if not r["in_collector_27"]]
    print("storefronts WITH app NOT in collector 27:", [(r["cc"], r["userRatingCount"]) for r in new])
    errs = [r["cc"] for r in rows if r["http"] != 200]
    print("non-200:", errs)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
