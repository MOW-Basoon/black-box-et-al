# Black Box et al.

[한국어](README.md) · **English** · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Among articles published in the same period and observed over equally long citation windows, how much do citation counts vary across articles with similar content?

Black Box et al. is an independent research project comparing citation links with semantic similarity between articles. The study and its open-source analysis tools are at the design stage. No empirical findings have been published.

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

### [01](RESEARCH.md#en) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

The lead session set up the repository, implemented the example and ran the checks. One supporting session with the same settings wrote the README in all five languages. Independent scholarly and translation reviews are pending.
