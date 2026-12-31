# Black Box et al.

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Several papers reach the same conclusion. Which sources do they share? What independent evidence, if any, does each add?**

Black Box et al. is a project in the sociology of knowledge. We connect papers in a citation network when one cites the other and in a semantic network when their content is similar. Two papers that ask similar questions can be close in a semantic network even if neither cites the other.

Which papers look similar when we compare their full texts? What changes when we compare just their research questions? We use language models to identify each paper’s research question, theory, method and conclusion. For the same set of papers, we build a semantic network for each of these four elements and one for the full texts, then compare each network with the citation network. We are designing a third layer, the citation function network, to show which part of an earlier study a paper draws on and how.

This repository contains the research design and synthetic examples. Empirical results have not been released.

[Full index](INDEX.md) · [documents.tsv](documents.tsv)

> Let’s not be afraid of black boxes. Let’s build a tower out of them.

Two papers may ask the same question and pursue an answer by entirely different methods. In a semantic network built around research questions, the papers might be close neighbors. In one built around methods, they might lie far apart. Even when models read the same passages, they can differ on which papers are nearest neighbors.

We overlay these networks, one layer at a time. What do two papers that keep turning up as neighbors across layers have in common? If they come close in just one layer, what did that layer pick up?

<a id="metasociology-research-programme--34"></a>

## Metasociology · Third line of research

[Metasociology](https://github.com/Metasociology) · [The wom problem](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.md) · [Four topics in wom-research](https://github.com/Metasociology/wom-research/blob/main/INDEX.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.md) · [wom](https://github.com/Metasociology/wom/blob/main/README.md) · **Black Box et al.** · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.md)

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
- [Same error, different neighbors](examples/mean-and-rank/README.md)
- [Removing a pair and removing a sentence answer different questions](examples/shared-sentence/README.md)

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
