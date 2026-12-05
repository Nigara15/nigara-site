#!/usr/bin/env python3
"""Check that kk/ru/en have identical keys and that every data-i18n key in
index.html exists in all languages. Run from the repository root:
    python3 tools/check_i18n.py
"""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
i18n = (root / "js" / "i18n.js").read_text(encoding="utf-8")
html = (root / "index.html").read_text(encoding="utf-8")

blocks = {}
for lang in ("kk", "ru", "en"):
    m = re.search(r"\b%s:\s*\{(.*?)\n  \}" % lang, i18n, re.S)
    if not m:
        sys.exit("Could not find the '%s' block in js/i18n.js" % lang)
    keys = re.findall(r'^\s*"([^"]+)"\s*:\s*"(.*)"\s*,?\s*$', m.group(1), re.M)
    blocks[lang] = dict(keys)

problems = 0
all_keys = set().union(*[set(b) for b in blocks.values()])
for lang, data in blocks.items():
    missing = sorted(all_keys - set(data))
    empty = sorted(k for k, v in data.items() if not v.strip())
    print("%s: %d keys" % (lang, len(data)))
    for k in missing:
        print("  MISSING in %s: %s" % (lang, k))
        problems += 1
    for k in empty:
        print("  EMPTY in %s: %s" % (lang, k))
        problems += 1

used = set(re.findall(r'data-i18n="([^"]+)"', html))
used |= set(re.findall(r'data-i18n-attr="[^":]+:([^"]+)"', html))
for k in sorted(used):
    for lang, data in blocks.items():
        if k not in data:
            print("  HTML key '%s' not found in %s" % (k, lang))
            problems += 1

print("OK: all keys are consistent." if problems == 0 else "%d problem(s) found." % problems)
sys.exit(1 if problems else 0)
