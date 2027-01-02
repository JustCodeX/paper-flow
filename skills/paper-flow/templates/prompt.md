# Structure of the audio prompts

Most of it explains the paper on its own, and a short final part relates it to the project. This
separation matters, because otherwise the audio attributes its own interpretations to the paper.

Write the prompt in the language the audio should have.

## Version A (at most 1,024 characters)

```
Explain "TITLE" (AUTHORS, VENUE YEAR) thoroughly, with numbers and references to sections/tables/figures.
Part 1 (main part), only from the paper:
1) Problem, research questions, gap (section)
2) Definitions of the key terms (section)
3) Data and setup (section, table)
4) Method or annotation, agreement (section)
5) Results with numbers (section, table)
6) The authors' limitations, separate from yours
7) Key message
Explain technical terms briefly. Add nothing that is not in the paper.
Part 2, short, only with the context file, marked as interpretation: TWO TO FOUR SPECIFIC QUESTIONS.
```

The points follow the paper, not this list. A survey has no research question of its own: follow its
chapters and say which ones are covered in depth and which only briefly.

## Version B (at most 420 characters)

```
Explain "SHORT TITLE" (AUTHORS) thoroughly, with numbers and section references: KEYWORDS IN THE ORDER OF THE PAPER. Only from the paper, add nothing. Then briefly, only with the context file and marked as interpretation: ONE OR TWO LINKS.
```

## Example (Maynez et al. 2020, version A)

```
Explain "On Faithfulness and Factuality in Abstractive Summarization" (Maynez et al., ACL 2020) thoroughly, with numbers and section/table/figure references.
Part 1 (main part), only from the paper:
1) Problem, four research questions, example (1, Fig. 1)
2) Definitions: hallucination, intrinsic, extrinsic, factual; the authors' stance (2)
3) XSum, systems, ROUGE/BERTScore (3–5.1, Tab. 1)
4) Human evaluation: procedure, pilot, three annotators, counting rule, Fleiss κ (5.2, Fig. 2, appendix)
5) Results: hallucinations, gold references, factuality (5.2–5.3, Tab. 2)
6) Entailment and QA as measures, correlations (5.4, Tab. 3–4, Fig. 3)
7) Model selection with entailment (5.5, Tab. 5)
8) Conclusion (7), key message
Explain terms briefly. Add nothing that is not in the paper.
Part 2, short, only with the context file, marked as interpretation: groundedness = faithfulness? May minutes contain something true that was never said? References that hallucinate themselves.
```
