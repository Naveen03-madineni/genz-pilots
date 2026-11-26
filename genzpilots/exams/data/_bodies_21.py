from pathlib import Path
root = Path(r"C:\Users\Acer\Desktop\ocr work\bali_pages_v2")
out = Path(r"exams/data")
for name, pages in {
    "_ch21_body.txt": list(range(583, 588)),
    "_ch22_body.txt": [593],
}.items():
    parts = []
    for n in pages:
        t = (root / f"page_{n:04d}.txt").read_text(encoding="utf-8", errors="replace")
        parts.append(f"\n---{n}---\n" + t)
    (out / name).write_text("".join(parts), encoding="utf-8")
    print(name, sum(len(p) for p in parts))

# peek 591-596 first 6 lines
for n in range(588, 597):
    lines = (root / f"page_{n:04d}.txt").read_text(encoding="utf-8", errors="replace").splitlines()
    head = " | ".join(x.strip() for x in lines[:4] if x.strip())
    print(n, head[:180])
