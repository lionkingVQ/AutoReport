"""Theme lexicon v2 for coding App Store US text reviews. Rule-based, multi-label, transparent.
Each theme = one compiled regex applied to  title + " . " + content  (curly quotes normalised).
v2 = tightened after reading random hits (see audit in notes.md): removed generic tokens that fired on non-theme use
(money, upgrade, a-week, add, pretty, satisf, bait, parent, grade, minor, ...).
"""
import re

def rx(p, flags=re.I):
    return re.compile(p, flags)

THEMES = {
    # --- money ------------------------------------------------------------------------------------------
    "paywall_price": rx(
        r"pay[- ]?wall|\blocked\b|\block(s|ing)? (out|behind|most|everything|all|content|colou?rs?|pictures|pages|tools|features|so much|it|them|things)|"
        r"premium|\bvip\b|go pro\b|pro version|(finch|colorfy|calm|headspace|recolor|lake|pigment) (plus|premium|pro)\b|subscri\w+|"
        r"\bpay(ing|s)?\b(?! (attention|respects?|homage|tribute))|\bpaid\b|expensive|pricey|overpriced|\bprices?\b|\bpriced\b|pricing|"
        r"\bcosts?\b|costly|\$ ?\d|\d+ ?(dollars|bucks)|per (week|month|year)|"
        r"(weekly|monthly|yearly|annual) (subscription|plan|fee|price|cost|charge|payment|premium|membership|pass|option|rate|billing)|(subscription|plan|price|cost|fee|charge) (is |of )?(weekly|monthly|yearly|annual)|"
        r"\$ ?[\d.]+ ?(a|per|/|each|every)? ?(week|month|year|wk|yr)|"
        r"(spend|spent|spending|waste|wasted|wasting|take|takes|took|taking|steal|steals|stole|want|wants|wanted|demand\w*|charge|charges|charged|save|lose|lost|pay|paid|paying|cost|costs|worth)\b.{0,12}\bmoney|"
        r"money[- ]?(grab\w*|hungry|making|maker|pit)|(their|your|my) money|"
        r"greed\w*|rip[- ]?off|cash[- ]?grab|not free|nothing('?s| is)? free|no free|isn'?t free|only (a )?(few|handful|couple) (free|of)|limited free|free version|in[- ]?app purchase|"
        r"\bpurchas\w+|upgrade (to|now|for|prompt|screen|offer)|\bdonat|pay ?to ?(play|win|use)"
    ),
    "trial_billing_cancel": rx(
        r"free[- ]?trial|\btrial\b|\b(3|7|14|30)[- ]?day (free )?(trial|period)|charg(e|ed|es|ing)\b|\bbill(ed|ing)\b|auto[- ]?renew|\brenew(ed|al|s|ing)?\b|"
        r"cancel(l?ed|l?ing|lation|s)?\b|refund(ed|s|ing)?\b|unsubscri\w+|dispute|unauthori[sz]ed|(without|w/o) (my )?(consent|permission|knowing|telling)|"
        r"(took|taking|stole|stealing|taken|steal)\b.{0,20}\bmoney|hidden (fee|charge|cost)|double[- ]?charged|apple (charged|billed)|credit card|debit card|bank (account|card)"
    ),
    "deception_scam_claims": rx(
        r"\bscam\w*|deceptive|deceiv\w+|misleading|mislead\w*|false advertis\w+|bait[- ]and[- ]switch|click ?bait|dark pattern\w*|fraud\w*|"
        r"(says|said|claims?|advertis\w+|labell?ed|listed|marketed|promis\w+|supposed(ly)?) (as |to be |that it'?s |it'?s |it is )?(a )?(\"|')?free\b|(not|isn'?t|isnt|aren'?t) (really|actually|truly|even) free|"
        r"free (app|download).{0,50}(but|yet|except|however|until|then)|(fake|false) (free|trial|promise)|\blie[sd]?\b|\bliars?\b|\blying\b"
    ),
    "value_worth_it": rx(
        r"worth (it|the|every|paying|a |my |buying|subscribing|every penny)|great value|good value|reasonable (price|cost|priced)|affordable|fair (price|deal)|"
        r"bargain|(happy|glad|gladly|willing) (to )?pay|totally worth|definitely worth|well worth|paid (for )?(it )?(and|&) (love|enjoy|am)|"
        r"(subscription|premium|membership) (is|was|has been) (worth|great|good|fine|reasonable)|worth the (subscription|price|money|cost)|(i|we) (happily|gladly) (pay|paid|subscribe\w*)|"
        r"(bought|purchased|got|have) (the )?(premium|subscription|lifetime|year\w*)\b.{0,40}\b(love|worth|great|happy|enjoy)"
    ),
    "value_not_worth": rx(
        r"not worth|isn'?t worth|isnt worth|wasn'?t worth|aren'?t worth|never worth|waste of (my |your )?money|waste of (my |your )?time (and|&) money|wasted (my )?money|ripoff|rip[- ]off|"
        r"(don'?t|do not|dont) (waste|spend) (your |ur )?(money|\$|time and money)|save your money|(too|way too|so|very|insanely|ridiculously|outrageously|really|extremely|super) (expensive|pricey|costly)|"
        r"too much (money|for|per|a (week|month|year)|to pay)|overpriced|(insane|outrageous|ridiculous|absurd|crazy|steep|high|exorbitant) (price|pricing|cost|subscription|fee)|costs? (too|so) much"
    ),
    # polarity-sensitive: compute only inside 4-5 star band
    "free_generous_praise": rx(
        r"(completely|totally|100%|entirely|absolutely|truly|so|really|very) free\b|love(s|d)? (that|how|the fact( that)?) (it'?s|it is|its) (free|no cost)|"
        r"(best|great|good|nice) (thing|part) (is|about)\b.{0,25}\bfree|no (in[- ]?app purchases?|paywalls?|subscriptions?|purchases? (necessary|required)|hidden)|"
        r"(don'?t|do not|doesn'?t|never|didn'?t|won'?t) (even )?(have|need|had|needed) to (pay|buy|subscribe|spend)|without (paying|a subscription|subscribing|spending)|"
        r"free (and|&) (fun|great|good|amazing|awesome|relaxing)|(great|good|awesome|best) (free|for free)|nothing (is |to )?(locked|behind a paywall)|almost no in[- ]?app|"
        r"(love|like|appreciate|glad|thankful|grateful) (that )?(it'?s|it is)? ?free\b"
    ),
    # --- product ---------------------------------------------------------------------------------------
    "library_quality": rx(
        r"\b(beautiful|gorgeous|stunning|pretty|cute|adorable|lovely|detailed|intricate|amazing|great|nice|awesome|fabulous|wonderful|fantastic|high[- ]quality|realistic|unique|creative|artistic|hand[- ]?drawn|"
        r"ugly|low[- ]quality|poor[- ]quality|blurry|sloppy|boring|bland|cheap|repetitive|lazy) (and \w+ )?(pictures?|pages?|images?|designs?|drawings?|illustrations?|artwork|art|paintings?|scenes?|"
        r"coloring (pages|pictures|designs|books)|patterns?|themes?|animals?|landscapes?|flowers?|selection|quality)|"
        r"\b(pictures?|pages?|images?|designs?|drawings?|illustrations?|artwork|art|paintings?|scenes?|patterns?) (are|is|look|looks|were|was|seem|seems|have been) (\w+ )?(beautiful|gorgeous|stunning|pretty|cute|adorable|lovely|detailed|intricate|amazing|great|nice|awesome|fabulous|wonderful|fantastic|ugly|low[- ]quality|blurry|sloppy|boring|bland|cheap|repetitive|same|good|bad)|"
        r"\bartists?\b|hand[- ]?drawn|artwork|ai[- ]generated|off(-| )perspective|quality of (the )?(art|pictures|pages|designs|images)|love (the|these|all the|so many) (pictures|pages|images|drawings|designs|illustrations|art|coloring pages)"
    ),
    "library_freshness_variety": rx(
        r"new (pages|pictures|images|designs|content|books|art|ones|releases|drawings|coloring|categories|levels)|"
        r"more (pages|pictures|pics|images|designs|content|variety|choices|categories|books|art|drawings|coloring pages|levels|free (pages|pictures|pics|images|drawings))|"
        r"(not|don'?t|doesn'?t|isn'?t|aren'?t|no) (enough|many|much|new) (pages|pictures|pics|images|designs|content|variety|options|choices|updates)|\bvariety\b|\bselection\b|"
        r"(same|repeat\w*|repetitive|reused|recycled) (pictures|pages|images|designs|content|art|ones|pics)|run out|ran out|running out|finished (all|every)|colored (all|every)|"
        r"(updat\w+|added|releas\w+) (daily|weekly|every|often|regular\w*|frequent\w*|monthly)|(daily|weekly|monthly) (new|updates?|pictures|pages|releases|challenge)|"
        r"keeps? (adding|updating)|\bfresh\b|please add|add more|every day (a )?new|new (every|each) (day|week)"
    ),
    "tools_brush_blend_layers": rx(
        r"\bbrush(es)?\b|\bpencils?\b|marker|\bblend\w*|\bshad(e|es|ing|ed)\b|gradient|\blayers?\b|eraser|\bundo\b|\bzoom\w*|bucket|fill tool|color ?pick\w*|eyedropper|"
        r"\bpalettes?\b|textures?|pressure|\bstylus|\bpens?\b|opacity|watercolou?r|stay(s|ing)? (in|inside) the lines|(inside|outside) the lines|"
        r"(color|colour) (wheel|slider|mixing|mix)|custom colou?rs?|import (my|a|your)? ?(own )?(picture|photo|drawing|image)|draw (my|your|a) own|freehand|\bcanvas\b|\bhex\b"
    ),
    "apple_pencil_ipad": rx(r"apple ?pencil|\bpencil support|\bipad\b|\bipads\b|ipad ?pro|\bstylus\b"),
    "ads": rx(
        r"\bads?\b|\badds\b|\badverts?\b|advertis\w+|commercials?|pop[- ]?ups?|video ads?|watch(ing)? (a |an |the )?(video|ad)s?|interstitial|banner|ad[- ]?break|unskippable|"
        r"remove (the )?ads|ad[- ]?free|no[- ]?ads|without ads"
    ),
    "ads_positive_few_or_none": rx(
        r"\bno ads\b|\bno adds\b|ad[- ]?free|without (any )?ads|(doesn'?t|does not|don'?t|do not|didn'?t) (have|show|get|see|use) (any |many |too many |a lot of |lots of )?ads|"
        r"(barely|hardly|almost no|very few|few|not many|not too many|not a lot of|not that many|minimal|rarely)\b.{0,12}\b(ads?|adds)\b|ads? (are|is) (minimal|rare|not (bad|intrusive|annoying|too bad)|fine|ok|okay|optional)|"
        r"optional ads|watch(ing)? (a )?(few )?ads? (is|are|was) (fine|ok|okay|worth)|worth watching"
    ),
    "bugs_crash_sync": rx(
        r"crash\w*|freez\w*|\bfroze\b|glitch\w*|\bbugs?\b|\bbuggy\b|\blag(gy|s|ging|ged)?\b|\bslow\b|won'?t (open|load|save|launch|start|sync|connect|download)|"
        r"doesn'?t (open|load|save|start|launch|sync|work)|(not|isn'?t|stopped|stops|stop) (working|loading|opening|saving|responding)|\bstuck\b|(black|white|blank|dark blue) screen|"
        r"lost (my )?(progress|work|art|artwork|drawing|drawings|pictures?|everything|palettes?)|(deleted|erased|wiped|disappeared|gone|vanish\w*) (my )?(work|progress|drawing|drawings|artwork|pictures?|everything)|"
        r"(not|didn'?t|doesn'?t|won'?t|can'?t|couldn'?t) sav\w+|\bsync\w*|icloud|back ?up|\berror\b|keeps? (closing|crashing|kicking|restarting|glitching|freezing|logging)|"
        r"kick(s|ed)? me out|can'?t (open|log ?in|sign ?in|load|get (on|in)|launch|start)|(log ?in|login|sign ?in) (issue|problem|error|fail\w*)|won'?t let me (log|sign)|"
        r"(update|version) (broke|ruined|messed|screwed|killed)|unresponsive|laggy|not responding|(wrong|random) (color|colour)|overheat\w*|drain\w* (my )?battery"
    ),
    "customer_support_issue": rx(
        r"customer (service|support|care)|\bsupport (team|chat|staff|agent|ticket)|(no|never|didn'?t|did not|haven'?t|have not|still no|zero) (response|reply|answer|help|respon\w+)|"
        r"\bcontact(ed|ing)? (them|you|support|the (dev|developer))|\bticket\b|help ?desk|(rude|unhelpful|useless|terrible|awful|horrible|lousy|poor) (service|support|staff|team)|"
        r"\b(developers?|devs?) (don'?t|doesn'?t|never|didn'?t|ignore\w*|won'?t)|ignor(e|ed|ing) (me|us|my|our)|emailed|(no|zero) (human|person)"
    ),
    "moderation_ban": rx(r"\bbann?ed\b|\bban\b|\bbanning\b|suspended|blocked my account|false report|reported me|got reported|unban\w*"),
    "ai_content": rx(
        r"\bai\b|\ba\.i\.|artificial intelligence|\bai[- ]generated|generated (by )?ai|\bslop\b|chat ?gpt|midjourney|stable diffusion|(real|human|actual|hand) (artists?|drawn|illustrators?)|"
        r"stolen art|steal(s|ing)? (art|from artists)|machine[- ]generated"
    ),
    "sound_asmr_music": rx(r"\basmr\b|\bsounds?\b|\bmusic\b|\baudio\b|\bsfx\b|soundtrack|haptic\w*|vibrat\w+|brush sounds?|\bnoise\b"),
    "community_sharing_social": rx(
        r"communit(y|ies)|\bfollow(ers?|ing)\b|\bfollowed (people|artists|someone|users|accounts)|\bshar(e|ed|es|ing) (my|your|it|them|pictures|artwork|art|with|to)|"
        r"post(ed|ing|s)? (my|your|it|them|pictures|artwork|art)|\bfriends?\b|\bchallenges?\b|\bcontests?\b|\bleaderboard|\bcomments?\b|\bsocial (media|feed|aspect|app|network|features?)\b|\bbuddy\b|\bbuddies\b|\bgallery\b|\bevents?\b"
    ),
    # --- emotion / use ----------------------------------------------------------------------------------
    "relax_calm_sleep_stress": rx(
        r"relax\w*|\bcalm\w*|sooth\w*|peace\w*|\bstress\w*|de-?stress|anxi\w+|depress\w*|\bsleep\w*|insomnia|\btherap\w+|meditat\w+|mindful\w*|unwind|wind(ing)? down|"
        r"\bptsd\b|\badhd\b|autis\w+|panic|\bcop(e|ing)\b|mental health|self[- ]care|decompress|\bchill\w*|tranquil|serene|helps? me (relax|sleep|calm|focus|cope|feel)|"
        r"down ?time|\bgrounding|\bnervous"
    ),
    "cozy_vibe": rx(r"\bcozy\b|\bcosy\b|\bcomfy\b|\bhygge\b|\bcottage\w*|\bwholesome\b|\bsnug\w*"),
    "usage_bedtime_night": rx(r"before bed|bed ?time|at night|every night|nightly|night routine|\bto sleep\b|fall(ing)? asleep|in bed|lying (in bed|down)|nighttime|night time"),
    "habit_streak_routine": rx(r"\bstreaks?\b|\bdaily\b|every ?day|\broutine\b|\bhabits?\b|consisten\w+|reminders?\b|\bgoals?\b|check[- ]?in"),
    "kids_children": rx(
        r"\bkids?\b|\bchild(ren)?\b|toddlers?|grand ?(kids?|children|son|daughter)|my (son|daughter|nephew|niece|kids|children|grandkids|grandchildren|little (sister|brother|one|ones))|"
        r"little (girl|boy)|pre-?school\w*|kindergarten|elementary|for (my )?(kids|children|daughter|son|grandkids|grandchildren|toddlers)|(kid|child)[- ]friendly|age[- ]appropriate|"
        r"not (for|suitable for|appropriate for) (kids|children)|\bteens?\b|\bteenagers?\b|(rated|says|age rating|age) (4|9|12|17)\+"
    ),
    "gifts": rx(
        r"\bgift(s|ed|ing)?\b|\bbirthday\b|\bchristmas\b|stocking|mother'?s day|(bought|got|downloaded|installed) (it )?for (my )?(mom|mother|wife|grandma|sister|friend|daughter|son|husband|grandmother|aunt|niece|nephew)"
    ),
    # generic 'other apps' comparison (phrase level); named competitors handled in code
    "comparison_other_app_phrase": rx(
        r"(better|worse|more fun|more relaxing|nicer|prettier|cheaper|less expensive|smoother|easier) than (the )?(other|any|most|all|every|many)|"
        r"compared to|\bunlike (other|most|many|the)\b|(reminds?|remind) me of (the )?(other|older|a)|\bswitch(ed|ing)? (from|to|over)|moved (from|to|over to)|"
        r"\b(other|another|different|similar|competing|every other|any other|all (the )?other|most other|many other|older) (coloring |color |colouring |paint\w* |drawing |meditation |sleep |habit |wellness |self[- ]?care |journal\w* )?(apps?|games?)\b|"
        r"\balternatives?\b|\bcompetitors?\b|(best|better|good|favorite|favourite) (coloring )?(app|game) (out there|i'?ve (ever )?(used|tried|played|found|seen))|"
        r"(tried|have|downloaded) (many|several|a lot of|lots of|so many|dozens of|multiple|a bunch of|countless) (other |different )?(coloring |color |meditation |habit |self[- ]?care )?(apps|games)"
    ),
    "search_intent_for_app": rx(
        r"(looking|searching|hunting|been looking|was looking|looked|search(ed)?)\b.{0,12}\bfor\b.{0,25}\b(coloring|colouring|color|colour|paint\w*|drawing|meditation|habit|self[- ]?care|sleep|app|game)"
    ),
    "seasonal_holiday_content": rx(r"\bchristmas\b|\bhalloween\b|\bvalentine\w*|\beaster\b|thanksgiving|\bholidays?\b|\bseasonal\b|\bspooky\b|\bautumn\b|\bwinter\b|\bsummer\b|\bspring\b|new year|\bxmas\b|mother'?s day|father'?s day|\bpumpkin|\bfall (pages|pictures|theme|collection|designs)"),
    "recommends_to_others": rx(r"(highly |totally |strongly |definitely |absolutely |would |i |we |can )(recommend|recommended)\b|\brecommend(ed)? (it|this|to|for)\b|\bmust[- ](have|get|download|try)\b|(everyone|anyone|you) (should|needs? to|must) (get|download|try|use)|(get|download) (it|this)( now| today)?!|i tell (everyone|all my friends)|told (all )?my friends"),
    "star_inflation_note": rx(r"\b(only|just) (put|gave|leave|left|giving|chose|picked|selected|rated)\b.{0,30}\b(5|five|1|one)\b|so (people|others|everyone|they|it) (can |will |could )?(see|read|notice) (this|my|it)|(five|5) stars? (so|because|bc|to) (people|others|this|it|you)|(gave|giving|put|leaving) (it )?(a )?(5|five)[- ]?stars? (to|so|because|bc|just)"),
    "discovery_tiktok": rx(r"tik ?tok"),
    "discovery_other_social": rx(
        r"(saw|seen|found|discovered|heard|came across|learned (about|of)|follow(ed)?|got (it|this) (from|through|off)|downloaded (it )?(after|because|from)|recommended (on|by)|via|through|from) .{0,25}(instagram|facebook|youtube|pinterest|reddit|snapchat|reels?)|"
        r"(instagram|facebook|youtube|pinterest|reddit|snapchat|reels?) (ad|ads|add|video|post|page|story|influencer|recommend\w*|suggested)|influencer|youtuber"
    ),
    "discovery_saw_ad": rx(
        r"(from|through|via|after seeing|after i saw|i saw|saw|seen) (an? |the |this |that |your )?(\w+ )?(ad|add|advert|advertisement|commercial)s?\b.{0,30}(this|the|your) (app|game)|"
        r"(downloaded|got|found|installed|tried) (it|this|the app|the game|this game|this app) (from|through|via|after|because of|off) (an? |the |this |that )?(ad|add|advert|advertisement)|"
        r"(from|through|via) (an? |the )?(ad|add|advert|advertisement)\b"
    ),
    "discovery_friend_family": rx(
        r"(friend|sister|brother|mom|mother|dad|father|daughter|son|cousin|aunt|uncle|coworker|co-worker|colleague|neighbor|roommate|boyfriend|girlfriend|husband|wife|grandma|grandmother|teacher|classmate)\w* "
        r"(told|recommended|showed|suggested|introduced|got me|gave me|put me|has it|uses it|downloaded|sent|shared|referred|made me)|"
        r"(recommended|suggested|referred|told|shown|introduced) (to me |me )?by (a |my |an )?(friend|sister|brother|mom|mother|dad|father|daughter|son|cousin|aunt|coworker|colleague|teacher|neighbor)|word of mouth"
    ),
    "discovery_professional": rx(
        r"(therapist|counselor|counsellor|psycholog\w+|psychiatrist|doctor|nurse|occupational therap\w+|social worker|teacher|school) (recommended|suggested|told me|introduced|showed|gave me|assigned|uses|used)|"
        r"(recommended|suggested|prescribed|referred) (to me |me )?by (my |a |the )?(therapist|counselor|counsellor|psychologist|psychiatrist|doctor|nurse|teacher)|(kaiser|employer|insurance) (gave|provides|offers|covers|paid)"
    ),
}

