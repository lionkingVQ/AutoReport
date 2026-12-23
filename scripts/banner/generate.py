#!/usr/bin/env python3
"""
Banner CSV Generator cho Adsinhouse.
Tạo file CSV daily banner từ config JSON.

Cách dùng:
    python3 scripts/banner/generate.py                              # Dùng campaign mặc định
    python3 scripts/banner/generate.py campaigns/golden_week.json   # Chỉ định campaign
    python3 scripts/banner/generate.py campaigns/golden_week.json output.csv  # Chỉ định output

Output mặc định: scripts/banner/output/<campaign_name>.csv
"""

import json
import csv
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SCRIPT_DIR, "data")
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "output")

# CSV columns theo đúng format Adsinhouse
CSV_COLUMNS = [
    "ten_chien_dich", "ten_du_an", "quoc_gia", "ngon_ngu",
    "start_ios", "end_ios", "start_android", "end_android",
    "start_web", "end_web", "status", "daily",
    "sales_ios", "sales_android", "sales_web",
    "sub_ios", "sub_android", "sub_web",
    "top1_ios", "top1_android", "top1_web",
    "top1_ios_list", "top1_android_list", "top1_web_list",
    "top2_ios", "top2_android", "top2_web",
    "top3_ios", "top3_android", "top3_web",
    "top4_ios", "top4_android", "top4_web",
    "popup_ios", "popup_android", "popup_web",
    "version_ios", "version_android", "version_web",
]

# Platform labels cho naming convention
PLATFORM_LABEL = {"ios": "IOS", "android": "Android", "web": "web"}


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def entry(name="", package="", link="", button="", image="", action="", description="", title=""):
    """Tạo 1 banner entry string."""
    return (
        f"name: {name}\n"
        f"package: {package}\n"
        f"link: {link}\n"
        f"button: {button}\n"
        f"image: {image}\n"
        f"action: {action}\n"
        f"description: {description}\n"
        f"title: {title}"
    )


def join_entries(entries):
    """Nối nhiều banner entries bằng separator #."""
    return "\n#\n".join(e for e in entries if e)


def resolve_image(value):
    """Xử lý image: URL giữ nguyên, tên file giữ nguyên (không thêm base URL)."""
    if not value:
        return ""
    return value


def ensure_ext(filename, ext):
    """Thêm extension nếu filename chưa có và không phải URL."""
    if not filename or filename.startswith("http"):
        return filename
    if "." in filename.split("/")[-1]:
        return filename
    return f"{filename}.{ext}"


