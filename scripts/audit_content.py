"""Cross-repository documentation audit; read-only, no automatic deletion."""
import argparse
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

NAMES = ("Cybersecurity-Detection-Engineering", "Artificial-Intelligence-Cyber-Shield")
EXCLUDED = {"Research-Portfolio-Deployment", ".git", ".github"}
def documents(root):
    return sorted(p for p in root.rglob("*.md")
                  if not EXCLUDED.intersection(p.relative_to(root).parts)
                  and p.name not in {"LICENSE.md", "CODE_OF_CONDUCT.md", "CONTRIBUTING.md"})

def tokens(text):
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    text = re.sub(r'https?://\S+', '', text)
    return re.findall(r"[a-z0-9]+", text.lower())

def shingles(text):
    t = tokens(text)
    return {tuple(t[i:i+7]) for i in range(len(t)-6)}

def sections(text):
    for block in re.split(r'\n(?=#{1,4} )', text):
        heading = block.splitlines()[0] if block.splitlines() else ""
        if re.match(r"^#{1,4}\s+(?:APA\s*7\s+|Key\s+|Selected\s+|Primary\s+)?(?:References|Sources|Bibliography)\b", heading, re.I):
            continue  # Shared bibliographic citations are not substantive duplication.
        if len(tokens(block)) >= 80:
            yield block.splitlines()[0][:120], shingles(block)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("detection", type=Path)
    ap.add_argument("shield", type=Path)
    ap.add_argument("--report", type=Path, default=Path("content-audit.md"))
    args = ap.parse_args()
    roots = dict(zip(NAMES, (args.detection.resolve(), args.shield.resolve())))
    if any(not root.is_dir() for root in roots.values()):
        raise SystemExit("Both repository checkouts are required.")
    docs = {n: documents(r) for n,r in roots.items()}
    errors, warnings = [], []
    index = defaultdict(list)
    for n, paths in docs.items():
        root = roots[n]
        for path in paths:
            text = path.read_text(encoding="utf-8")
            # Check ordinary inline Markdown links, not fenced examples.
            prose = re.sub(r'(?ms)^ *' + chr(96)*3 + r'.*?^ *' + chr(96)*3 + r'[^\n]*', '', text)
            for raw in re.findall(r'\]\(([^)\s]+)\)', prose):
                u = urlsplit(raw)
                if u.scheme or u.netloc:
                    if u.netloc != "github.com":
                        continue
                    parts = u.path.strip("/").split("/")
                    if len(parts)<5 or parts[0].lower()!="yuval14" or parts[1] not in roots or parts[2] not in ("blob","tree"):
                        continue
                    target = roots[parts[1]] / unquote("/".join(parts[4:]))
                    expected = "main" if parts[1]==NAMES[0] else "master"
                    if parts[3] != expected:
                        warnings.append(f"Branch/version not checked: {n}/{path.relative_to(root)} -> {raw}")
                        continue
                else:
                    if not u.path:
                        continue
                    target = path.parent / unquote(u.path)
                if not target.exists():
                    errors.append(f"{n}/{path.relative_to(root)} -> {raw}")
            for heading, grams in sections(text):
                if grams:
                    index[n].append((str(path.relative_to(root)),heading,grams))
    pairs = []
    for a, ha, sa in index[NAMES[0]]:
        for b, hb, sb in index[NAMES[1]]:
            shared = len(sa & sb)
            if shared < 25:
                continue
            containment = shared/min(len(sa),len(sb))
            if containment >= .45:
                pairs.append((containment,shared,a,ha,b,hb))
    lines = ["# Cross-repository documentation audit","",
             "Heuristic lexical overlap only; not semantic equivalence or proof of duplication.",
             "Bibliography sections are excluded from similarity scoring; other shared terminology may be legitimate.",
             "No automatic content changes are made.","",
             f"Markdown documents: {len(docs[NAMES[0]])} detection, {len(docs[NAMES[1]])} AI Shield.",
             f"Missing link targets: {len(errors)}; review candidates: {len(pairs)}; branch warnings: {len(warnings)}.",
             "", "## Missing link targets", *[f"- {e}" for e in sorted(set(errors))],
             "", "## Review candidates"]
    for score, shared, a, ha, b, hb in sorted(pairs, reverse=True):
        lines.append(f"- {score:.0%} containment ({shared} shared 7-word sequences): {a} / {ha} vs {b} / {hb}")
    lines += ["", "## Branch warnings", *[f"- {w}" for w in sorted(set(warnings))]]
    args.report.write_text("\n".join(lines)+"\n",encoding="utf-8")
    print("\n".join(lines))
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
