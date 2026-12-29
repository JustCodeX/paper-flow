#!/usr/bin/env python3
"""Werkzeug zum Skill paper-flow, nur Standardbibliothek (für PDFs zusätzlich pdftotext).

  paper.py einrichten
  paper.py laden URL Autor_Jahr_Kurztitel
  paper.py eintragen DATEI.pdf "Titel" [--notiz TEXT] [--abschnitt NAME] [--ki]
  paper.py text DATEI.pdf
  paper.py zeichen DATEI...      Name endet auf _A: höchstens 1024, _B: höchstens 420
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

HIER = pathlib.Path(__file__).resolve().parent
KONFIG = "paper-flow.json"
STANDARD = {
    "literatur": "literatur",
    "leseliste": "literatur/leseliste.md",
    "kontext": "literatur/kontext.md",
    "prompts": "literatur/prompts",
    "geruest": "",
}
GRENZEN = {"_A": 1024, "_B": 420}
MAX_BYTES = 100 * 1024 * 1024


def ende(text):
    sys.exit("Fehler: " + text)


def konfig():
    for ordner in [pathlib.Path.cwd(), *pathlib.Path.cwd().parents]:
        datei = ordner / KONFIG
        if datei.is_file():
            werte = {**STANDARD, **json.loads(datei.read_text(encoding="utf-8"))}
            return ordner, werte
    ende(f"keine {KONFIG} gefunden, zuerst im Projektordner: paper.py einrichten")


def einrichten(_):
    wurzel = pathlib.Path.cwd()
    datei = wurzel / KONFIG
    if not datei.exists():
        datei.write_text(json.dumps(STANDARD, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print("angelegt:", KONFIG)
    _, k = konfig()
    (wurzel / k["literatur"]).mkdir(parents=True, exist_ok=True)
    (wurzel / k["prompts"]).mkdir(parents=True, exist_ok=True)
    for name, inhalt in (
        ("leseliste", "LESELISTE\n"),
        ("kontext", (HIER.parent / "vorlagen" / "kontext.md").read_text(encoding="utf-8")),
    ):
        ziel = wurzel / k[name]
        if not ziel.exists():
            ziel.parent.mkdir(parents=True, exist_ok=True)
            ziel.write_text(inhalt, encoding="utf-8")
            print("angelegt:", k[name])


def laden(a):
    wurzel, k = konfig()
    if not re.fullmatch(r"[\w.\-]+", a.name) or a.name.startswith("."):
        ende("Name nur aus Buchstaben, Ziffern, _ - und Punkt, z. B. Maynez_2020_Faithfulness")
    url = re.sub(r"^https?://arxiv\.org/abs/", "https://arxiv.org/pdf/", a.url)
    if re.fullmatch(r"https?://aclanthology\.org/[\w.\-]+?/?", url) and not url.endswith(".pdf"):
        url = url.rstrip("/") + ".pdf"
    if not url.startswith(("https://", "http://")):
        ende("nur http(s)-Adressen")
    ziel = wurzel / k["literatur"] / (re.sub(r"\.pdf$", "", a.name) + ".pdf")
    if ziel.exists():
        ende(f"gibt es schon: {ziel.relative_to(wurzel)}")
    anfrage = urllib.request.Request(url, headers={"User-Agent": "paper-flow"})
    try:
        with urllib.request.urlopen(anfrage, timeout=60) as antwort:
            daten = antwort.read(MAX_BYTES + 1)
    except (urllib.error.URLError, OSError) as e:
        ende(f"Abruf gescheitert ({e}), bitte im Browser laden: {url}")
    if len(daten) > MAX_BYTES:
        ende("Datei größer als 100 MB")
    if b"%PDF" not in daten[:1024]:
        ende(f"kein PDF, bitte im Browser laden: {url}")
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_bytes(daten)
    print(f"geladen: {ziel.relative_to(wurzel)} ({len(daten) // 1024} KB)")


def pdf_pfad(name):
    wurzel, k = konfig()
    if pathlib.Path(name).is_file():
        return pathlib.Path(name).resolve()
    treffer = sorted((wurzel / k["literatur"]).rglob(pathlib.Path(name).name))
    if len(treffer) != 1:
        ende(f"{len(treffer)} Treffer für {name} unter {k['literatur']}")
    return treffer[0]


def umbrechen(text, erste):
    return textwrap.wrap(text, 92, initial_indent=erste, subsequent_indent="      " if erste == "- [ ] " else "        ",
                         break_long_words=False, break_on_hyphens=False)


def eintragen(a):
    wurzel, k = konfig()
    liste = wurzel / k["leseliste"]
    pdf = pdf_pfad(a.datei)
    try:
        link = pdf.relative_to(wurzel)
    except ValueError:
        ende("das PDF liegt außerhalb des Projektordners")
    alt = liste.read_text(encoding="utf-8")
    if pdf.name in re.sub(r"\s+", " ", alt):
        ende(f"{pdf.name} steht schon in der Leseliste")
    titel = a.titel + (" (KI)" if a.ki else "")
    neu = umbrechen(f"[{titel}]({link})", "- [ ] ")
    if a.notiz:
        neu += umbrechen(a.notiz, "      - ")
    zeilen = alt.rstrip("\n").split("\n")
    if a.abschnitt:
        # Überschriften sind Zeilen ohne Einrückung, die kein Punkt sind.
        koepfe = [i for i, z in enumerate(zeilen) if z.strip() and not z.startswith((" ", "- "))]
        start = [i for i in koepfe if a.abschnitt.lower() in zeilen[i].lower()]
        if len(start) != 1:
            ende(f"{len(start)} Abschnitte passen auf „{a.abschnitt}“")
        stelle = next((i for i in koepfe if i > start[0]), len(zeilen))
        while not zeilen[stelle - 1].strip():
            stelle -= 1
    else:
        stelle = len(zeilen)
    zeilen[stelle:stelle] = neu
    liste.write_text("\n".join(zeilen) + "\n", encoding="utf-8")
    print("eingetragen:", titel)


def pdftotext(pdf):
    try:
        lauf = subprocess.run(["pdftotext", "-enc", "UTF-8", str(pdf), "-"], capture_output=True)
    except FileNotFoundError:
        ende("pdftotext fehlt (brew install poppler)")
    return lauf.stdout.decode("utf-8", "replace") if lauf.returncode == 0 else ""


def text(a):
    inhalt = pdftotext(pdf_pfad(a.datei))
    if not inhalt.strip():
        ende("kein Text im PDF, vermutlich ein Scan")
    print(inhalt)


def zeichen(a):
    zu_lang = False
    for name in a.dateien:
        datei = pathlib.Path(name)
        n = len(datei.read_text(encoding="utf-8").strip())
        grenze = GRENZEN.get(datei.stem[-2:])
        schlecht = grenze is not None and n > grenze
        zu_lang |= schlecht
        print(f"{n:5d}{f' von {grenze}' if grenze else ''}  {'ZU LANG  ' if schlecht else ''}{datei.name}")
    sys.exit(1 if zu_lang else 0)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    u = p.add_subparsers(dest="befehl", required=True)
    u.add_parser("einrichten").set_defaults(f=einrichten)
    q = u.add_parser("laden")
    q.add_argument("url")
    q.add_argument("name")
    q.set_defaults(f=laden)
    q = u.add_parser("eintragen")
    q.add_argument("datei")
    q.add_argument("titel")
    q.add_argument("--notiz")
    q.add_argument("--abschnitt")
    q.add_argument("--ki", action="store_true")
    q.set_defaults(f=eintragen)
    q = u.add_parser("text")
    q.add_argument("datei")
    q.set_defaults(f=text)
    q = u.add_parser("zeichen")
    q.add_argument("dateien", nargs="+")
    q.set_defaults(f=zeichen)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
