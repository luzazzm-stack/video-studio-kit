# Checks the kit itself: Python files parse, JSON is valid, and every file a page names exists (also in the downloaded skills).
#   python setup/check.py        run setup/skills.py first
import ast, json, re, sys
from pathlib import Path
KIT = Path(__file__).resolve().parent.parent; DL = Path.home() / ".video-studio-kit"; bad = []
files = [f for f in KIT.rglob("*") if f.is_file() and not {"node_modules", ".git", "__pycache__"} & set(f.parts)]
for f in files:
    try:
        if f.suffix == ".py": ast.parse(f.read_text(encoding="utf-8"))
        if f.suffix == ".json": json.loads(f.read_text(encoding="utf-8"))
    except (SyntaxError, ValueError) as e: bad.append(f"{f.relative_to(KIT)}: {e}")
n = 0
for f in files:
    if f.suffix != ".md": continue
    t = f.read_text(encoding="utf-8")
    for p in set(re.findall(r"(?<![\w/.<-])((?:skills|scripts|setup|workflow|types|reference|docs|commands)/[\w./-]+\.(?:md|py|json|js|mjs|sh|ps1|svg|png|webp)\b)", t)):
        n += 1
        if not any((b / p).exists() for b in (KIT, DL, KIT / "workflow", f.parent)): bad.append(f"{f.relative_to(KIT)} names a missing file: {p}")
print(f"{len(files)} files, {n} file names checked, {len(bad)} problems"); print("\n".join(bad)); sys.exit(1 if bad else 0)
