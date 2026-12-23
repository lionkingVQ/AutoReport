"""Build promise_vs_review.csv: promises taken from each app's public App Store US listing (title/subtitle/description/IAP, read 2026-10-17)
vs counts of review evidence (confirm / refute) in the RSS sample. Rule-based families; quotes trimmed to <=15 words.
"""
import csv, sys, pathlib, re, datetime as dt, json, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lexicon as L
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(10_000_000)
VOICE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice")
RAW = VOICE / "raw"
W0 = dt.date(2026, 7, 18); W1 = dt.date(2026, 10, 17)
R = lambda p: re.compile(p, re.I)
IDS = {"Lake": "1183717726", "Pigment": "1062006344", "Infinity": "6752579720", "ColorPop": "1517805311", "Recolor": "1027352017", "Colorfy": "1009442510",
       "CozyHome": "6741319460", "ColorGoods": "6745823845", "Colora": "6755427681", "HappyColor": "1407852246", "ZenColor": "1557392270",
       "PixelArt": "1274972321", "PaintByNumber": "1420058690", "Finch": "1528595748", "Calm": "571800810", "Headspace": "493145008"}
GROUP = {a: ("G1" if a in ("Lake","Pigment","Infinity","ColorPop","Recolor","Colorfy","CozyHome","ColorGoods","Colora") else "G2" if a in ("HappyColor","ZenColor","PixelArt","PaintByNumber") else "G3") for a in IDS}

# ---- evidence families: (confirm_regex, refute_regex, confirm_needs_rating>=4) -------------------------------------------------
F = {}
F["FREE_ACCESS"] = (
    R(r"(plenty|lots|enough|many|a lot|so many|great|good|nice|decent) (of )?free (pages|pictures|pics|images|content|options|stuff)|free (pages|pictures|pics|version|content) (are|is) (plenty|enough|great|good|nice|decent)|"
      r"(love|like|appreciate|glad|thankful|grateful) (that |how |the fact that )?(it'?s|it is|its|this is|the app is) (completely |totally |100% |mostly |almost |really )?free|don'?t (even )?need (premium|to pay|a subscription|to subscribe|to spend)|"
      r"(completely|totally|100%|entirely) free|free to (play|use|color)|no (paywall|subscription|in-?app purchases?)|without (paying|a subscription)"),
    R(r"\bnot free\b|isn'?t free|isnt free|nothing('?s| is)? free|\bno free\b|barely any free|(says|said|advertis\w+|claims?|listed|labell?ed|called) (as |it'?s |that it'?s |it is )?(a )?(\"|')?free|free (but|until|then|except|only)|"
      r"(everything|most|almost everything|nearly everything|all|every) (is |are |of it is )?(locked|behind|paid|premium|costs?)|\bonly (a )?(few|handful|couple|\d+) (free|pages|pictures|colou?rs|pics)|have to pay|need (to pay|premium|a subscription)|must pay|pay (for|to)|paywall|\blocked\b"), True)
F["BILLING"] = (
    R(r"(easy|simple|smooth|painless|no problem|no hassle|quick) (to )?(cancel|refund)|cancel(l?ed)? (easily|without (any )?(problem|issue|hassle)|no problem)|"
      r"(?<!non )(?<!not )(?<!un)\b(great|excellent|helpful|responsive|fast|friendly) (customer )?(service|support)|(free )?trial.{0,40}(cancel(l?ed)? (before|in time|easily)|no charge|wasn'?t charged|not charged)"),
    R(r"charg(ed|es|ing)|\bbill(ed|ing)\b|refund|cancel(l?ed|l?ing)? (but|and|my|it|the|still)|(couldn'?t|can'?t|cannot|unable to) cancel|hard to cancel|auto[- ]?renew|(surprise|unexpected|hidden) (charge|fee)|"
      r"free trial.{0,60}(charged|billed|took|cost)|(took|taking|stole) .{0,20}money|without (my )?(consent|permission|knowing)|dispute|unsubscri"), False)
F["ARTISTS"] = (
    R(r"(beautiful|gorgeous|stunning|amazing|great|talented|wonderful|lovely|incredible|love)\b.{0,25}\b(artists?|artwork|illustrations?|drawings?|art\b)|(artists?|artwork|illustrations?|drawings?) (are|is|look|looks|were|was) (so |really |very )?(beautiful|gorgeous|stunning|amazing|great|talented|wonderful|lovely|incredible)"),
    R(r"\bai\b|\ba\.i\.|artificial intelligence|\bslop\b|ai[- ]generated|chat ?gpt|midjourney|stolen art|not (real|human) artists|(ugly|low[- ]quality|sloppy|blurry|lazy) (pictures|pages|art|drawings|designs|images)"), True)
