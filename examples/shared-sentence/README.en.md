# Removing a pair and removing a sentence answer different questions

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Imagine a paper that states its question and describes its data in one sentence. The cosine similarity of that sentence with itself is 1. How much does this pair raise the average? The three cases below are synthetic. They use no real papers or model outputs.

## Inputs and calculation

For each document, list sentence positions once per role, research question (Q) or data (D). Give every pair across the two lists equal weight. With the unit vectors below, each dot product equals the cosine similarity. Positions a and d have identical vectors.

```text
a = (1, 0)     b = (0, 1)     c = (3/5, 4/5)     d = (1, 0)
```

- `all` · Average over all pairs.
- `off` · Exclude only pairs with the same position on both sides.
- `drop` · Remove shared positions from both lists and average the remaining pairs.

Let N be the total number of pairs, s the number of self-pairs and m the mean over the remaining pairs. The identity requires at least one remaining pair.

```text
N > s
all = (s + (N − s) × m) / N
all − off = (s / N) × (1 − m)
```

With any self-pairs and m below 1, removing the self-pairs must lower the mean. The informative quantity is the size of the drop. The formula cannot tell us whether assigning the sentence to both roles was a mistake.

## Check by hand

In A, Q contains a,b and D contains a,c. The dot products in order are 1, 3/5, 0 and 4/5. Removing only (a,a) leaves three pairs. Removing a from both lists leaves only (b,c), whose mean exceeds the original mean. B distinguishes an observed zero from an undefined mean. In C, the vectors at different positions are identical, so the mean stays at 1 after the self-pair is removed.

Each cell shows the mean and the number of pairs n.

| case | all | off | drop |
|---|---|---|---|
| A | 3/5 (n=4) | 7/15 (n=3) | 4/5 (n=1) |
| B | 1/2 (n=2) | 0 (n=1) | NA (n=0) |
| C | 1 (n=2) | 1 (n=1) | NA (n=0) |

Run from the repository root with Python 3.10 or later. Only the standard library is required. The check fails if the calculated results differ from the expected values.

```sh
python -B examples/shared-sentence/check.py
```

[cases.tsv](cases.tsv) · [check.py](check.py)

In the version 1 tab-separated file, case identifies the example. The question and data columns list comma-separated positions. Each `_n` counts retained pairs and each `_mean` is a reduced fraction or integer. NA means no pairs remain. Unknown positions and duplicates within a list are errors.

This example averages sentence-level cosines within a paper. It does not measure the cosine of concatenated texts, neighbors across papers, citation gaps or causal effects. No independent human judgments were collected.

## Sources and review

Synthetic example 04 by Black Box et al. contributors. Code and synthetic data use Apache-2.0. Explanations and translations use CC BY 4.0. Cite the commit used.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Calculation, example code, five language editions and self-checks. A separate conversation with the same settings checked the underlying analysis.

Anthropic Claude Code · `claude-opus-5-6` · `high` — Reviewed the underlying analysis. Neither review assessed this example or its translations for publication. There was no human scholarly or translation review.

[Black Box et al.](../../README.en.md) · [Research record](../../RESEARCH.md#en) · [Licensing](../../LICENSING.md#en) · [Citation](../../CITATION.cff)
