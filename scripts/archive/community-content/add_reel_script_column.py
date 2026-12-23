import csv
import glob
import os
import re
from typing import Dict, Iterable, List, Optional, Tuple

from openpyxl import load_workbook


RAW_DIR = os.path.join("Raw Data", "Social Data", "Raw Data")
AUDITED_DIR = os.path.join("Raw Data", "Social Data", "Audited")
SCRIPT_COL = "script"


def clean_text(text: Optional[str]) -> str:
    if text is None:
        return ""
    text = str(text)
    text = re.sub(r"https?://\S+", "", text)
    text = text.replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{2,}", "\n", text)
    return text.strip(" \n")


def extract_hashtags(text: str) -> List[str]:
    return [tag.lstrip("#") for tag in re.findall(r"#[\w\u00C0-\u024F\u0400-\u04FF\u4E00-\u9FFF_]+", text)]


def strip_hashtags(text: str) -> str:
    return re.sub(r"#[\w\u00C0-\u024F\u0400-\u04FF\u4E00-\u9FFF_]+", "", text).strip()


def split_units(text: str) -> List[str]:
    base = strip_hashtags(clean_text(text))
    if not base:
        return []
    parts = re.split(r"[\n.!?;|]+", base)
    units = []
    for part in parts:
        part = re.sub(r"\s+", " ", part).strip(" -:,")
        if part:
            units.append(part)
    return units


def trim_sentence(text: str, limit: int = 80) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    clipped = text[: limit - 1].rsplit(" ", 1)[0].strip()
    return (clipped or text[: limit - 1]).rstrip(",.;:") + "…"


