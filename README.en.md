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

## Research and contributions

[Methods](docs/methods.md#en) · [Data specification](docs/data.md#en) · [Research record](RESEARCH.md#en) · [Citation](CITATION.cff)

[Contributing](CONTRIBUTING.md#en) · [Licensing](LICENSING.md#en) · [License](LICENSE) · [AI agent instructions](AGENTS.md)

Related repositories · [wom-research](https://github.com/MOW-Basoon/wom-research) · [wom](https://github.com/MOW-Basoon/wom)

### [02](RESEARCH.md#en) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher proposed the comparative design. The lead session wrote the five language editions and checked the example and links. One supporting session with the same settings checked terminology and units of analysis. These were internal checks. Independent scholarly and translation reviews are pending.

<details>
<summary>Contributions to the previous revision</summary>

### [01](RESEARCH.md#en) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

The lead session set up the repository, implemented the example and ran the checks. One supporting session with the same settings wrote the README in all five languages. Independent scholarly and translation reviews are pending.

</details>
