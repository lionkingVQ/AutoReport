"""Season / mechanic classifiers shared by CSV builders (my own code, public data only)."""
import re

HALLOWEEN = r"halloween|spooky|pumpkin|ghost|witch|haunt|broomstick|creepy|vampire|spine-chilling|macabre|nightmare|cute chills|scary|\bboo\b|fear pack|treat time|skeleton"
THANKS = r"thanksgiving|feast of colors|gratitude|harvest"
BF = r"black friday|cyber monday|bfcm"
XMAS = r"christmas|xmas|santa|advent|holiday|festive|frosted|nutcracker|reindeer|gift to color|fir to home|robin|merry|season to|noel|jolly|ho ho"
NEWYEAR = r"new year|new-year"
VAL = r"valentine|color the love|romantic|besties|love is in the air|\blove\b"
EASTER = r"easter|bunny|egg hunt|blossom|lucky green|st\.? ?patrick|spring"
MOTHER = r"mother|\bmom\b|mama"
FATHER = r"father|\bdad\b"
SUMMER = r"summer|beach|vacation|picnic"
SCHOOL = r"back to school|study break|school"
FALL = r"autumn|cozy fall|fall cuties|\bfall\b|leaves|sweater weather|woodland"
WORLDCUP = r"football|world cup|soccer|fifa"
AWARE = r"black history|women.s day|earth month|earth day|pride month|world children|mental health day|navratri|\bbali\b|wildlife|friendship day|children day|diwali|lunar|ramadan|\beid\b|hanukkah|kwanzaa|data protection day|international art day|art day|may the 4th|history month|international [a-z]+ day|world [a-z]+ day"


def season(title, subtitle, detail, start, kind=None, source="event"):
    text = " ".join([title or "", subtitle or "", detail or ""]).lower()
    d = (start or "")[:10]
    if len(d) < 10:
        return "unknown"
    y, m, dd = int(d[:4]), int(d[5:7]), int(d[8:10])
    md = m * 100 + dd
    if re.search(BF, text):
        return f"Black Friday / Cyber Monday {y}"
    if re.search(HALLOWEEN, text) and 901 <= md <= 1115:
        return f"Halloween {y}"
    if re.search(THANKS, text) and 1001 <= md <= 1205:
        return f"Thanksgiving {y}"
    if re.search(NEWYEAR, text) and (md >= 1215 or md <= 115):
        return f"New Year {y + 1 if md >= 1215 else y}"
    explicit_xmas = re.search(r"christmas|xmas|santa|advent|new year", text)
    if re.search(XMAS, text) and (md >= 1115 or (md <= 106 and explicit_xmas)):
        yr = y if md >= 1115 else y - 1
        return f"Christmas / Holiday {yr}"
    if (re.search(r"valentine", text) and 115 <= md <= 220) or (re.search(VAL, text) and 201 <= md <= 214):
        return f"Valentine {y}"
    if re.search(r"st\.? ?patrick|saint patrick|green glow|lucky green", text) and 301 <= md <= 320:
        return f"St. Patrick's Day {y}"
    if re.search(MOTHER, text) and 415 <= md <= 520:
        return f"Mother's Day {y}"
    if re.search(FATHER, text) and 520 <= md <= 620:
        return f"Father's Day {y}"
    if re.search(EASTER, text) and 301 <= md <= 531:
        return f"Easter / Spring {y}"
    if re.search(SCHOOL, text) and 801 <= md <= 930:
        return f"Back-to-school {y}"
    if re.search(SUMMER, text) and 601 <= md <= 831:
        return f"Summer {y}"
    if re.search(FALL, text) and 901 <= md <= 1130:
        return f"Fall / Autumn {y}"
    if re.search(WORLDCUP, text) and 501 <= md <= 731:
        return f"World Cup {y} (US host)"
    if re.search(AWARE, text):
        return f"Awareness / cultural day {y}"
    if re.search(r"winter|snow", text) and 1115 <= md <= 1231:
        return f"Christmas / Holiday {y}"
    if re.search(r"winter|snow", text) and (md <= 228):
        return f"Winter {y} (post-holiday)"
    return "non-seasonal"


def tags(title, subtitle, detail, kind):
    text = " ".join([title or "", subtitle or "", detail or ""]).lower()
    t = []
    if re.search(r"disney|mickey|godzilla|star wars|neopet|peanuts|smurf|bat-fam|sheep detectives|cocomelon|bob ross|charlie brown|snoopy", text):
        t.append("IP/collab thương hiệu")
    if re.search(r"advent|calendar|12 days|25 gifts|every day", text):
        t.append("lịch đếm ngược/quà mỗi ngày")
    if (kind or "").upper() == "CHALLENGE" or re.search(r"challenge|share your|color together|together online", text):
        t.append("thử thách/cộng đồng")
    if re.search(r"tutorial|learn how|how to|basics|shading|shade|pencil art|patterns|embroidery|like an artist", text):
        t.append("hướng dẫn kỹ thuật")
    if re.search(r"new tool|marker|brush|pan and zoom|import|palette|tools", text):
        t.append("ra tính năng/công cụ")
    if re.search(r"book|pages|pack|collection|album|premiere", text) or (kind or "").upper() == "PREMIERE":
        t.append("sách/bộ tranh mới")
    if re.search(r"foldable|unfold|screen", text):
        t.append("gắn thiết bị mới (foldable)")
    return t