F["AI_FEATURE"] = (
    R(r"(love|like|enjoy|amazing|awesome|cool|fun|great|best|neat|impressed) (the )?(ai|ai (art|generator|feature|drawing|tool|pictures|images|coloring))|(ai|generator|photo to (art|coloring)|turn(ed)? (my )?(photo|picture|pet)).{0,40}(love|like|amazing|awesome|cool|fun|great|works?|perfect)|"
      r"(create|created|make|made|generate|generated) (my own|custom|your own|a custom|my) (pages?|coloring|pictures?|drawings?)|(my|own) (photo|pet|picture|dog|cat).{0,30}(coloring|page)"),
    R(r"ai (slop|garbage|trash|art is|hate)|hate (the )?ai|\bno ai\b|stop using ai|ai (is )?ruin\w*|ai (is )?(stealing|theft|destroy\w*)|why (does it have to be|is there|did you add) ai|stolen art|(not|isn'?t) (real|human) art|(don'?t|do not) (like|want|support) ai|ai generated|ai[- ]generated|using ai|uses ai"), True)
F["RELAX"] = (None, None, True)      # special: flags relax_calm_sleep_stress (4-5) vs not_relaxing_complaint / ads+relax (<=3)
F["FRESH"] = (
    R(r"new (pages|pictures|pics|images|designs|drawings|books|content|coloring|releases)( |\s)?(every|each|daily|weekly|often|all the time|regularly|monthly)|(every|each) (day|week|month).{0,25}(new|fresh)|(new|fresh) (pages|pictures|pics|images|designs|drawings|books|content) (every|each|daily|weekly|often|regularly|all the time)|"
      r"(updat\w+|added|releas\w+) (new )?(pages|pictures|pics|images|designs|drawings|books|content)? ?(daily|weekly|often|regularly|every|monthly|all the time)|daily (new|pictures|pages|puzzle|challenge)|so many (pictures|pages|designs|options|categories)|huge (variety|selection)|"
      r"(great|wide|nice|good|huge|big|large|endless|unlimited) (variety|selection)|variety of (pictures|pages|designs|images|pics|categories|options|subjects|topics)"),
    R(r"no new (pages|pictures|pics|images|designs|drawings|books|content)|same (pictures|pages|images|designs|pics|ones)|\b(repetitive|repeat\w*|recycled|reused)\b|(ran|run|running) out|finished (all|every)|colored (all|every)|"
      r"(not|don'?t|doesn'?t|isn'?t|aren'?t) (enough|many|much) (new )?(pages|pictures|pics|images|designs|content|variety|options|updates)|(need|want|wish|please add|add) more (pages|pictures|pics|images|designs|content|variety|categories|books)|"
      r"hasn'?t (been )?(updated|added)|(rarely|never) (updated|adds?|new)|nothing new|not (any )?new (pages|pictures|content)"), True)
F["TOOLS"] = (
    R(r"(love|great|amazing|awesome|nice|good|best|realistic|so many|variety of|lots of|many) (the )?(brush(es)?|tools?|pencils?|markers?|blend\w*|palettes?|textures?|colou?rs|shades?|gradients?|layers?|effects?)|"
      r"(brush(es)?|tools?|pencils?|markers?|blend\w*|palettes?|textures?|gradients?|layers?) (are|is|feel|feels|work|works) (so |really |very )?(great|amazing|awesome|nice|good|realistic|smooth|perfect|fun)|apple pencil (works|support\w*|is (great|perfect)|feels)|works? (great|well|perfectly) with (my )?apple pencil"),
    R(r"(brush(es)?|tools?|colou?rs?|palettes?|shades?|textures?|pencils?|markers?|effects?|gradients?) (are |is |all |mostly |most of )?(locked|limited|premium|paywall\w*|behind|cost\w*|restricted)|only (a )?(few|handful|couple|\d+) (colou?rs?|brushes|tools|palettes|shades)|"
      r"(locked|limited|no|few|lack of|not enough|need more|wish (there were )?more) (brush(es)?|tools?|colou?rs?|palettes?|shades?|textures?|pencils?|markers?|effects?|gradients?)|(have|need) premium (for|to) (use|get|unlock|access|change|pick)|"
      r"doesn'?t (work|support) (with )?(my )?apple pencil|(apple )?pencil (doesn'?t|isn'?t|won'?t|not) (work|support\w*|recogni\w+)|pressure (doesn'?t|isn'?t|not)|color picker (doesn'?t|isn'?t|won'?t)"), False)
F["COMMUNITY"] = (
    R(r"(love|great|amazing|nice|friendly|supportive|positive|wonderful|awesome|kind|welcoming|wholesome|cute) (the )?(communit\w+|people|friends?|followers|comments|artists)|communit(y|ies) (is|are) (so |very |really )?(great|amazing|nice|friendly|supportive|positive|wonderful|awesome|kind|welcoming|wholesome)|"
      r"(make|made|meet|met|found) (new )?friends?|(post|share|sharing|shared) (my |your |our )?(art|artwork|pictures|drawings|creations|pages)|no (fighting|trolls|bots|politics)"),
    R(r"\bbanned?\b|\bban\b|(toxic|rude|mean|hateful|bully\w*|bullies|creeps?|creepy|predators?|inappropriate|spam\w*|bots?|fake (accounts?|profiles?)|trolls?) (comments?|people|users|accounts?|messages?|dms?|chat|community)|(comments?|chat|dms?|messages?) (are |is )?(toxic|rude|mean|inappropriate|hateful|disgusting)|"
      r"strangers|no (moderation|moderators?)|unsafe|not (safe|kid friendly)|(can'?t|cannot|unable to) (comment|post|follow|username|log ?in)"), True)
