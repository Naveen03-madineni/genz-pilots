from pathlib import Path
text = Path(r"exams/data/_qs_1720.txt").read_text(encoding="utf-8")
for name in ("special-ops", "communications", "accident"):
    part = text.split("===== " + name)[1].split("=====")[0]
    out = []
    for line in part.splitlines():
        if line.startswith("Q: "):
            out.append(line[3:])
    Path(r"exams/data/_" + name + "_stems.txt").write_text("\n".join(out), encoding="utf-8")
    print(name, len(out))
