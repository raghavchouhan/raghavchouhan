#!/usr/bin/env python3
"""Check every URL and local image path in README.md. Run from the repo root: python3 tools/check_links.py"""
import os, re, sys, urllib.request, urllib.error

text = open("README.md", encoding="utf-8").read()
urls = sorted(set(re.findall(r'https?://[^\s"\')<>\]]+', text)))
paths = sorted(set(re.findall(r'(?:src|srcset)="(assets/[^"]+)"', text)))
bad = 0

for p in paths:
    ok = os.path.exists(p)
    bad += not ok
    print(("ok   " if ok else "MISSING ") + p)

# These only exist after the first workflow run (the `output` branch), so a 404 there is expected before then.
for u in urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "link-check"})
        code = urllib.request.urlopen(req, timeout=15).status
        print(f"{code}  {u}")
    except urllib.error.HTTPError as e:
        bad += 1
        print(f"{e.code}  {u}")
    except Exception as e:
        bad += 1
        print(f"ERR  {u}  ({e})")

sys.exit(1 if bad else 0)