F["KIDS"] = (
    R(r"(kids?|children|grandkids|daughter|son|toddler|grandchildren)\b.{0,40}(love|enjoy|play|spends?|likes?)|(love|enjoy|great|perfect|good) (for|with) (my )?(kids|children|grandkids)|family (friendly|fun)|for (kids|children) (and|&) adults|all ages"),
    R(r"not (for |suitable for |appropriate for |a )?(kid|kids|children)|(kid|child)[- ]?(unfriendly|inappropriate)|inappropriate (for|ads|content|comments|chat)|predator|strangers|(rated|age rating).{0,30}(inappropriate|ads|not)"), True)
F["STABILITY"] = (
    R(r"(smooth|stable|runs (well|smoothly)|no (bugs|glitches|crashes)|works (great|perfectly|well)|never (crashes|freezes)|no lag)"),
    R(r"crash\w*|freez\w*|\bfroze\b|glitch\w*|\bbugs?\b|\bbuggy\b|\blag(gy|s|ging)?\b|won'?t (open|load|save)|doesn'?t (open|load|save)|lost (my )?(progress|work|art)|kicks? me out|not (working|loading)"), True)
F["OFFLINE"] = (
    R(r"offline|no (wi-?fi|internet|data)|without (wi-?fi|internet|data)|airplane|on (a |the )?(plane|flight|road trip|car ride)"),
    R(r"(won'?t|doesn'?t|can'?t|not|isn'?t|doesnt|cant) (work|open|load|play|run)\b.{0,25}\b(offline|without (wi-?fi|internet|data)|no (wi-?fi|internet))|(need|needs|require|requires|requiring) (wi-?fi|internet|data|a connection)|only (works|work) (online|with (wi-?fi|internet))|offline (mode )?(doesn'?t|isn'?t|not)"), True)
F["SOUND"] = (
    R(r"(love|great|amazing|nice|soothing|relaxing|calming|satisfying|good|best) (the )?(asmr|sounds?|music|sound effects)|(asmr|sounds?|music|sound effects) (is|are) (so |really |very )?(great|amazing|nice|soothing|relaxing|calming|satisfying|good|perfect|awesome)|\basmr\b"),
    R(r"(sound|music|asmr|audio).{0,25}(annoying|loud|can'?t (turn|mute|stop)|no sound|doesn'?t work|won'?t (play|stop)|stops? (my|the) (music|audio|podcast|book)|pause\w* (my )?(music|audio|podcast|youtube)|turn\w* off (my )?(music|audio))|can'?t (listen|play) .{0,20}(music|podcast|audio|youtube|book)"), True)
NOADS_CLAIM_RX = R(r"(advertis\w+|says|said|claims?|promis\w+|supposed(ly)?|labell?ed|listed|marketed|stated|states)\b.{0,30}(no ads|ad[- ]?free|without ads|no adds|free of ads|no commercials)")
F["NOADS_CLAIM"] = (None, None, False)
F["PRICE"] = (None, None, True)      # special: value_worth_it (4-5, flag) vs value_not_worth flag
F["ADS_PAID"] = (None, None, True)       # special: subscriber says ads still shown (<=3 star) vs positive 'few/no ads' (4-5 star)
F["ADS_FREE_MODEL"] = (None, None, True) # special: ads complaint (<=3 star) vs positive 'few/no ads' (4-5 star)
F["WELLNESS"] = (
    R(r"(helps?|helped|helping) (me )?(to )?(sleep|relax|calm|cope|focus|manage|with (my )?(anxiety|depression|adhd|ptsd|sleep|insomnia|stress|panic))|(fall|fell|fallen|falling|get|got|getting) (to )?(asleep|sleep)\b|life[- ]?(changing|saver)|changed my life|"
      r"(reduce[sd]?|lower(ed)?|less) (my )?(anxiety|stress)|(anxiety|stress|panic) (is |has |have )?(reduced|lower|better|gone|down)|sleep (better|faster|through)|(love|great|best) (for )?(sleep|anxiety|stress|meditation|grounding)|grounding"),
    R(r"(doesn'?t|didn'?t|did not|does not|not|never|no) (help\w*|work\w*)\b.{0,25}\b(sleep|anxiety|stress|relax|calm)|(more|added) (stress|anxiety)|(made|makes|making) (me )?(more )?(anxious|stressed|angry|worse)|(raises?|raised) my (anxiety|blood pressure)|worse (anxiety|stress|sleep)|waste of (time|money)|triggering|triggers?"), True)
F["HABIT"] = (
    R(r"(helps?|helped|helping) me (stay|keep|build|form|create|maintain|remember|get|be)|(routine|habits?|goals?|consisten\w+|motivat\w+|productive|streak)\b.{0,40}\b(love|great|amazing|helped|helps|working|works|better)|(love|great|amazing) (for )?(routines?|habits?|goals?|motivation)"),
    R(r"(streak|habit|routine|goal|task|check[- ]?in)s?\b.{0,40}\b(broke|lost|reset|disappear\w*|deleted|glitch\w*|bug\w*|won'?t|can'?t|doesn'?t|not (working|saving|counting))|(lost|reset|broke|broken) (my )?(streak|progress|habits?|tasks?)"), True)

