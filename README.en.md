# Black Box et al.

[한국어](README.md) · **English** · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

When several earlier studies ask the same question as a new paper, is that paper more likely to cite the ones that reach similar conclusions?

Black Box et al. is an independent project in the sociology of knowledge. We compare the observed citation network for a set of papers with several networks of semantic similarity over those same papers. One approach represents the full text of each paper as a single vector. Another uses a large language model (LLM) to identify the research question, theory, methods and conclusions, then embeds each component separately.

Even when we cannot fully explain why a model places two papers close together, we can test which relationships persist across models and which change with the input. These contrasts give the sociological imagination a place to start. When papers with similar content receive different numbers of citations, for instance, how can we distinguish differences in access to the papers from differences in how disciplines cite prior work?

**Public materials** · The repository contains the [research design](docs/methods.md#en) and a synthetic example. We have not published empirical findings.

## Citation links in a synthetic example

Run the following command from the repository root with Python 3.10 or later. It uses only the standard library.

```sh
python -B examples/minimal/check.py
```

Article A’s complete reference list contains only B. The example assigns semantic similarity scores of 0.61 to the pair A–B and 0.89 to A–C.

- The citation points from A to B (`A → B`). B receives one citation from A.
- C ranks first by similarity. If the reference list is incomplete, whether A cites C remains unknown.

A citation alone does not establish agreement with a claim. A discrepancy between similarity rank and citation links is insufficient to infer discrimination or causation.

## Same error, different neighbors

Can the nearest neighbor change while mean similarity stays the same? [Two counterexamples with calculations](examples/mean-and-rank/README.en.md) separate citation estimation error from neighbor rankings.

```sh
python -B examples/mean-and-rank/check.py
```

## What happens when one sentence serves two roles?

When a sentence describes both the research question and the data, compare removing one self-pair with removing the sentence from both lists. [04 · Removing a pair and removing a sentence answer different questions](examples/shared-sentence/README.en.md)

```sh
python -B examples/shared-sentence/check.py
```

## Research and contributions

[Methods](docs/methods.md#en) · [Data specification](docs/data.md#en) · [Research record](RESEARCH.md#en) · [Citation](CITATION.cff)

[Contributing](CONTRIBUTING.md#en) · [Licensing](LICENSING.md#en) · [License](LICENSE) · [AI agent instructions](AGENTS.md)

Related repositories · [wom-research](https://github.com/MOW-Basoon/wom-research) · [wom](https://github.com/MOW-Basoon/wom)

### Check the published examples and documentation

Run `python -B tools/check_public.py` from the repository root to reproduce the three synthetic examples and check tables and local links in all five languages.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Implemented the checks, wrote the instructions in five languages and ran self-checks. A separate AI reviewer using the same tool, model and reasoning effort applied the changes to the published revision and checked example reproduction, error detection, tables and links in all five editions, and workflow configuration locally. At review time, execution on GitHub was unverified. There was no human scholarly or translation review.

### [04](RESEARCH.md#en) · Sources and review

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Calculation, example code, five language editions and self-checks. A separate conversation with the same settings checked the underlying analysis.

Anthropic Claude Code · `claude-opus-5-6` · `high` — Reviewed the underlying analysis. Neither review assessed this example or its translations for publication. There was no human scholarly or translation review.

### [03](RESEARCH.md#en) · Contributions and scope of review

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` conducted the analysis, implemented the methods, wrote the synthetic examples and documentation in five languages, and ran internal checks. OpenAI Codex · `gpt-6.3-astra` · `ultra` is responsible for coordinating the release scope and integration checks.

The same AI reviewer, Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`, reviewed the underlying analysis and then its revision. The subsequent changes, new synthetic code, translations and release package received internal checks only. No human scholarly or translation review has taken place.

<details>
<summary>Contributions to earlier revisions</summary>

### [02](RESEARCH.md#en) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher proposed the comparative design. The lead session wrote the five language editions and checked the example and links. One supporting session with the same settings checked terminology and units of analysis. These were internal checks. Independent scholarly and translation reviews are pending.

### [01](RESEARCH.md#en) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

The lead session set up the repository, implemented the example and ran the checks. One supporting session with the same settings wrote the README in all five languages. Independent scholarly and translation reviews are pending.

</details>
