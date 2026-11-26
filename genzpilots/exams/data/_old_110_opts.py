import ast
from pathlib import Path

from exams.bali_ar_ch1_replacements import CH1_REMOVED_QUESTIONS
from exams.bali_ar_ch4_replacements import CH4_REMOVED
from exams.bali_ar_ch567_replacements import CH5_REMOVED, CH6_REMOVED, CH7_REMOVED
from exams.bali_ar_ch8910_replacements import CH8_REMOVED, CH9_REMOVED, CH10_REMOVED

groups = [
    ("1 Definitions", CH1_REMOVED_QUESTIONS),
    ("4 Rules of the air", CH4_REMOVED),
    ("5 Air traffic services", CH5_REMOVED),
    ("6 Separation", CH6_REMOVED),
    ("7 Separation near aerodromes", CH7_REMOVED),
    ("8 Aerodrome control", CH8_REMOVED),
    ("9 Surveillance", CH9_REMOVED),
    ("10 AIS", CH10_REMOVED),
]

root = Path("exams")
found = {}

def grab(stem, options, answer):
    if stem in found:
        return
    if not isinstance(options, list) or not isinstance(answer, int):
        return
    if 0 <= answer < len(options):
        found[stem] = (options, answer)

for path in root.glob("*.py"):
    if "replacement" in path.name:
        continue
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError:
        continue
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and len(node.args) >= 4:
            stem = node.args[1]
            opts = node.args[2]
            ans = node.args[3]
            if isinstance(stem, ast.Constant) and isinstance(stem.value, str) and isinstance(opts, ast.List) and isinstance(ans, ast.Constant):
                options = []
                ok = True
                for elt in opts.elts:
                    if isinstance(elt, ast.Constant) and isinstance(elt.value, str):
                        options.append(elt.value)
                    else:
                        ok = False
                if ok and isinstance(ans.value, int):
                    grab(stem.value, options, ans.value)
        if isinstance(node, ast.Dict):
            data = {}
            for k, v in zip(node.keys, node.values):
                if isinstance(k, ast.Constant) and isinstance(k.value, str):
                    data[k.value] = v
            if "q" in data and "options" in data and "answer" in data:
                qn, opts, ans = data["q"], data["options"], data["answer"]
                if isinstance(qn, ast.Constant) and isinstance(opts, ast.List) and isinstance(ans, ast.Constant) and isinstance(ans.value, int):
                    options = []
                    ok = True
                    for elt in opts.elts:
                        if isinstance(elt, ast.Constant) and isinstance(elt.value, str):
                            options.append(elt.value)
                        else:
                            ok = False
                    if ok:
                        grab(qn.value, options, ans.value)

lines = []
missing = 0
letters = "ABCD"
for title, stems in groups:
    lines.append(f"===== {title} ({len(stems)}) =====")
    lines.append("")
    for n, stem in enumerate(stems, 1):
        lines.append(f"{n}. {stem}")
        hit = found.get(stem)
        if hit is None:
            missing += 1
            lines.append("   (options not found)")
        else:
            options, answer = hit
            for i, opt in enumerate(options):
                mark = "  <-- old answer" if i == answer else ""
                lines.append(f"   {letters[i]}) {opt}{mark}")
        lines.append("")
out = Path("exams/data/_old_110_opts.txt")
out.write_text("\n".join(lines), encoding="utf-8")
print("missing", missing, "chars", out.stat().st_size)
