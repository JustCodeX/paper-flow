---
name: paper-flow
description: Fachartikel erschließen - Paper herunterladen und in die Leseliste eintragen, Audio-Prompts für NotebookLM (Gemini Notebook) schreiben, Lesenotizen eintragen und dem eigenen Paper zuordnen. Verwenden bei /paper-flow, "Prompt für Maynez 2020", "lad das Paper und trag es ein", "Notizen zu FRANK" oder wenn mehrere Paper nacheinander für Audios genannt werden.
---

# paper-flow

Die Person hört Paper als Audio, statt sie am Stück zu lesen, und macht dabei eigene Notizen.
Antworte in ihrer Sprache. Nennt sie nur ein Paper, mach Schritt 2; fehlt das PDF, vorher Schritt 1.

`SKILL` steht unten für den Ordner dieser Datei. Alle Befehle laufen im Projekt der Person. Das
Skript sucht `paper-flow.json` vom aktuellen Ordner aufwärts; Pfade darin gelten ab dieser Datei.

## 0. Einrichten

`python3 SKILL/scripts/paper.py einrichten` legt Konfig, Leseliste und Kontextdatei an und
überschreibt nichts. Gibt es schon einen Literaturordner oder eine Leseliste, trag deren Pfade in
`paper-flow.json` ein. Hilf dann beim Ausfüllen der Kontextdatei, am besten aus einem Exposé. Sie
wird zu Google hochgeladen: keine Namen Dritter, keine vertraulichen Daten, keine
unveröffentlichten Ergebnisse, außer die Person will das ausdrücklich.

## 1. Holen und eintragen

1. Prüfe, ob das Paper schon im Literaturordner oder in der Leseliste steht.
2. Suche die veröffentlichte Fassung (ACL Anthology, Proceedings), arXiv nur ersatzweise. Belege
   Autor, Jahr, Titel und Ort an der Quelle, nie aus dem Gedächtnis.
3. `python3 SKILL/scripts/paper.py laden URL Autor_Jahr_Kurztitel`, bei Preprints mit `_arXiv` am Ende.
   Verweigert die Seite den Abruf, nenne den Link zum Selbstladen. Keine Schranken umgehen.
4. `python3 SKILL/scripts/paper.py eintragen DATEI.pdf "Autor Jahr, Kurztitel" --notiz "Wozu: …"`,
   mit `--abschnitt "ÜBERSCHRIFT"` für einen bestimmten Abschnitt. Hast du das Paper selbst
   gefunden, setz `--ki`: Die Herkunft kann für eine KI-Erklärung wichtig sein.

## 2. Audio-Prompt

1. `python3 SKILL/scripts/paper.py text DATEI.pdf` gibt den Text aus. Lies das **ganze** Paper mit
   Anhang; lange Texte in Teilen. Der Prompt nennt echte Abschnitts- und Tabellennummern, also
   prüfe jede am Text.
2. Lies die Kontextdatei.
3. Schreib zwei Fassungen nach `vorlagen/prompt.md`: A höchstens 1.024, B höchstens 420 Zeichen.
4. Speichere beide in den Prompt-Ordner als `<PDF-Name>_A.txt` und `<PDF-Name>_B.txt` und miss
   mit `python3 SKILL/scripts/paper.py zeichen DATEI…`. Zu lang heißt kürzen und neu messen.
5. Zeig beide als Codeblock mit Zeichenzahl. Darunter „Worauf du achten kannst“: drei bis fünf
   Punkte, was für das Vorhaben wichtig ist, wo das Paper Lücken hat, welche Zahl man leicht falsch
   versteht. Fehlt im Paper etwas Übliches, etwa ein Limitationen-Abschnitt, sag das.

Das Audio erstellt die Person selbst in NotebookLM: PDF und Kontextdatei als Quellen, Prompt A in
die Anpassung der Audio-Zusammenfassung, B nur, wenn A nicht hineinpasst.

## 3. Notizen eintragen

Trag die Notizen als Unterpunkte beim Paper in der Leseliste ein, **im Wortlaut**: nicht glätten,
nicht korrigieren, nichts ergänzen. Es sind ihre Gedanken und später Material für den eigenen Text.
Widerspricht eine Notiz dem Paper, sag es in der Antwort mit Fundstelle und lass die Notiz stehen.
Abhaken nur, wenn die Person das Paper als fertig bezeichnet.

## 4. Einordnen

Lies die Notizen und die Gliederung des eigenen Papers (`geruest` in der Konfig, falls gesetzt).
Liefere je Abschnitt: welche Notiz hineingehört, welches Paper sie belegt, was noch fehlt. Prüfe
Belege am PDF. Schreib keine Absätze für das Paper, außer die Person bittet darum. Änderungen am
Gerüst erst nach ihrem Ja.