# Author meta flags (not themes)
MINOR_SELF = rx(
    r"\bi'?m (a )?(kid|child|little (girl|boy)|teen\w*|(\d|1[0-7]) ?(yrs?|years?)[- ]?old|(\d|1[0-7]) ?yo\b|in (\d+(st|nd|rd|th)|middle|elementary|high) ?(grade|school))|"
    r"\bi am (a )?(kid|child|little (girl|boy)|teen\w*|(\d|1[0-7]) ?(yrs?|years?)[- ]?old|(\d|1[0-7]) ?yo\b)|\bi'?m (\d|1[0-7])\b|\bi am (\d|1[0-7])\b|"
    r"\b(\d|1[0-7]) ?(yrs?|years?)[- ]?old\b|\b(my )?(mom|mother|dad|father|parents?) (made|let|put|bought|paid|said|won'?t|wouldn'?t|had to|doesn'?t let|didn'?t let|put in|typed|entered)|"
    r"\b(little|young) (girl|boy)\b|\bin (\d+(st|nd|rd|th)|middle|elementary) ?(grade|school)|\bmy (parents?|mom|dad) (passcode|password|card)|\bbc im (a )?(kid|child)\b|\bim (a )?(kid|child|little)\b"
)
ENGLISH_STOP = re.compile(r"\b(the|and|is|it|to|of|this|that|i|you|a|app|game|for|my|with|so|but|have|are|not|very|love|good|great|too)\b", re.I)