class BannerGenerator:
    def __init__(self, banners_path, campaign_path):
        self.B = load_json(banners_path)
        self.C = load_json(campaign_path)
        self.locale_map = self.B["locale_map"]
        self.kanji_map = self.B["kanji_target_map"]

    # ── Helpers ──────────────────────────────────────────────

    def locale(self, lang):
        return self.locale_map.get(lang, lang)

    def kanji_target(self, lang):
        return self.kanji_map.get(lang, lang)

    def banner_name(self, position, platform_type, country, lang, display_name):
        """Tạo tên banner theo convention.
        Platform: IOS / Android / web
        Country prefix chỉ khi country không phải 'vn' hoặc 'all'
        """
        plat = PLATFORM_LABEL[platform_type]
        needs_country = country not in ("vn", "all")
        if needs_country:
            return f"daily_{position}_{plat}_{country}_{lang}_{display_name}"
        return f"daily_{position}_{plat}_{lang}_{display_name}"

    def get_dates(self, market):
        """Lấy dates phù hợp (active hoặc inactive)."""
        if market.get("active_dates", True):
            return self.C["dates"]
        return self.C.get("dates_inactive", self.C["dates"])

    # ── Feature banner (app) ────────────────────────────────

    def feature_image(self, banner_id, lang, position, market):
        """Image cho feature banner, check campaign override khi top1 + event."""
        if position == "top1" and market.get("has_event"):
            overrides = self.C.get("image_overrides", {})
            if banner_id in overrides and lang in overrides[banner_id]:
                return resolve_image(overrides[banner_id][lang])
        feat = self.B["features"].get(banner_id, {})
        # Ưu tiên: images[lang] > image_template
        if "images" in feat and lang in feat["images"]:
            return resolve_image(feat["images"][lang])
        if "image_template" in feat:
            return feat["image_template"].format(lang=lang) + ".png"
        return ""

    def build_feature_app(self, banner_id, lang, position, country, market, platform_type):
        feat = self.B["features"].get(banner_id)
        if not feat:
            return None
        name = self.banner_name(position, platform_type, country, lang, feat["display_name"])
        image = self.feature_image(banner_id, lang, position, market)
        if feat.get("action") == "link":
            link = feat.get("links", {}).get(lang, feat.get("link", ""))
        else:
            link = ""
        return entry(name=name, image=image, action=feat["action"], link=link)

    # ── Event banner (app) ──────────────────────────────────

    def build_event_app(self, lang, position, country, platform_type):
        ev = self.C["event_banner"]
        name = self.banner_name(position, platform_type, country, lang, ev["display_name"])
        image = ensure_ext(resolve_image(ev["images"].get(lang, "")), "png")
        return entry(name=name, image=image, action=ev["action"])

    # ── Cross-app top1 (ezami, todaii_super) ────────────────

    def build_cross_top1(self, banner_id, lang, platform_type):
        """Cross-app top1 promo — KHÔNG dùng country prefix."""
        banner = self.B["cross_apps_top1"].get(banner_id)
        if not banner:
            return None
        plat = PLATFORM_LABEL[platform_type]
        name = f"daily_top1_{plat}_{lang}_{banner['display_name']}"

        package = ""
        link = ""
        if banner["action"] == "package":
            package = banner.get(f"{platform_type}_id", "")
        elif banner["action"] == "link":
            link = banner.get(f"{platform_type}_link", "")

        if "images" in banner:
            img_key = lang if lang in banner["images"] else "all"
            image = resolve_image(banner["images"].get(img_key, ""))
        elif "image_template" in banner:
            image = banner["image_template"].format(lang=lang) + ".png"
        else:
            image = ""

        return entry(name=name, package=package, link=link, image=image, action=banner["action"])

    # ── Cross-promo top3 ────────────────────────────────────

    def build_cross_promo(self, banner_id, lang, platform_type):
        promo = self.B["cross_promos"].get(banner_id)
        if not promo:
            return None

        name_lang = promo.get("name_lang_override", lang)
        plat = PLATFORM_LABEL[platform_type]
        name = f"daily_top3_{plat}_{name_lang}_appcheo{promo['name_suffix']}"

        action = promo.get("action", "package")
        package = ""
        link = ""
        if action == "package":
            package = promo.get(f"{platform_type}_id", "")
            link = promo.get("link", "")
        elif action == "link":
            link = promo.get(f"{platform_type}_link", promo.get("link", ""))

        image = promo.get("image_file", resolve_image(promo.get("image", "")))
        loc = promo["localization"].get(lang, promo["localization"].get("en", {}))

        return entry(
            name=name, package=package, link=link,
            button=loc.get("button", ""),
            image=image, action=action,
            description=loc.get("description", ""),
            title=loc.get("title", ""),
        )

    # ── Web banner ──────────────────────────────────────────

    def web_link(self, feature_id, lang):
        """Tạo web link cho feature."""
        locale = self.locale(lang)
        feat = self.B["web_features"].get(feature_id, {})
        if "path" in feat:
            path = feat["path"]
        elif "path_template" in feat:
            path = feat["path_template"].format(
                locale=locale,
                kanji_target=self.kanji_target(lang),
            )
        else:
            return ""
        return f"https://mazii.net/{locale}{path}"

    def web_image(self, feature_id, lang):
        feat = self.B["web_features"].get(feature_id, {})
        overrides = feat.get("image_overrides", {})
        if lang in overrides:
            return overrides[lang]
        template = feat.get("image_template", "")
        return template.format(lang=lang) if template else ""

    def build_web_feature(self, feature_id, lang, position, country):
        feat = self.B["web_features"].get(feature_id)
        if not feat:
            return None
        name = self.banner_name(position, "web", country, lang, feat["display_name"])
        link = feat.get("links", {}).get(lang) or feat.get("url") or self.web_link(feature_id, lang)
        image = self.web_image(feature_id, lang)
        return entry(name=name, link=link, image=image, action="link")

    def build_event_web(self, lang, position, country):
        """Event banner cho web (dùng link)."""
        ev = self.C["event_banner"]
        name = self.banner_name(position, "web", country, lang, ev["display_name"])
        image = ensure_ext(resolve_image(ev["images"].get(lang, "")), "webp")
        link = ev.get("web_links", {}).get(lang, "")
        action = ev.get("web_action", "link") if link else ""
        return entry(name=name, link=link, image=image, action=action)

    def build_event_static_web(self, lang, country):
        """Event banner web top4 (chỉ hình, không action)."""
        ev = self.C["event_banner"]
        name = self.banner_name("top4", "web", country, lang, ev["display_name"])
        image = ensure_ext(resolve_image(ev["images"].get(lang, "")), "webp")
        return entry(name=name, image=image)

    def build_top4_web_feature(self, feature_id, lang, position, country):
        """Feature banner cho top4_web — dùng ảnh fallback 'en' nếu lang không trong supported_langs."""
        feat = self.B.get("top4_web_features", {}).get(feature_id)
        if not feat:
            return None
        supported = feat.get("supported_langs", [])
        img_lang = lang if (not supported or lang in supported) else "en"
        name = self.banner_name(position, "web", country, lang, feat["display_name"])
        image = feat["image_template"].format(lang=img_lang) + ".webp"
        return entry(name=name, image=image)

    # ── Build 1 cell (list of banners cho 1 position+platform) ──

    def is_event_platform(self, platform_type):
        """Check platform có hiện event không. Default: tất cả."""
        allowed = self.C.get("event_platforms", ["ios", "android", "web"])
        return platform_type in allowed

    def build_app_cell(self, banner_list, lang, position, country, market, platform_type):
        """Build nội dung 1 ô CSV cho app (ios hoặc android)."""
        entries = []
        for bid in banner_list:
            if bid == "event":
                if self.is_event_platform(platform_type):
                    entries.append(self.build_event_app(lang, position, country, platform_type))
            elif bid in self.B["features"]:
                entries.append(self.build_feature_app(bid, lang, position, country, market, platform_type))
            elif bid in self.B["cross_promos"]:
                entries.append(self.build_cross_promo(bid, lang, platform_type))
            elif bid in self.B["cross_apps_top1"]:
                entries.append(self.build_cross_top1(bid, lang, platform_type))
        return join_entries([e for e in entries if e])

    def build_web_cell(self, banner_list, lang, position, country, market):
        """Build nội dung 1 ô CSV cho web."""
        entries = []
        for bid in banner_list:
            if bid == "event":
                if self.is_event_platform("web"):
                    entries.append(self.build_event_web(lang, position, country))
            elif bid == "event_static":
                if self.is_event_platform("web"):
                    entries.append(self.build_event_static_web(lang, country))
            elif bid in self.B["web_features"]:
                entries.append(self.build_web_feature(bid, lang, position, country))
            elif bid in self.B.get("top4_web_features", {}):
                entries.append(self.build_top4_web_feature(bid, lang, position, country))
        return join_entries([e for e in entries if e])

    # ── Build 1 row (1 market) ──────────────────────────────

    def build_row(self, market):
        country = market["country"]
        lang = market["language"]
        dates = self.get_dates(market)

        # Chỉ dòng đầu tiên có campaign name + project
        is_first = market == self.C["markets"][0]

        row = {col: "" for col in CSV_COLUMNS}

        if is_first:
            row["ten_chien_dich"] = self.C["campaign_name"]
            row["ten_du_an"] = self.C["project"]

        row["quoc_gia"] = country
        row["ngon_ngu"] = lang
        row["start_ios"] = dates["start_ios"]
        row["end_ios"] = dates["end_ios"]
        row["start_android"] = dates["start_android"]
        row["end_android"] = dates["end_android"]
        row["start_web"] = dates["start_web"]
        row["end_web"] = dates["end_web"]
        row["status"] = self.C.get("status", "active")
        row["daily"] = self.C.get("type", "daily")

        # Top 1: _list columns chứa banners, cột gốc để trống
        top1 = market.get("top1_app", [])
        row["top1_ios_list"] = self.build_app_cell(top1, lang, "top1", country, market, "ios")
        row["top1_android_list"] = self.build_app_cell(top1, lang, "top1", country, market, "android")

        top1_web = market.get("top1_web", [])
        row["top1_web_list"] = self.build_web_cell(top1_web, lang, "top1", country, market)

        # Top 2
        top2 = market.get("top2_app", [])
        row["top2_ios"] = self.build_app_cell(top2, lang, "top2", country, market, "ios")
        row["top2_android"] = self.build_app_cell(top2, lang, "top2", country, market, "android")

        top2_web = market.get("top2_web", [])
        row["top2_web"] = self.build_web_cell(top2_web, lang, "top2", country, market)

        # Top 3
        top3 = market.get("top3_app", [])
        row["top3_ios"] = self.build_app_cell(top3, lang, "top3", country, market, "ios")
        row["top3_android"] = self.build_app_cell(top3, lang, "top3", country, market, "android")

        # Top 4 web
        top4_web = market.get("top4_web", [])
        row["top4_web"] = self.build_web_cell(top4_web, lang, "top4", country, market)

        # Popup
        popup = market.get("popup_app", [])
        if popup:
            row["popup_ios"] = self.build_app_cell(popup, lang, "popup", country, market, "ios")
            row["popup_android"] = self.build_app_cell(popup, lang, "popup", country, market, "android")
        popup_web = market.get("popup_web", [])
        if popup_web:
            row["popup_web"] = self.build_web_cell(popup_web, lang, "popup", country, market)

        return row

    # ── Generate CSV ────────────────────────────────────────

    def generate(self, output_path):
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

        rows = [self.build_row(m) for m in self.C["markets"]]

        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
            writer.writeheader()
            writer.writerows(rows)

        print(f"CSV đã tạo: {output_path}")
        print(f"  - {len(rows)} markets")
        print(f"  - Campaign: {self.C['campaign_name']}")
        return output_path


def main():
    banners_path = os.path.join(DATA_DIR, "banners.json")

    # Campaign file: argument hoặc tìm file đầu tiên trong campaigns/
    if len(sys.argv) > 1:
        campaign_arg = sys.argv[1]
        if os.path.isabs(campaign_arg):
            campaign_path = campaign_arg
        else:
            campaign_path = os.path.join(DATA_DIR, campaign_arg)
    else:
        campaigns_dir = os.path.join(DATA_DIR, "campaigns")
        files = sorted(f for f in os.listdir(campaigns_dir) if f.endswith(".json"))
        if not files:
            print("Không tìm thấy file campaign nào trong data/campaigns/")
            sys.exit(1)
        campaign_path = os.path.join(campaigns_dir, files[0])
        print(f"Dùng campaign: {files[0]}")

    # Output path
    if len(sys.argv) > 2:
        output_path = sys.argv[2]
    else:
        campaign_data = load_json(campaign_path)
        name = campaign_data.get("campaign_name", "output").replace(" ", "_")
        output_path = os.path.join(OUTPUT_DIR, f"{name}.csv")

    gen = BannerGenerator(banners_path, campaign_path)
    gen.generate(output_path)


if __name__ == "__main__":
    main()
