#!/usr/bin/env python3
"""Pre-merge check for net.buteranet.com. Standard library only: python _tools/check_site.py
Exits 1 on any problem. The underscore keeps GitHub Pages from publishing this folder."""
import html.parser
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://net.buteranet.com"
problems = []


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.h1, self.meta, self.canonical = [], [], 0, {}, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "h1":
            self.h1 += 1
        if tag == "meta" and a.get("name"):
            self.meta[a["name"]] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        self.refs += [a[k] for k in ("href", "src") if a.get(k)]


def files(*suffixes):
    return [p for p in ROOT.rglob("*") if p.suffix in suffixes
            and not any(part.startswith((".", "_")) for part in p.relative_to(ROOT).parts)]


def target(url):
    path = ROOT / url.lstrip("/")
    return path / "index.html" if url.endswith("/") else path


pages = {}
for path in files(".html"):
    pages[path] = Page()
    pages[path].feed(path.read_text(encoding="utf-8"))

# Text rules. The dash is built from its code point so this file passes its own rule.
RULES = [
    (chr(0x2014) + "|&mdash;|&#8212;|&#x2014;", "em-dash"),  # LANGCHK-OK
    (r"\[CONFIRM", "unfilled [CONFIRM] slot"),
    (r"(?i)\b(one|another|next)[- ]engineer\b|\binfrastructure engineering\b", "'engineer' as a self-description (use consultant)"),
    (r"24/7", "24/7 claim"),
]
for path in files(".html", ".css", ".js", ".md", ".xml", ".txt"):
    text = path.read_text(encoding="utf-8")
    name = path.relative_to(ROOT)
    for pattern, label in RULES:
        if label.startswith("unfilled") and path.suffix != ".html":
            continue  # README and the stylesheet describe the slot
        for m in re.finditer(pattern, text):
            problems.append(f"{name}:{text[:m.start()].count(chr(10)) + 1}: {label}")

for path, page in pages.items():
    name = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    for dup in {i for i in page.ids if page.ids.count(i) > 1}:
        problems.append(f"{name}: duplicate id {dup}")
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
        try:
            json.loads(block)
        except ValueError as e:
            problems.append(f"{name}: structured data does not parse: {e}")
    for ref in page.refs:
        ref = ref.replace(SITE, "", 1) if ref.startswith(SITE) else ref
        if re.match(r"[a-z]+:|//", ref):
            continue
        url, _, frag = ref.partition("#")
        dest = target(url) if url else path
        if not dest.is_file():
            problems.append(f"{name}: broken link {ref}")
        elif frag and dest in pages and frag not in pages[dest].ids:
            problems.append(f"{name}: no #{frag} on {url or 'this page'}")
    if path.name == "index.html" and "http-equiv=\"refresh\"" not in text:
        if page.h1 != 1:
            problems.append(f"{name}: {page.h1} h1 headings")
        if not page.meta.get("description"):
            problems.append(f"{name}: no description")
        url = SITE + "/" + path.parent.relative_to(ROOT).as_posix().strip(".")
        url = url.rstrip("/") + "/"
        if page.canonical != url:
            problems.append(f"{name}: canonical is {page.canonical}, expected {url}")
        if f"<loc>{url}</loc>" not in (ROOT / "sitemap.xml").read_text(encoding="utf-8"):
            problems.append(f"{name}: missing from sitemap.xml")

print("\n".join(problems) or f"OK: {len(pages)} HTML files checked")
sys.exit(bool(problems))