# named competitors: (regex on original-case text, require_cap) -> only count when capitalised or followed by 'app'
COMPETITOR_NAMES = {
    "Lake": r"\bLake\b(?! (view|scene|house|side|water))|\blake (app|coloring)\b",
    "Pigment": r"\bPigment\b|\bpigment (app|coloring)\b",
    "Recolor": r"\bRecolor\b|\brecolor (app|coloring)\b",
    "Colorfy": r"\bcolorfy\b",
    "Color Pop": r"color ?pop\b",
    "Happy Color": r"happy ?colou?rs?",
    "Zen Color": r"zen ?colou?r",
    "Procreate": r"procreate",
    "Colora": r"\bcolora\b",
    "Cozy Home": r"cozy home",
    "Color Goods": r"color goods",
    "Tayasui": r"tayasui",
    "Bobbie Goods": r"bobbie goods",
    "Tap Color": r"tap ?color",
    "Paint.ly": r"paint\.?ly",
    "ColorPlanet": r"color ?planet",
    "No.Draw": r"\bno\.?draw\b",
    "Calm": r"\bCalm\b(?= (app|and|or|vs|than|before|is better))|\bthe Calm app\b",
    "Headspace": r"\bhead ?space\b",
    "Finch": r"\bfinch\b",
    "Insight Timer": r"insight timer",
    "Fabulous": r"\bfabulous\b",
    "Daylio": r"\bdaylio\b",
    "Habitica": r"\bhabitica\b",
    "Adobe": r"\badobe\b",
    "Canva": r"\bcanva\b",
    "ChatGPT": r"chat ?gpt",
}
COMP_FLAGS = {k: (0 if k in ("Lake", "Pigment", "Recolor", "Calm") else re.I) for k in COMPETITOR_NAMES}
COMP_RX = {k: re.compile(v, COMP_FLAGS[k]) for k, v in COMPETITOR_NAMES.items()}
APP_SELF = {
    "Lake": {"Lake"}, "Pigment": {"Pigment"}, "Infinity": set(), "ColorPop": {"Color Pop"}, "Recolor": {"Recolor"}, "Colorfy": {"Colorfy"},
    "CozyHome": {"Cozy Home"}, "ColorGoods": {"Color Goods"}, "Colora": {"Colora"}, "HappyColor": {"Happy Color"}, "ZenColor": {"Zen Color"},
    "PixelArt": set(), "PaintByNumber": set(), "Finch": {"Finch"}, "Calm": {"Calm"}, "Headspace": {"Headspace"},
}
# themes that only make sense for the coloring apps (not Finch/Calm/Headspace)
COLORING_ONLY = {"library_quality", "library_freshness_variety", "tools_brush_blend_layers", "apple_pencil_ipad", "cozy_vibe"}
# themes where polarity matters: compute inside 4-5 star band only
POSITIVE_ONLY = {"free_generous_praise", "ads_positive_few_or_none", "value_worth_it"}

def norm(s):
    return (s or "").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("–", "-").replace("—", "-")
