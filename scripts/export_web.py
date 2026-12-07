#!/usr/bin/env python3
"""Doi link noi bo dang `](slug.md)` thanh `](/kien-thuc/slug)` khi xuat ban len web.
Dung: python3 scripts/export_web.py [--out dir]   (mac dinh: dist/posts)
Khong sua file goc trong posts/. Chi doi link tro toi bai co trong posts/.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = os.path.join(ROOT, "posts")
out = os.path.join(ROOT, "dist", "posts")
if "--out" in sys.argv:
    out = sys.argv[sys.argv.index("--out") + 1]
os.makedirs(out, exist_ok=True)
slugs = {f[:-3] for f in os.listdir(POSTS) if f.endswith(".md")}
pat = re.compile(r"\]\((?:\.\./posts/|posts/)?([a-z0-9-]+)\.md\)")


def fix(m):
    return f"](/kien-thuc/{m.group(1)})" if m.group(1) in slugs else m.group(0)


n = 0
for f in sorted(os.listdir(POSTS)):
    if not f.endswith(".md"):
        continue
    t = open(os.path.join(POSTS, f), encoding="utf-8").read()
    new, c = pat.subn(fix, t)
    n += c
    open(os.path.join(out, f), "w", encoding="utf-8", newline="\n").write(new)
print(f"Da xuat {len(slugs)} bai vao {out}, doi {n} link")
