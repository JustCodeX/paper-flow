# paper-flow

From a paper to your own notes, for everyone whose mind wanders while reading: get the PDF, listen to it
as audio, take notes, and place them in your own paper.

A skill for [Claude Code](https://claude.com/claude-code) does steps 1, 2, 4 and 5, and
[NotebookLM](https://notebooklm.google.com) makes the audio.

## Setup

Requirements: Claude Code, Python 3.9 or newer, `pdftotext` (`brew install poppler`), a Google account.

```sh
git clone https://github.com/JustCodeX/paper-flow.git
mkdir -p ~/.claude/skills
ln -s "$PWD/paper-flow/skills/paper-flow" ~/.claude/skills/paper-flow
```

Then run `/paper-flow setup` in your own project folder. It creates `paper-flow.json`, the reading list and
the context file. The context file describes your project on one or two pages.

## Steps

1. **Fetch:** `/paper-flow https://arxiv.org/abs/2305.14251` downloads the PDF, gives it a consistent
   name and adds it to the reading list.
2. **Prompt:** Claude reads the whole paper and writes two prompts for it: A (up to 1,024 characters)
   and B (up to 420), in case A does not fit the field.
3. **Listen (by hand):** Create a notebook in NotebookLM and upload the PDF and the context file as
   sources. Under "Studio", customise the audio overview: format "Deep Dive", choose the language,
   paste prompt A, generate.
4. **Notes:** Dictate or type while listening. Claude adds the notes to the list unchanged.
5. **Map:** Claude assigns the notes to the sections of your paper and names open points.

## Good to know

- Google is renaming NotebookLM to "Gemini Notebook", so menus may differ. According to Google's help
  pages, the length can only be chosen for English audio (as of December 2026).
- The audio is AI-generated and can contain mistakes. Check the paper before you cite it.
- Everything you upload is stored by Google: no confidential data in the context file.
- Claude answers in your language, and the audio prompts can be in any language NotebookLM supports.

For writing afterwards, see [schreibstil](https://github.com/JustCodeX/schreibstil): it checks texts against
your own tone.

## License

[MIT](LICENSE)
