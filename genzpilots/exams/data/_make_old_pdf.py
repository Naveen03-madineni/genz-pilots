import html
from pathlib import Path
import pymupdf

src = Path(r"exams/data/_old_110_opts.txt").read_text(encoding="utf-8")
parts = [
    "<h1>Air Regulations, chapters 1 to 10</h1>",
    "<p class='note'>These are the old questions that were taken out because the answer was not on that chapter's body. "
    "The option in bold is the answer the question used to have. "
    "Chapters 2 and 3 had no questions taken out.</p>",
]
for raw in src.splitlines():
    line = raw.rstrip()
    if not line:
        continue
    if line.startswith("====="):
        title = line.strip("= ").strip()
        parts.append(f"<h2>{html.escape(title)}</h2>")
        continue
    if "  <-- old answer" in line:
        text = line.replace("  <-- old answer", "")
        parts.append(f"<p class='opt good'><b>{html.escape(text)} — old answer</b></p>")
        continue
    if line[:2].isdigit() and ". " in line[:5]:
        parts.append(f"<p class='q'><b>{html.escape(line)}</b></p>")
        continue
    parts.append(f"<p class='opt'>{html.escape(line)}</p>")

doc_html = """
<style>
body { font-family: sans-serif; font-size: 10.5pt; color: #1a1a1a; }
h1 { font-size: 16pt; margin: 0 0 8pt 0; }
h2 { font-size: 13pt; margin: 14pt 0 6pt 0; color: #123; }
p.note { font-size: 10pt; margin: 0 0 8pt 0; }
p.q { margin: 8pt 0 2pt 0; }
p.opt { margin: 0 0 1pt 14pt; }
p.good { margin: 0 0 1pt 14pt; }
</style>
""" + "\n".join(parts)

out = Path(r"C:\Users\Acer\Desktop\AR_chapters_1-10_old_questions.pdf")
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
print(out, out.stat().st_size)
