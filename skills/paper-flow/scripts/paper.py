#!/usr/bin/env python3
"""Tool for the paper-flow skill, standard library only (plus pdftotext for PDFs).

  paper.py setup
  paper.py fetch URL Author_Year_ShortTitle
  paper.py add FILE.pdf "Title" [--note TEXT] [--section NAME] [--ai]
  paper.py text FILE.pdf
  paper.py count FILE...         name ends in _A: at most 1024, _B: at most 420
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
import textwrap
import urllib.error
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
CONFIG = "paper-flow.json"
DEFAULTS = {
    "literature": "literature",
    "reading_list": "literature/reading-list.md",
    "context": "literature/context.md",
    "prompts": "literature/prompts",
    "outline": "",
}
LIMITS = {"_A": 1024, "_B": 420}
MAX_BYTES = 100 * 1024 * 1024


def fail(text):
    sys.exit("Error: " + text)


def config():
    for folder in [pathlib.Path.cwd(), *pathlib.Path.cwd().parents]:
        file = folder / CONFIG
        if file.is_file():
            values = {**DEFAULTS, **json.loads(file.read_text(encoding="utf-8"))}
            return folder, values
    fail(f"no {CONFIG} found, first run in the project folder: paper.py setup")


def setup(_):
    root = pathlib.Path.cwd()
    file = root / CONFIG
    if not file.exists():
        file.write_text(json.dumps(DEFAULTS, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print("created:", CONFIG)
    _, k = config()
    (root / k["literature"]).mkdir(parents=True, exist_ok=True)
    (root / k["prompts"]).mkdir(parents=True, exist_ok=True)
    for name, content in (
        ("reading_list", "READING LIST\n"),
        ("context", (HERE.parent / "templates" / "context.md").read_text(encoding="utf-8")),
    ):
        target = root / k[name]
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            print("created:", k[name])


def fetch(a):
    root, k = config()
    if not re.fullmatch(r"[\w.\-]+", a.name) or a.name.startswith("."):
        fail("use only letters, digits, _ - and dots in the name, e.g. Maynez_2020_Faithfulness")
    url = re.sub(r"^https?://arxiv\.org/abs/", "https://arxiv.org/pdf/", a.url)
    if re.fullmatch(r"https?://aclanthology\.org/[\w.\-]+?/?", url) and not url.endswith(".pdf"):
        url = url.rstrip("/") + ".pdf"
    if not url.startswith(("https://", "http://")):
        fail("only http(s) addresses")
    target = root / k["literature"] / (re.sub(r"\.pdf$", "", a.name) + ".pdf")
    if target.exists():
        fail(f"already exists: {target.relative_to(root)}")
    request = urllib.request.Request(url, headers={"User-Agent": "paper-flow"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = response.read(MAX_BYTES + 1)
    except (urllib.error.URLError, OSError) as e:
        fail(f"download failed ({e}), please load it in the browser: {url}")
    if len(data) > MAX_BYTES:
        fail("file is larger than 100 MB")
    if b"%PDF" not in data[:1024]:
        fail(f"not a PDF, please load it in the browser: {url}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    print(f"downloaded: {target.relative_to(root)} ({len(data) // 1024} KB)")


def pdf_path(name):
    root, k = config()
    if pathlib.Path(name).is_file():
        return pathlib.Path(name).resolve()
    matches = sorted((root / k["literature"]).rglob(pathlib.Path(name).name))
    if len(matches) != 1:
        fail(f"{len(matches)} matches for {name} under {k['literature']}")
    return matches[0]


def wrap(text, first):
    return textwrap.wrap(text, 92, initial_indent=first, subsequent_indent="      " if first == "- [ ] " else "        ",
                         break_long_words=False, break_on_hyphens=False)


def add(a):
    root, k = config()
    list_file = root / k["reading_list"]
    pdf = pdf_path(a.file)
    try:
        link = pdf.relative_to(root)
    except ValueError:
        fail("the PDF is outside the project folder")
    old = list_file.read_text(encoding="utf-8")
    if pdf.name in re.sub(r"\s+", " ", old):
        fail(f"{pdf.name} is already in the reading list")
    title = a.title + (" (AI)" if a.ai else "")
    new = wrap(f"[{title}]({link})", "- [ ] ")
    if a.note:
        new += wrap(a.note, "      - ")
    lines = old.rstrip("\n").split("\n")
    if a.section:
        # Headings are lines without indentation that are not items.
        headings = [i for i, z in enumerate(lines) if z.strip() and not z.startswith((" ", "- "))]
        start = [i for i in headings if a.section.lower() in lines[i].lower()]
        if len(start) != 1:
            fail(f"{len(start)} sections match \"{a.section}\"")
        position = next((i for i in headings if i > start[0]), len(lines))
        while not lines[position - 1].strip():
            position -= 1
    else:
        position = len(lines)
    lines[position:position] = new
    list_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("added:", title)


def pdftotext(pdf):
    try:
        result = subprocess.run(["pdftotext", "-enc", "UTF-8", str(pdf), "-"], capture_output=True)
    except FileNotFoundError:
        fail("pdftotext is missing (brew install poppler)")
    return result.stdout.decode("utf-8", "replace") if result.returncode == 0 else ""


def text(a):
    content = pdftotext(pdf_path(a.file))
    if not content.strip():
        fail("no text in the PDF, probably a scan")
    print(content)


def count(a):
    too_long = False
    for name in a.files:
        file = pathlib.Path(name)
        n = len(file.read_text(encoding="utf-8").strip())
        limit = LIMITS.get(file.stem[-2:])
        bad = limit is not None and n > limit
        too_long |= bad
        print(f"{n:5d}{f' of {limit}' if limit else ''}  {'TOO LONG  ' if bad else ''}{file.name}")
    sys.exit(1 if too_long else 0)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    u = p.add_subparsers(dest="command", required=True)
    u.add_parser("setup").set_defaults(f=setup)
    q = u.add_parser("fetch")
    q.add_argument("url")
    q.add_argument("name")
    q.set_defaults(f=fetch)
    q = u.add_parser("add")
    q.add_argument("file")
    q.add_argument("title")
    q.add_argument("--note")
    q.add_argument("--section")
    q.add_argument("--ai", action="store_true")
    q.set_defaults(f=add)
    q = u.add_parser("text")
    q.add_argument("file")
    q.set_defaults(f=text)
    q = u.add_parser("count")
    q.add_argument("files", nargs="+")
    q.set_defaults(f=count)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
