# paper-flow

Vom Paper zu eigenen Notizen, für alle, die beim Lesen abschweifen: PDF holen, als Audio hören,
Notizen machen, ins eigene Paper einordnen.

Die Schritte 1, 2, 4 und 5 macht ein Skill für [Claude Code](https://claude.com/claude-code),
das Audio macht [NotebookLM](https://notebooklm.google.com).

## Einrichten

Voraussetzungen: Claude Code, Python ab 3.9, `pdftotext` (`brew install poppler`), Google-Konto.

```sh
git clone https://github.com/JustCodeX/paper-flow.git
mkdir -p ~/.claude/skills
ln -s "$PWD/paper-flow/skills/paper-flow" ~/.claude/skills/paper-flow
```

Dann im eigenen Projektordner `/paper-flow einrichten` aufrufen. Das legt `paper-flow.json`, die
Leseliste und die Kontextdatei an. Die Kontextdatei beschreibt dein Vorhaben auf ein bis zwei Seiten.

## Ablauf

1. **Holen:** `/paper-flow https://arxiv.org/abs/2305.14251` lädt das PDF, benennt es
   einheitlich und trägt es in die Leseliste ein.
2. **Prompt:** Claude liest das ganze Paper und schreibt zwei Prompts dafür: A (bis 1.024 Zeichen)
   und B (bis 420), falls A nicht ins Feld passt.
3. **Hören (von Hand):** In NotebookLM ein Notebook anlegen, PDF und Kontextdatei als Quellen
   hochladen. Unter „Studio“ die Audio-Zusammenfassung anpassen: Format „Detaillierte Analyse“,
   Sprache wählen, Prompt A einfügen, erstellen.
4. **Notizen:** Beim Hören mitdiktieren oder tippen, Claude trägt sie unverändert in die Liste ein.
5. **Einordnen:** Claude ordnet die Notizen den Abschnitten deines Papers zu und nennt offene Punkte.

## Gut zu wissen

- Google benennt NotebookLM gerade in „Gemini Notebook“ um, Menüs können abweichen. Die Länge
  lässt sich laut Google-Hilfe nur bei englischen Audios wählen (Stand Dezember 2026).
- Die Audios sind KI-generiert und können Fehler enthalten. Vor dem Zitieren im Paper nachsehen.
- Alles Hochgeladene liegt bei Google: keine vertraulichen Daten in die Kontextdatei.

Zum Schreiben danach passt [schreibstil](https://github.com/JustCodeX/schreibstil): Es prüft Texte gegen
deinen eigenen Ton.

## Lizenz

[MIT](LICENSE)
