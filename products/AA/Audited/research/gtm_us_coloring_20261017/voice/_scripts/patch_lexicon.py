import pathlib
p = pathlib.Path(__file__).resolve().parent / "lexicon.py"
lines = p.read_text(encoding="utf-8").split("\n")
new = {
    '"seasonal_holiday_content"': r'''    "seasonal_holiday_content": rx(r"\bchristmas\b|\bhalloween\b|\bvalentine\w*|\beaster\b|thanksgiving|\bholidays?\b|\bseasonal\b|\bspooky\b|\bautumn\b|\bwinter\b|\bsummer\b|\bspring\b|new year|\bxmas\b|mother'?s day|father'?s day|\bpumpkin|\bfall (pages|pictures|theme|collection|designs)"),''',
    '"recommends_to_others"': r'''    "recommends_to_others": rx(r"(highly |totally |strongly |definitely |absolutely |would |i |we |can )(recommend|recommended)\b|\brecommend(ed)? (it|this|to|for)\b|\bmust[- ](have|get|download|try)\b|(everyone|anyone|you) (should|needs? to|must) (get|download|try|use)|(get|download) (it|this)( now| today)?!|i tell (everyone|all my friends)|told (all )?my friends"),''',
    '"star_inflation_note"': r'''    "star_inflation_note": rx(r"\b(only|just) (put|gave|leave|left|giving|chose|picked|selected|rated)\b.{0,30}\b(5|five|1|one)\b|so (people|others|everyone|they|it) (can |will |could )?(see|read|notice) (this|my|it)|(five|5) stars? (so|because|bc|to) (people|others|this|it|you)|(gave|giving|put|leaving) (it )?(a )?(5|five)[- ]?stars? (to|so|because|bc|just)"),''',
}
out, n = [], 0
for ln in lines:
    hit = next((k for k in new if ln.lstrip().startswith(k)), None)
    if hit:
        out.append(new[hit]); n += 1
    else:
        out.append(ln)
p.write_text("\n".join(out), encoding="utf-8")
print("patched", n, "lines")
