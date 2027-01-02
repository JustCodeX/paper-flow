---
name: paper-flow
description: Work through research papers - download a paper and add it to the reading list, write audio prompts for NotebookLM (Gemini Notebook), record reading notes and map them to the user's own paper. Use for /paper-flow, "prompt for Maynez 2020", "fetch this paper and add it", "notes on FRANK", or when the user names several papers in a row for audio.
---

# paper-flow

The user listens to papers as audio instead of reading them in one go, and takes their own notes
meanwhile. Answer in their language. If they only name a paper, do step 2; if the PDF is missing, step 1 first.

`SKILL` stands for the folder of this file. All commands run in the user's project. The script
looks for `paper-flow.json` from the current folder upwards; paths in it are relative to that file.

## 0. Set up

`python3 SKILL/scripts/paper.py setup` creates the config, reading list and context file and overwrites
nothing. If there already is a literature folder or reading list, enter their paths in
`paper-flow.json`. Then help fill in the context file, ideally from a proposal. It is uploaded to
Google: no names of third parties, no confidential data, no unpublished results, unless the
user explicitly wants that.

## 1. Fetch and add

1. Check whether the paper is already in the literature folder or the reading list.
2. Look for the published version (ACL Anthology, proceedings), arXiv only as a fallback. Verify
   author, year, title and venue at the source, never from memory.
3. `python3 SKILL/scripts/paper.py fetch URL Author_Year_ShortTitle`, with `_arXiv` at the end for preprints.
   If the site refuses the download, give the user the link. Do not bypass any barriers.
4. `python3 SKILL/scripts/paper.py add FILE.pdf "Author Year, short title" --note "Why: …"`,
   with `--section "HEADING"` for a specific section. If you found the paper yourself, set `--ai`:
   the origin can matter for an AI disclosure.

## 2. Audio prompt

1. `python3 SKILL/scripts/paper.py text FILE.pdf` prints the text. Read the **whole** paper with its
   appendix, long texts in parts. The prompt names real section and table numbers, so check
   each one against the text.
2. Read the context file.
3. Write two versions following `templates/prompt.md`: A at most 1,024, B at most 420 characters.
4. Save both in the prompts folder as `<PDF name>_A.txt` and `<PDF name>_B.txt` and measure them
   with `python3 SKILL/scripts/paper.py count FILE…`. Too long means shorten and measure again.
5. Show both as code blocks with their character count. Below that, "What to listen for": three to five
   points on what matters for the project, where the paper has gaps, and which number is easy to
   misread. If something usual is missing, such as a limitations section, say so.

The user creates the audio themselves in NotebookLM: PDF and context file as sources, prompt A in
the customisation of the audio overview, B only if A does not fit.

## 3. Record notes

Add the notes as sub-items under the paper in the reading list, **word for word**: no polishing, no
correcting, no additions. They are the user's thoughts and later material for their own text.
If a note contradicts the paper, say so in your answer with the location and leave the note as it is.
Only tick off a paper when the user says it is done.

## 4. Map to the own paper

Read the notes and the outline of the user's own paper (`outline` in the config, if set).
Deliver per section: which note belongs there, which paper supports it, what is still missing. Check
evidence against the PDF. Do not write paragraphs for the paper unless asked. Change the outline
only after a yes.
