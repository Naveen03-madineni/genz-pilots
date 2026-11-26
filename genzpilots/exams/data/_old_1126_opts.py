import ast
import html
from pathlib import Path
import pymupdf

from exams.bali_ar_ch11_replacements import CH11_REMOVED
from exams.bali_ar_ch12_replacements import CH12_REMOVED
from exams.bali_ar_ch13_replacements import CH13_REMOVED
from exams.bali_ar_ch14_replacements import CH14_REMOVED
from exams.bali_ar_ch15_replacements import CH15_REMOVED
from exams.bali_ar_ch16_replacements import CH16_REMOVED
from exams.bali_ar_ch18_replacements import CH18_REMOVED
from exams.bali_ar_ch19_replacements import CH19_REMOVED
from exams.bali_ar_ch20_replacements import CH20_REMOVED
from exams.bali_ar_ch21_replacements import CH21_REMOVED
from exams.bali_ar_ch22_replacements import CH22_REMOVED
from exams.bali_hf_ch23_replacements import (
    CH23_REMOVED, CH24_REMOVED, CH25_REMOVED, CH26_REMOVED,
)

groups = [
    ("11 Search and rescue", CH11_REMOVED),
    ("12 Visual aids", CH12_REMOVED),
    ("13 ANS procedures", CH13_REMOVED),
    ("14 National law", CH14_REMOVED),
    ("15 Personnel licensing", CH15_REMOVED),
    ("16 Airworthiness", CH16_REMOVED),
    ("18 Special ops and hazards", CH18_REMOVED),
    ("19 Communications", CH19_REMOVED),
    ("20 Accident and incident", CH20_REMOVED),
    ("21 Facilitation", CH21_REMOVED),
    ("22 Security", CH22_REMOVED),
    ("23 Human performance", CH23_REMOVED),
    ("24 CRM, TEM and LOFT", CH24_REMOVED),
    ("25 Aviation psychology", CH25_REMOVED),
    ("26 Aviation physiology", CH26_REMOVED),
]

root = Path("exams")
found = {}

def grab(stem, options, answer):
    if stem in found:
        return
    if isinstance(options, list) and isinstance(answer, int) and 0 <= answer < len(options):
        found[stem] = (options, answer)

for path in root.rglob("*.py"):
    if "replacement" in path.name:
        continue
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (SyntaxError, UnicodeError):
        continue
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and len(node.args) >= 4:
            stem, opts, ans = node.args[1], node.args[2], node.args[3]
            if isinstance(stem, ast.Constant) and isinstance(stem.value, str) and isinstance(opts, ast.List) and isinstance(ans, ast.Constant) and isinstance(ans.value, int):
                options, ok = [], True
                for elt in opts.elts:
                    if isinstance(elt, ast.Constant) and isinstance(elt.value, str):
                        options.append(elt.value)
                    else:
                        ok = False
                if ok:
                    grab(stem.value, options, ans.value)
        if isinstance(node, ast.Dict):
            data = {}
            for k, v in zip(node.keys, node.values):
                if isinstance(k, ast.Constant) and isinstance(k.value, str):
                    data[k.value] = v
            if "q" in data and "options" in data and "answer" in data:
                qn, opts, ans = data["q"], data["options"], data["answer"]
                if isinstance(qn, ast.Constant) and isinstance(opts, ast.List) and isinstance(ans, ast.Constant) and isinstance(ans.value, int):
                    options, ok = [], True
                    for elt in opts.elts:
                        if isinstance(elt, ast.Constant) and isinstance(elt.value, str):
                            options.append(elt.value)
                        else:
                            ok = False
                    if ok:
                        grab(qn.value, options, ans.value)

missing = []
parts = [
    "<h1>Air Regulations and Human Performance, chapters 11 to 26</h1>",
    "<p class='note'>These are the old questions that were taken out because the answer was not on that chapter's body. "
    "The option in bold is the answer the question used to have. "
    "Chapter 17 had no questions taken out.</p>",
]
letters = "ABCD"
for title, stems in groups:
    parts.append(f"<h2>{html.escape(title)} ({len(stems)})</h2>")
    for n, stem in enumerate(stems, 1):
        parts.append(f"<p class='q'><b>{n}. {html.escape(stem)}</b></p>")
        hit = found.get(stem)
        if hit is None:
            missing.append(stem)
            parts.append("<p class='opt'>(options not found)</p>")
            continue
        options, answer = hit
        for i, opt in enumerate(options):
            label = f"{letters[i]}) {opt}"
            if i == answer:
                parts.append(f"<p class='opt'><b>{html.escape(label)} — old answer</b></p>")
            else:
                parts.append(f"<p class='opt'>{html.escape(label)}</p>")

print("missing", len(missing))
for m in missing:
    print("MISS", m[:100])

doc_html = """
<style>
body { font-family: sans-serif; font-size: 10.5pt; color: #1a1a1a; }
h1 { font-size: 16pt; margin: 0 0 8pt 0; }
h2 { font-size: 13pt; margin: 14pt 0 6pt 0; color: #123; }
p.note { font-size: 10pt; margin: 0 0 8pt 0; }
p.q { margin: 8pt 0 2pt 0; }
p.opt { margin: 0 0 1pt 14pt; }
</style>
""" + "\n".join(parts)

out = Path(r"C:\Users\Acer\Desktop\AR_chapters_11-26_old_questions.pdf")
story = pymupdf.Story(doc_html)
writer = pymupdf.DocumentWriter(str(out))
mediabox = pymupdf.paper_rect("a4")
where = mediabox + (42, 42, -42, -46)
more = 1
while more:
    device = writer.begin_page(mediabox)
    more, _ = story.place(where)
    story.draw(device)
    writer.end_page()
writer.close()
doc = pymupdf.open(str(out))
print("pages", doc.page_count, "bytes", out.stat().st_size)
print(doc[0].get_text()[:200].replace("\n", " | "))
print(doc[-1].get_text()[-180:].replace("\n", " | "))