# ---- promise list (listing text read 2026-10-17 from apps.apple.com/us/app/id<ID>; quotes <=15 words) ----------------------------------------
P = []
def add(app, pid, fam, summary, field, quote, extra_conf=None, extra_ref=None, note=""):
    P.append(dict(app=app, pid=pid, fam=fam, summary=summary, field=field, quote=quote, extra_conf=extra_conf, extra_ref=extra_ref, note=note))

add("Lake", "FREE", "FREE_ACCESS", "Mở đầu bằng dùng thử miễn phí / tải miễn phí", "description", "Start your free trial today and make a difference by supporting artists")
add("Lake", "BILL", "BILLING", "Dùng thử trước khi trả phí (minh bạch tính phí)", "description + IAP list", "Start your free trial today")
add("Lake", "ARTISTS", "ARTISTS", "Tranh vẽ tay của hoạ sĩ độc lập (100+ hoạ sĩ, 1500+ tranh)", "description", "hand-drawn illustrations by independent artists")
add("Lake", "TOOLS", "TOOLS", "Bộ công cụ cọ, 700 sắc, color picker, bảng màu", "description", "Explore our Rainbow with over 700 color shades")
add("Lake", "RELAX", "RELAX", "Trị liệu bằng màu, ASMR êm dịu", "subtitle", "Color Therapy, Calming ASMR")
add("Lake", "SOUND", "SOUND", "ASMR tiếng cọ", "description", "Immerse yourself in the soothing sounds of brushes with our ASMR feature")
add("Lake", "FRESH", "FRESH", "Tranh mới ít nhất mỗi tháng", "description", "Celebrate new drawings landing in Lake at least once a month")
add("Pigment", "FREE", "FREE_ACCESS", "1 trang miễn phí mỗi ngày; 800+ trang cho người dùng free", "subtitle/description", "Free page daily & new books weekly")
add("Pigment", "FRESH", "FRESH", "Trang mới mỗi ngày, sách mới mỗi tuần; 10.000+ trang", "description", "New coloring pages added daily, and new books added every week!")
add("Pigment", "TOOLS", "TOOLS", "30+ loại bút/cọ mô phỏng thật", "description", "30+ different pencils, markers, and brushes")
add("Pigment", "ARTISTS", "ARTISTS", "Tranh vẽ tay từ hoạ sĩ độc lập", "description", "Gorgeous hand-drawn coloring pages from independent artists")
add("Pigment", "COMMUNITY", "COMMUNITY", "Cộng đồng hoạ sĩ tích cực", "description", "vibrant community of artists, you'll discover a wealth of positivity")
add("Pigment", "RELAX", "RELAX", "Thư giãn, giảm stress/lo âu ('10 phút tô = thiền')", "description", "Coloring is a great way to relax and reduce stress and anxiety")
add("Infinity", "FREE", "FREE_ACCESS", "Tải miễn phí (IAP 'Unlimited Infini' mở khoá); đánh giá nhắc 'quảng cáo ghi free'", "listing price=0 + IAP list", "Unlimited Infini $4.99 / $7.99 / $39.99 (IAP list)")
add("Infinity", "KIDS", "KIDS", "Dành cho trẻ, thiếu niên và người lớn", "description", "for kids, teens, and adults alike")
add("Infinity", "RELAX", "RELAX", "Giúp thư giãn, giảm stress, nhịp riêng", "description", "helps you unwind, reduce stress, and enjoy your own pace")
add("Infinity", "SOUND", "SOUND", "Âm thanh ASMR êm dịu", "description", "RELAXING ASMR SOUNDS")
add("Infinity", "TOOLS", "TOOLS", "Cọ, bút chì, fill, tẩy, hoàn tác", "description", "Brushes, pencils, fill, and eraser")
add("ColorPop", "AI", "AI_FEATURE", "Tạo tranh tô bằng AI từ ý tưởng/ảnh", "title + description", "Turn any idea or photo into a unique design with our AI art generator.")
add("ColorPop", "FRESH", "FRESH", "1 triệu+ thiết kế tuyển chọn", "description", "1M+ CURATED DESIGNS")
add("ColorPop", "COMMUNITY", "COMMUNITY", "Cộng đồng nghệ thuật: chia sẻ, bảng màu của người khác", "description", "Share your finished masterpieces, discover inspiring color palettes from others")
add("ColorPop", "RELAX", "RELAX", "Giảm stress, tìm sự bình yên", "description", "Your personal coloring app for endless creativity and stress relief.")
add("ColorPop", "PRICE", "PRICE", "Giá IAP: tuần $3.99-$7.99, năm $39.99-$49.99", "IAP list", "Weekly Premium Pass $7.99; Annual Premium Pass $39.99 (IAP list)")
add("Recolor", "FREE", "FREE_ACCESS", "3 trang mới miễn phí mỗi ngày", "description", "Enjoy 3 free new coloring pages every day.")
add("Recolor", "ADS", "ADS_PAID", "Gói trả phí = không quảng cáo trọn thời gian", "description", "a completely ad-free experience for the duration of the subscription")
add("Recolor", "FRESH", "FRESH", "5000+ trang do hoạ sĩ chuyên nghiệp", "description", "5000+ unique coloring pages designed by professional artists")
add("Recolor", "COMMUNITY", "COMMUNITY", "Cộng đồng tô màu 'hạnh phúc nhất hành tinh'", "description", "join the happiest coloring community on the planet")
add("Recolor", "RELAX", "RELAX", "Biến stress thành bình yên", "description", "Transform stress into calm")
add("Recolor", "PRICE", "PRICE", "Giá IAP $9.99 tới $119.99", "IAP list", "Recolor Premium Coloring Book $119.99 (IAP list)")
add("Colorfy", "COMMUNITY", "COMMUNITY", "Cộng đồng xem/chia sẻ tranh", "description", "Get inspired by the community - view and share drawings")
add("Colorfy", "OFFLINE", "OFFLINE", "Dùng offline, không cần wifi", "description", "Works offline! No wifi needed!")
add("Colorfy", "FRESH", "FRESH", "Gói Plus: hình mới mỗi tuần", "description", "subscribe for new weekly updates (every week, new images)")
add("Colorfy", "PRICE", "PRICE", "Giá IAP: tuần $7.99, nhiều mức $2.99-$19.99", "IAP list", "Colorfy Weekly Subscription $7.99 (IAP list)")
add("Colorfy", "RELAX", "RELAX", "Trải nghiệm tô màu thư giãn cho 25 triệu người dùng", "description", "Join over 25 million users in a relaxing experience.")
add("CozyHome", "NOAI", "ARTISTS", "Mọi tranh do hoạ sĩ chuyên nghiệp vẽ, không dùng AI", "description", "Every picture is created by professional artists, no AI used!")
add("CozyHome", "COMMUNITY", "COMMUNITY", "CozyHub: đăng tranh, nhận like", "description", "Share your artwork and get likes from other players.")
add("CozyHome", "RELAX", "RELAX", "Thư giãn, giảm stress", "description", "Relaxing and stress-relief experience")
add("CozyHome", "PRICE", "PRICE", "Giá IAP: tuần $3.99, tháng $5.99, năm $29.99", "IAP list", "Premium for a Year $29.99 (IAP list)")
add("CozyHome", "FRESH", "FRESH", "Vài chục trang theo phòng/quán cà phê", "description", "Inside, you'll find tens of beautiful coloring pages")
add("ColorGoods", "FRESH", "FRESH", "1.000+ trang thẩm mỹ nhiều bộ sưu tập", "description", "Discover 1,000+ aesthetic coloring pages")
add("ColorGoods", "COMMUNITY", "COMMUNITY", "Chia sẻ tranh, 1M+ người sáng tạo", "description", "share your art, and join 1M+ creators on ColorGoods")
add("ColorGoods", "RELAX", "RELAX", "Thế giới pastel cozy để thư giãn", "description", "Relax, color, and create in a cozy pastel world.")
add("ColorGoods", "PRICE", "PRICE", "Giá IAP: tuần $4.99, tháng $5.99, năm $49.99", "IAP list", "Yearly Plan $49.99 (IAP list)")
add("Colora", "TOOLS", "TOOLS", "Cảm giác bút marker cồn thật, Apple Pencil có cảm biến lực", "subtitle/description", "Realistic alcohol markers, a fresh page every day")
add("Colora", "FRESH", "FRESH", "Mỗi ngày một trang mới", "description", "A new page arrives every day")
add("Colora", "COMMUNITY", "COMMUNITY", "App xã hội cho người mê tô màu; thử thách hằng tháng", "description", "Colora is the social app for color lovers.")
add("Colora", "PRICE", "PRICE", "Premium tuần $4.99 / tháng $9.99 / năm $39.99; sách mua lẻ $5.99", "IAP list", "Premium Annual $39.99; Premium Weekly $4.99 (IAP list)")
add("Colora", "AD_BLEND", "TOOLS", "Màu 'chồng lớp và hoà như bút marker cồn' (quảng cáo Meta 21/09/2026)", "Meta Ad Library via manifest.csv", "colors that layer and blend like alcohol markers")
add("HappyColor", "FREE", "FREE_ACCESS", "Toàn bộ 40.000+ tranh miễn phí", "description", "All 40,000+ pictures are absolutely FREE.")
add("HappyColor", "NOAI", "ARTISTS", "Tranh do người thật / hoạ sĩ chuyên nghiệp vẽ", "description", "ART MADE BY REAL PEOPLE AND PROFESSIONAL ARTISTS")
add("HappyColor", "RELAX", "RELAX", "Tô theo số thư giãn, giảm stress", "description", "Color by numbers can reduce stress and help you to unwind.")
add("HappyColor", "OFFLINE", "OFFLINE", "Không cần Wi-Fi", "description", "No Wi-Fi needed.")
add("HappyColor", "ADS", "ADS_FREE_MODEL", "Miễn phí nhờ quảng cáo; gỡ quảng cáo $7.99 (hint ads vẫn còn)", "IAP list", "Remove ads (hint ads stay) $7.99 (IAP list)")
add("ZenColor", "RELAX", "RELAX", "Bình yên thật sự, 60bpm, xoa dịu lo âu", "description", "Experience real tranquility with Zen Color")
add("ZenColor", "STABILITY", "STABILITY", "Ổn định vượt trội, bảo mật dữ liệu tốt", "description", "Outstanding app stability, excellent data security")
add("ZenColor", "ADS", "ADS_FREE_MODEL", "Gỡ quảng cáo xen kẽ/banner $9.99 (ngầm: có quảng cáo)", "IAP list", "Remove Inter & Banner Ads $9.99 (IAP list)")
add("ZenColor", "FRESH", "FRESH", "Kho tranh lớn, hoạ sĩ khắp thế giới", "description", "Choose from a vast selection of pictures")
add("PixelArt", "FRESH", "FRESH", "Bộ sưu tập cập nhật hằng ngày; 40.000+ tranh", "description", "Explore daily updated collection of new images for you to color")
add("PixelArt", "ADS", "ADS_PAID", "Premium mở khoá tất cả, cập nhật hằng ngày và bỏ quảng cáo", "description", "Pixel Art Premium Subscription allows you to unlock everything")
add("PixelArt", "RELAX", "RELAX", "Hàng giờ thư giãn, không áp lực chọn màu", "description", "Get hours of relaxation and fun!")
add("PixelArt", "PRICE", "PRICE", "Giá IAP: tuần $7.99, tháng $14.99, năm $46.99", "IAP list", "Monthly Premium $14.99; Weekly Premium $7.99 (IAP list)")
add("PaintByNumber", "ARTISTS", "ARTISTS", "Tranh từ hoạ sĩ hàng đầu thế giới", "description", "Each painting in PBN comes from top artists worldwide")
add("PaintByNumber", "RELAX", "RELAX", "Thư giãn, tìm bình yên nội tâm", "description", "Looking to relax by coloring and unleashing your creativity?")
add("PaintByNumber", "FRESH", "FRESH", "30.000+ tác phẩm nhiều chủ đề", "description", "PBN boasts over 30,000 artworks spanning various categories")
add("PaintByNumber", "ADS", "ADS_FREE_MODEL", "Miễn phí nhờ quảng cáo; xoá watermark bằng xem video", "IAP list + reviews", "Paint By Number Coloring Book $4.99; PBN Plus Weekly $1.99 (IAP list)")
add("Finch", "WELLNESS", "WELLNESS", "Chăm sóc bản thân 'thưởng' bằng thú cưng ảo, cải thiện sức khoẻ tinh thần", "description", "Finch makes self-care finally feel rewarding, lightweight, and fun.")
add("Finch", "HABIT", "HABIT", "Hoàn thành bài tập nhỏ mỗi ngày để nuôi thú cưng", "description", "Complete quick self-care exercises to grow your pet, earn rewards")
add("Finch", "BILL", "BILLING", "Gói Finch Plus tuỳ chọn (IAP $5.99-$69.99)", "IAP list", "Finch Plus $39.99; $9.99; $69.99 (IAP list)")
add("Finch", "COMMUNITY", "COMMUNITY", "Bạn bè / cộng đồng trong app (gửi quà, thông điệp)", "reviews + description", "Meet your new self-care best friend!")
add("Calm", "WELLNESS", "WELLNESS", "App số 1 cho giấc ngủ, thiền, thư giãn", "description", "Calm is the #1 app for sleep, meditation, and relaxation.")
add("Calm", "BILL", "BILLING", "Calm Premium $14.99-$79.99 (IAP)", "IAP list", "Calm Premium $69.99 / $79.99 (IAP list)")
add("Calm", "FRESH", "FRESH", "100+ Sleep Stories, nội dung mới mỗi tháng", "description", "100+ exclusive Sleep Stories, new content added every month")
add("Headspace", "WELLNESS", "WELLNESS", "Tăng hạnh phúc, giảm stress trong 10 ngày", "description", "Headspace is proven to increase happiness and reduce stress in just 10 days.")
add("Headspace", "AI", "AI_FEATURE", "Ebb: bạn đồng hành AI đồng cảm", "description", "Ebb, your empathetic AI companion")
add("Headspace", "BILL", "BILLING", "Gói tháng $12.99, năm $69.99 (IAP)", "IAP list", "Annual Subscription $69.99 (IAP list)")


