#!/usr/bin/env bash
# Chạy lại snapshot công khai App Store Mỹ (CHỈ endpoint công khai; KHÔNG Sensor Tower/AppTweak).
# usage: bash fetch_all.sh <store_dir>
# sau đó: python -I -X utf8 build_snapshot.py <store_dir> && python -I -X utf8 finalize.py <store_dir>
# (finalize.py đọc _raw/charts, _raw/play; ghi đè các CSV cùng tên — copy sang thư mục ngày mới trước nếu muốn giữ bản cũ)
set -u
STORE="${1:?store_dir}"
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
IDS="1183717726 1062006344 6752579720 1517805311 1027352017 1009442510 6741319460 6745823845 6755427681 1407852246 1557392270 1274972321 1420058690 1528595748 571800810 493145008 1317978215 1355384062 1318233975 1360270159 6745960433 1031002863 1424916256 1241675283 1093108529 6810562342 6761757565 6759081967"
PLAY="com.mwm.procolor com.sumoing.recolor com.fungamesforfree.colorfy com.abovegames.coloringcozyhome com.DefaultCompany.ColorGoods app.getcolora.android com.pixel.art.coloring.color.number com.oakever.zencolor com.europosit.pixelcoloring com.oakever.paintbynumber com.finch.finch com.calm.android com.getsomeheadspace.android"
mkdir -p "$STORE/_raw/lookup" "$STORE/_raw/charts" "$STORE/_raw/web" "$STORE/_raw/play"

# 1) iTunes Lookup (storefront US)
for id in $IDS; do
  curl -sS -A "$UA" -m 30 -o "$STORE/_raw/lookup/id_$id.json" "https://itunes.apple.com/lookup?id=$id&country=us"; sleep 1
done

# 2) Bảng xếp hạng: iTunes RSS cũ (6 feed x 9 genre; trả tối đa 100 dòng) + Apple Marketing Tools RSS v2 (chỉ top-free/top-paid tổng; domain cũ trả 301 -> dùng -L)
for feed in topgrossingapplications topfreeapplications toppaidapplications topgrossingipadapplications topfreeipadapplications toppaidipadapplications; do
  for g in ALL 6027 6016 6012 6013 6014 7012 7003 6018; do
    if [ "$g" = "ALL" ]; then url="https://itunes.apple.com/us/rss/$feed/limit=200/json"; else url="https://itunes.apple.com/us/rss/$feed/limit=200/genre=$g/json"; fi
    curl -sS -A "$UA" -m 40 -o "$STORE/_raw/charts/legacy_${feed}_${g}.json" "$url"; sleep 0.6
  done
done
for feed in top-free top-paid; do
  curl -sSL -A "$UA" -m 40 -o "$STORE/_raw/charts/amt_us_${feed}_100.json" "https://rss.applemarketingtools.com/api/v2/us/apps/$feed/100/apps.json"; sleep 1
done

# 3) Trang App Store (JSON nhúng serialized-server-data). Lưu đuôi .page.txt (dữ liệu không tin cậy; không chạy). Cần Accept-Language en-US.
for id in $IDS; do
  curl -sSL -A "$UA" -m 45 -H "Accept-Language: en-US,en;q=0.9" -o "$STORE/_raw/web/id_$id.page.txt" "https://apps.apple.com/us/app/id$id"; sleep 1.2
done

# 4) Google Play (số công khai là TOÀN CẦU)
for pkg in $PLAY; do
  curl -sSL -A "$UA" -m 40 -H "Accept-Language: en-US,en;q=0.9" -o "$STORE/_raw/play/$pkg.page.txt" "https://play.google.com/store/apps/details?id=$pkg&hl=en&gl=us"; sleep 1.2
done
echo "done -> $STORE/_raw"
