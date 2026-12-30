# Black Box et al.

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Black Box et al. is a sociology of knowledge project. It compares citation links with several semantic networks over the same papers. The study contrasts full-text similarity with similarity based on questions, theories, methods and conclusions identified by language models. We are designing a third layer, the citation function network, to record which parts of earlier work a paper engages with and how.

This repository contains the research design and synthetic examples. Empirical results have not been released.

[Full index](INDEX.en.md) · [documents.tsv](documents.tsv)

## Metasociology research programme · 3/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.en.md) · Implement measurement rules from social science papers in several languages and identify when the same inputs yield different results.
2. [wom](https://github.com/Metasociology/wom/blob/main/README.en.md) · Design a language that records assumptions behind measurement and inference alongside conclusions and evidence so that the reasoning can be checked again.
3. **Black Box et al.** · Compare citation links with semantic similarity between papers and examine which interpretations the context of a citation supports.
4. [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.en.md) · Study how psychological and social conditions interact to shape the ways people speak and write.

[Connections between studies and scope of editorial review](RESEARCH.md#en)

## Example

Paper A cites B (`A → B`). The example assigns similarity scores of 0.61 to B and 0.89 to C relative to A.

Run from the repository root with Python 3.12.

```sh
python -B examples/minimal/check.py
```

C is the nearest neighbor of A in both cases. With a complete reference list, the citation from A to C is absent (`absent`). With a partial list, its status is unknown (`unknown`).

A citation alone does not establish agreement. A difference between similarity and citation patterns cannot explain why a paper was omitted.

[Python](examples/minimal/check.py) · [input.json](examples/minimal/input.json)

## Research

[Citation Function Network · Design proposal](docs/methods.md#en) — If paper A uses B’s method but disputes B’s conclusion, in what respect are they close?

<details>
<summary>Contributions and review of this proposal</summary>

OpenAI Codex `gpt-6.3-astra` contributions cover design advice and release scope (`ultra`), source comparison, drafting, five language editions and self-checks (`high`), and responsibility for coordination and version control (`medium`). The adviser was not an independent reviewer. A separate reviewer using the same model (`ultra`) is responsible for checking counterexamples in advance, comparing primary sources and reviewing the frozen text. Neither a human nor Claude reviewed this edition.

</details>

- [Methods](docs/methods.md#en)
- [Data specification](docs/data.md#en)
- [Same error, different neighbors](examples/mean-and-rank/README.en.md)
- [Removing a pair and removing a sentence answer different questions](examples/shared-sentence/README.en.md)

## Credits and contributions

[Research record and AI contributions](RESEARCH.md#en) · [Citation](CITATION.cff) · [Contributing](CONTRIBUTING.md#en) · [Licensing](LICENSING.md#en) · [LICENSE](LICENSE) · [Agent instructions](AGENTS.md)

<details>
<summary>Examples and checks</summary>

```sh
python -B examples/mean-and-rank/check.py
python -B examples/shared-sentence/check.py
```

Run all examples

```sh
python -B tools/check_public.py
```

</details>

<details>
<summary>AI contributions to prior work</summary>

[AI contributions to prior work](RESEARCH.md#en) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Implemented the checks, wrote the instructions in five languages and ran self-checks. A separate AI reviewer using the same tool, model and reasoning effort applied the changes to the published revision and checked example reproduction, error detection, tables and links in all five editions, and workflow configuration locally. At review time, execution on GitHub was unverified. There was no human scholarly or translation review.

[README and index](RESEARCH.md#en) · OpenAI Codex `gpt-6.3-astra` (`high`) · No independent review

The researcher chose to move this repository to Metasociology. OpenAI Codex `gpt-6.3-astra` (`ultra`) handled the transfer, link and citation updates, edits in five languages and self-checks. A supporting session with the same settings inspected the links before the move. Research results are unchanged.

</details>