for _a in ("HappyColor", "ZenColor", "PaintByNumber", "ColorPop", "Colorfy"):
    add(_a, "ADCLAIM", "NOADS_CLAIM", "Người dùng kể quảng cáo/trang app hứa 'không có ads' rồi vẫn thấy ads (lời kể T3, chưa kiểm ở nguồn quảng cáo)", "reviews (user-reported claim)", "(không có trích nguồn trực tiếp; xem Ad Library)")

# ---- load reviews + coded flags ---------------------------------------------------------------------------------------------------------------------------
raw = {}
for f in sorted((RAW / "rss_reviews_us_dated").glob("rss_dated_*_us.csv")):
    with f.open(encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            raw[r["review_id"]] = r
coded = {}
with (RAW / "reviews_coded_detail.csv").open(encoding="utf-8-sig", newline="") as fh:
    for r in csv.DictReader(fh):
        coded[r["review_id"]] = r


NEG_PRE = re.compile(r"(\bno|\bnot|without|zero|anti|against|never|n't use|don't use|doesn't use|does not use|avoid\w*|free of|non)[ -]*(real |any |the |more |much |generated |generative )?$", re.I)
AI_RX = re.compile(r"\bai\b|\ba\.i\.|artificial intelligence|\bai[- ]generated", re.I)
AI_NEGWORDS = re.compile(r"slop|trash|suck|stupid|hate|disgust|cringe|garbage|destroy|dying|not art|ruin|steal|stolen|wish you didn'?t|stop|don'?t like|dislike|awful|terrible|ridiculous|lazy|fake|fooled|bs\b|why (does|is|did)|disappoint\w*|ugh|annoying|environment|polar bear|gross|creepy|soulless|cheap|worse|uninstall\w*|delete\w*", re.I)
AI_POSWORDS = re.compile(r"love|like|enjoy|amazing|awesome|cool|fun|great|best|neat|impressed|helpful|useful|perfect|creative", re.I)
HUMAN_POS = re.compile(r"(real|human|actual) (artists?|people|illustrators?)|hand[- ]?drawn|made by (real )?(artists|humans|people)|\bno ai\b|ai[- ]free|not ai", re.I)

def ai_polarity(t, s):
    """returns (neg, pos) booleans about AI-generated art / AI feature in one review"""
    neg = pos = False
    for m in AI_RX.finditer(t):
        pre = t[max(0, m.start() - 22):m.start()]
        if NEG_PRE.search(pre):
            pos = True
        else:
            if s <= 2 or AI_NEGWORDS.search(t):
                neg = True
            elif s >= 4 and AI_POSWORDS.search(t[max(0, m.start() - 40): m.end() + 60]):
                pos = True
    if re.search(r"\bslop\b|stolen art|steal(s|ing)? (art|from artists)", t, re.I): neg = True
    if HUMAN_POS.search(t): pos = True
    return neg, pos

def text_of(r): return L.norm(r["title"] + " . " + r["content"])
def window15(t, m):
    toks = t.split()
    n_pre = len(t[:m.start()].split())
    mw = max(1, len(t[m.start():m.end()].split()))
    start = max(0, n_pre - 4)
    if start + 15 < n_pre + mw:
        start = max(0, n_pre + mw - 15)
    return " ".join(toks[start:start + 15])

def evaluate(app, fam, window, extra_conf=None, extra_ref=None):
    ids = [rid for rid, r in raw.items() if r["app"] == app and (window == "full" or W0 <= dt.date.fromisoformat(r["updated"][:10]) <= W1)]
    conf, ref = [], []
    cre, rre, need_pos = F[fam]
    for rid in ids:
        r = raw[rid]; t = text_of(r); s = int(r["rating"]); c = coded[rid]
        if fam == "RELAX":
            is_conf = bool(int(c["relax_calm_sleep_stress"] or 0)) and s >= 4
            is_ref = bool(int(c["not_relaxing_complaint"])) or (bool(int(c["ads_complaint"])) and bool(int(c["relax_calm_sleep_stress"] or 0)) and s <= 3)
            m_c = L.THEMES["relax_calm_sleep_stress"].search(t) if is_conf else None
            m_r = (re.search(r"relax\w*|calm\w*|peace\w*|zen|cozy|stress\w*", t, re.I) if is_ref else None)
        elif fam in ("ARTISTS", "AI_FEATURE"):
            neg, pos = ai_polarity(t, s)
            art_pos = F["ARTISTS"][0].search(t) if fam == "ARTISTS" else None
            is_ref = neg
            is_conf = ((pos and not neg) or (bool(art_pos) and s >= 4 and not neg)) if fam == "ARTISTS" else (pos and not neg and s >= 3)
            m_r = (AI_RX.search(t) or re.search(r"slop|stolen art", t, re.I)) if is_ref else None
            m_c = (HUMAN_POS.search(t) or art_pos or AI_RX.search(t)) if is_conf else None
        elif fam == "NOADS_CLAIM":
            m_r = NOADS_CLAIM_RX.search(t); m_c = None
            is_ref, is_conf = bool(m_r), False
        elif fam == "PRICE":
            is_conf = bool(int(c["value_worth_it"])) and s >= 4
            is_ref = bool(int(c["value_not_worth"]))
            m_c = L.THEMES["value_worth_it"].search(t) if is_conf else None
            m_r = L.THEMES["value_not_worth"].search(t) if is_ref else None
        elif fam in ("ADS_PAID", "ADS_FREE_MODEL"):
            ads = bool(int(c["ads_complaint"]))
            paid_ctx = re.search(r"\b(paying|paid|subscribed|subscriber|premium|subscription|membership|bought)\b", t, re.I)
            if fam == "ADS_PAID":
                is_ref = ads and bool(paid_ctx) and s <= 3
                is_conf = bool(int(c["ads_positive_few_or_none"])) and s >= 4
            else:
                is_ref = ads and s <= 3
                is_conf = bool(int(c["ads_positive_few_or_none"])) and s >= 4
            m_c = L.THEMES["ads_positive_few_or_none"].search(t) if is_conf else None
            m_r = L.THEMES["ads"].search(t) if is_ref else None
        else:
            m_r = rre.search(t) if rre else None
            m_c = cre.search(t) if cre else None
            if extra_conf is not None: m_c = m_c or extra_conf.search(t)
            if extra_ref is not None: m_r = m_r or extra_ref.search(t)
            if need_pos and m_c and s < 4: m_c = None
            if m_c and m_r and fam in ("FREE_ACCESS", "ARTISTS", "AI_FEATURE"): m_c = None   # mixed -> count only as refute
            is_conf, is_ref = bool(m_c), bool(m_r)
        if is_conf: conf.append((rid, t, m_c, r))
        if is_ref: ref.append((rid, t, m_r, r))
    return len(ids), conf, ref

def pick(lst):
    # prefer a mid-length review (12-60 words), most recent
    best = None
    for rid, t, m, r in sorted(lst, key=lambda x: x[3]["updated"], reverse=True):
        nw = len(t.split())
        if 10 <= nw <= 70 and m is not None:
            return rid, window15(t, m), r
    if lst:
        rid, t, m, r = lst[0]
        return rid, (window15(t, m) if m is not None else " ".join(t.split()[:15])), r
    return "", "", None

def pct(k, n): return "" if n < 30 else round(100 * k / n, 1)

SOURCE_PROMISE = "Trang App Store US công khai apps.apple.com/us/app/id{ID} (đọc 17/10/2026)"
rows = []
for p in P:
    app = p["app"]; fam = p["fam"]
    ec = R(p["extra_conf"]) if p["extra_conf"] else None; er = R(p["extra_ref"]) if p["extra_ref"] else None
    n_f, cf, rf = evaluate(app, fam, "full", ec, er)
    n_9, c9, r9 = evaluate(app, fam, "90d", ec, er)
    qc_id, qc, qc_r = pick(cf); qr_id, qr, qr_r = pick(rf)
    nC, nR = len(cf), len(rf)
    # conclusion (auto, rule-based; analyst notes appended in separate column)
    if n_f < 30:
        concl = "Chưa đủ bằng chứng (n<30)"
    else:
        sc, sr = nC / n_f, nR / n_f
        if sr >= 0.10 and nR >= 2 * max(nC, 1): concl = "Bị bác nhiều (bằng chứng chống áp đảo)"
        elif sr >= 0.05 and nC > 0 and nR >= 0.5 * nC and nR < 2 * nC: concl = "Xác nhận một phần / bị bác một phần"
        elif sc >= 0.05 and nC >= 2 * max(nR, 1): concl = "Được xác nhận"
        elif sr >= 0.05 and nC == 0: concl = "Bị bác"
        elif nC + nR < 0.03 * n_f: concl = "Ít được nhắc tới trong đánh giá (không kết luận)"
        else: concl = "Lẫn lộn / chưa rõ"
    rows.append({
        "app": app, "app_id": IDS[app], "group": GROUP[app], "promise_id": f"{app}_{p['pid']}", "evidence_family": fam,
        "promise_summary_vi": p["summary"], "promise_source_field": p["field"], "promise_quote_en": p["quote"],
        "promise_source_url": ("https://apps.apple.com/us/app/id" + IDS[app]) if "Meta" not in p["field"] else "products/AA/Raw Data/UA/Competitor Ads/colora-20261007/manifest.csv (Meta Ad Library ad_id 970171499463005)",
        "promise_read_date": "2026-10-17", "promise_tier": ("T3" if fam == "NOADS_CLAIM" else "T1"),
        "n_text_reviews_full": n_f, "n_confirm_full": nC, "n_refute_full": nR,
        "share_confirm_pct_full": pct(nC, n_f), "share_refute_pct_full": pct(nR, n_f),
        "n_text_reviews_90d": n_9, "n_confirm_90d": len(c9), "n_refute_90d": len(r9),
        "share_confirm_pct_90d": pct(len(c9), n_9), "share_refute_pct_90d": pct(len(r9), n_9),
        "evidence_quote_confirm_le15w": qc, "evidence_quote_refute_le15w": qr,
        "evidence_review_ids": "|".join(x for x in (qc_id, qr_id) if x),
        "conclusion_auto": concl, "analyst_note": "",
        "source": "Apple RSS customerreviews US (public), mẫu <=500 bản gần nhất/app; luật khớp chữ theo họ bằng chứng (_scripts/build_promise_table.py)",
        "tier": "T2", "confidence": "Thấp" if n_f < 30 else ("Trung bình" if (nC + nR) >= 15 else "Thấp"),
        "caveat": "Đếm đánh giá có chữ khớp luật; 'xác nhận' chỉ tính từ 4-5 sao ở họ có cờ pos; 1 đánh giá có thể vừa xác nhận vừa bác; mẫu tự chọn, không phải xác suất",
    })
cols = list(rows[0].keys())
with (VOICE / "promise_vs_review.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
print("wrote", len(rows), "promise rows")
print(f"{'promise_id':22} {'n':>4} {'conf':>5} {'ref':>5} {'n90':>4} {'c90':>4} {'r90':>4}  conclusion_auto")
for r in rows:
    print(f"{r['promise_id']:22} {r['n_text_reviews_full']:4} {r['n_confirm_full']:5} {r['n_refute_full']:5} {r['n_text_reviews_90d']:4} {r['n_confirm_90d']:4} {r['n_refute_90d']:4}  {r['conclusion_auto']}")