def load_audited_metadata() -> Dict[str, Dict[str, str]]:
    metadata: Dict[str, Dict[str, str]] = {}
    for path in glob.glob(os.path.join(AUDITED_DIR, "*.csv")):
        with open(path, "r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                link = (row.get("Link to Post") or "").strip()
                if not link:
                    continue
                metadata[link] = {
                    "pillar": (row.get("Pillar") or "").strip(),
                    "topic": (row.get("Topic") or "").strip(),
                    "angle": (row.get("Angle") or "").strip(),
                    "channel": (row.get("Channel") or "").strip(),
                    "platform": (row.get("Platform") or "").strip(),
                    "country": (row.get("Country") or "").strip(),
                }
    return metadata


def detect_context(filename: str) -> Tuple[str, str]:
    name = os.path.basename(filename).lower()
    if "_vn_" in name or "mazii vn" in name:
        country = "VN"
    elif "_tw_" in name:
        country = "TW"
    elif "_id_" in name:
        country = "ID"
    else:
        country = "EN"

    if "igpage" in name:
        platform = "Instagram"
    elif "tiktok" in name:
        platform = "TikTok"
    else:
        platform = "Facebook"
    return country, platform


def detect_mode(content: str, meta: Dict[str, str], platform: str) -> str:
    text = content.lower()
    topic = (meta.get("topic") or "").lower()
    angle = (meta.get("angle") or "").lower()
    pillar = (meta.get("pillar") or "").lower()

    edu_markers = [
        "jlpt",
        "vocab",
        "vocabulary",
        "grammar",
        "kanji",
        "nihongo",
        "learnjapanese",
        "studyjapanese",
        "日本語",
        "日文",
        "kosakata",
        "belajar",
    ]
    promo_markers = ["premium", "discount", "sale", "upgrade", "flashcard", "notebook", "feature", "app"]
    humor_markers = ["fun", "troll", "meme", "funny", "haha", "quirky", "animal", "trend", "comedy", "viral"]

    if any(marker in text for marker in promo_markers) or pillar == "product" or pillar == "sale":
        return "promo"
    if any(marker in text for marker in edu_markers) or "jlpt" in topic or "useful" in pillar:
        return "education"
    if any(marker in angle for marker in humor_markers) or any(marker in topic for marker in humor_markers):
        return "humor"
    if platform == "Instagram" and "reel" in text:
        return "humor"
    return "general"


def localized_labels(country: str) -> Dict[str, str]:
    if country == "TW":
        return {
            "hook": "鉤子",
            "scene1": "畫面1",
            "scene2": "畫面2",
            "scene3": "畫面3",
            "cta": "CTA",
            "save": "引導收藏這支 Reel 方便複習",
            "follow": "引導追蹤 Mazii 看更多日語短影音",
            "learn": "快速帶出重點詞或情境",
            "react": "放大觀眾會笑或驚訝的瞬間",
            "fallback": "先用第一秒畫面建立情境，再補一句字幕說明",
        }
    if country == "ID":
        return {
            "hook": "Hook",
            "scene1": "Adegan 1",
            "scene2": "Adegan 2",
            "scene3": "Adegan 3",
            "cta": "CTA",
            "save": "ajak simpan reel ini buat review",
            "follow": "ajak follow Mazii untuk reel Jepang berikutnya",
            "learn": "tampilkan kosakata atau konteks inti secara cepat",
            "react": "fokuskan momen yang bikin kaget atau lucu",
            "fallback": "buka dengan visual paling kuat lalu tambahkan subtitle penjelas singkat",
        }
    if country == "EN":
        return {
            "hook": "Hook",
            "scene1": "Scene 1",
            "scene2": "Scene 2",
            "scene3": "Scene 3",
            "cta": "CTA",
            "save": "prompt viewers to save this reel for review",
            "follow": "prompt viewers to follow Mazii for more Japanese reels",
            "learn": "surface the key vocabulary or learning point fast",
            "react": "amplify the most surprising or funny beat",
            "fallback": "open with the strongest visual and add one clarifying subtitle",
        }
    return {
        "hook": "Hook",
        "scene1": "Cảnh 1",
        "scene2": "Cảnh 2",
        "scene3": "Cảnh 3",
        "cta": "CTA",
        "save": "kêu gọi lưu reel để ôn lại",
        "follow": "kêu gọi follow Mazii để xem thêm reel học tiếng Nhật",
        "learn": "chèn nhanh từ khóa hoặc ý chính cần học",
        "react": "nhấn vào khoảnh khắc gây cười hoặc gây ngạc nhiên nhất",
        "fallback": "mở bằng visual mạnh nhất rồi thêm một dòng subtitle giải thích",
    }


def build_script(content: str, country: str, platform: str, meta: Dict[str, str]) -> str:
    labels = localized_labels(country)
    cleaned = clean_text(content)
    units = split_units(cleaned)
    hashtags = extract_hashtags(cleaned)
    mode = detect_mode(cleaned, meta, platform)
    topic = meta.get("topic", "")
    angle = meta.get("angle", "")

    hook_source = units[0] if units else ""
    if hook_source:
        hook = trim_sentence(hook_source, 70)
    elif angle:
        hook = trim_sentence(angle, 70)
    elif topic:
        hook = trim_sentence(topic, 70)
    else:
        hook = labels["fallback"]

    if mode == "education":
        scene1 = trim_sentence(hook_source or labels["learn"], 88)
        if len(units) > 1:
            scene2 = trim_sentence(units[1], 88)
        elif hashtags:
            scene2 = trim_sentence(" / ".join(hashtags[:4]), 88)
        else:
            scene2 = labels["learn"]
        if len(units) > 2:
            scene3 = trim_sentence(units[2], 88)
        else:
            scene3 = labels["save"]
        cta = labels["save"]
    elif mode == "promo":
        scene1 = trim_sentence(hook_source or labels["fallback"], 88)
        if len(units) > 1:
            scene2 = trim_sentence(units[1], 88)
        else:
            scene2 = trim_sentence("Nhấn nhanh vào lợi ích chính của Mazii/app", 88) if country == "VN" else (
                "Highlight the main benefit of the app quickly" if country == "EN" else (
                    "快速帶出 Mazii 的主要好處" if country == "TW" else "Tunjukkan manfaat utama aplikasi dengan cepat"
                )
            )
        scene3 = labels["follow"] if platform == "Facebook" else labels["save"]
        cta = labels["follow"]
    else:
        scene1 = trim_sentence(hook_source or labels["fallback"], 88)
        if len(units) > 1:
            scene2 = trim_sentence(units[1], 88)
        elif angle:
            scene2 = trim_sentence(angle, 88)
        else:
            scene2 = labels["react"]
        if len(units) > 2:
            scene3 = trim_sentence(units[2], 88)
        elif hashtags:
            scene3 = trim_sentence(" / ".join(hashtags[:4]), 88)
        else:
            scene3 = labels["follow"]
        cta = labels["follow"]

    parts = [
        f"{labels['hook']}: {hook}",
        f"{labels['scene1']}: {scene1}",
        f"{labels['scene2']}: {scene2}",
        f"{labels['scene3']}: {scene3}",
        f"{labels['cta']}: {cta}",
    ]
    return " | ".join(parts)


def append_script_to_csv(path: str, metadata: Dict[str, Dict[str, str]]) -> Tuple[int, int]:
    country, platform = detect_context(path)
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        headers = reader.fieldnames or []

    updated = 0
    if SCRIPT_COL not in headers:
        headers = headers + [SCRIPT_COL]

    for row in rows:
        post_type = (row.get("Post Type") or "").strip().lower()
        if post_type == "reel":
            link = (row.get("Link to Post") or "").strip()
            meta = metadata.get(link, {})
            row[SCRIPT_COL] = build_script(row.get("Content", ""), meta.get("country") or country, meta.get("platform") or platform, meta)
            updated += 1
        else:
            row.setdefault(SCRIPT_COL, "")

    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    return len(rows), updated


def append_script_to_xlsx(path: str, metadata: Dict[str, Dict[str, str]]) -> Tuple[int, int]:
    country, platform = detect_context(path)
    wb = load_workbook(path)
    ws = wb[wb.sheetnames[0]]

    header_row = [cell.value for cell in ws[1]]
    header_map = {str(value): idx + 1 for idx, value in enumerate(header_row) if value is not None}

    if SCRIPT_COL in header_map:
        script_col_idx = header_map[SCRIPT_COL]
    else:
        script_col_idx = ws.max_column + 1
        ws.cell(row=1, column=script_col_idx, value=SCRIPT_COL)

    post_type_idx = header_map.get("Post Type")
    content_idx = header_map.get("Content")
    link_idx = header_map.get("Link to Post")

    updated = 0
    for row_idx in range(2, ws.max_row + 1):
        post_type = ws.cell(row=row_idx, column=post_type_idx).value if post_type_idx else None
        if str(post_type or "").strip().lower() == "reel":
            content = ws.cell(row=row_idx, column=content_idx).value if content_idx else ""
            link = (ws.cell(row=row_idx, column=link_idx).value or "").strip() if link_idx else ""
            meta = metadata.get(link, {})
            script = build_script(str(content or ""), meta.get("country") or country, meta.get("platform") or platform, meta)
            ws.cell(row=row_idx, column=script_col_idx, value=script)
            updated += 1
        else:
            ws.cell(row=row_idx, column=script_col_idx, value="")

    wb.save(path)
    return ws.max_row - 1, updated


def main() -> None:
    metadata = load_audited_metadata()
    targets = sorted(glob.glob(os.path.join(RAW_DIR, "*.xlsx"))) + sorted(glob.glob(os.path.join(RAW_DIR, "*.csv")))
    for path in targets:
        if path.lower().endswith(".xlsx"):
            total, updated = append_script_to_xlsx(path, metadata)
        else:
            total, updated = append_script_to_csv(path, metadata)
        print(f"{os.path.basename(path)}: rows={total}, reel_scripts={updated}")


if __name__ == "__main__":
    main()
