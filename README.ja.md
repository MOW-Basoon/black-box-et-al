# Black Box et al.

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

同じ論文集合について、引用ネットワークと複数の意味的類似度ネットワークを比較する知識社会学の研究である。論文全文に基づく類似度と、言語モデルで区分した研究課題・理論・方法・結論ごとの類似度を比較する。第三の層として、先行研究のどの部分をどう扱うかを記録する引用機能ネットワークを設計している。

研究計画と合成データによる例を公開している。実証分析の結果は未公開である。

[一覧](INDEX.ja.md) · [documents.tsv](documents.tsv)

## Metasociology 研究プログラム · 3/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.ja.md) · 社会科学の論文にある測定規則を複数の言語で実装し、同じ入力から異なる結果が生じる条件を調べる。
2. [wom](https://github.com/Metasociology/wom/blob/main/README.ja.md) · 判断を再検討できるように、測定と推論の前提を結論や根拠とともに記録する言語を設計する。
3. **Black Box et al.** · 論文間の引用関係と意味の類似性を比較し、引用の文脈からどのような解釈が裏づけられるかを調べる。
4. [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.ja.md) · 人の話し方や書き方を形づくる心理的・社会的条件と、その相互作用を研究する。

[研究間の関係と編集・照合の範囲](RESEARCH.md#ja)

## 実行例

論文AはBを引用している (`A → B`)。例では、Aとの類似度をBは0.61、Cは0.89と設定する。

リポジトリのルートで Python 3.12 を使って実行する。

```sh
python -B examples/minimal/check.py
```

いずれの場合もAに最も近い論文はCである。参考文献リストが完全なら、AからCへの引用はないと判定できる（`absent`）。一部しか得られない場合は不明とする（`unknown`）。

引用だけでは著者の賛否は分からない。類似度の順位と引用関係のずれだけから、引用されなかった理由も特定できない。

[Python](examples/minimal/check.py) · [input.json](examples/minimal/input.json)

## 研究資料

[引用機能ネットワーク · 設計案](docs/methods.md#ja) — 論文AがBの方法を用いながらBの結論に反論するとき、両論文はどの点で近いのか。

<details>
<summary>設計案への貢献と検証範囲</summary>

OpenAI Codex `gpt-6.3-astra` の分担は、設計への助言と公開範囲の確認（`ultra`）、原典の照合・執筆・5言語版の作成と自己点検（`high`）、調整と版管理の担当（`medium`）である。助言者は独立した査読者ではない。同じモデルを使う別の検証担当（`ultra`）が反例の事前点検、原典との照合、固定した文面の確認を担う。本版では人による監修もClaudeによる検証も行っていない。

</details>

- [研究方法](docs/methods.md#ja)
- [データ仕様](docs/data.md#ja)
- [同じ推定誤差でも最近傍の論文は変わる](examples/mean-and-rank/README.ja.md)
- [文の組を除く場合と文そのものを除く場合](examples/shared-sentence/README.ja.md)

## 記録と貢献

[研究記録とAIの貢献](RESEARCH.md#ja) · [引用方法](CITATION.cff) · [貢献方法](CONTRIBUTING.md#ja) · [利用条件](LICENSING.md#ja) · [LICENSE](LICENSE) · [AIエージェント向け手引き](AGENTS.md)

<details>
<summary>実行例と検証</summary>

```sh
python -B examples/mean-and-rank/check.py
python -B examples/shared-sentence/check.py
```

全例の実行

```sh
python -B tools/check_public.py
```

</details>

<details>
<summary>既存研究へのAIの貢献</summary>

[既存研究へのAIの貢献](RESEARCH.md#ja) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — 検査コードと 5 言語の説明を作成し、自己点検を行った。同じツール、モデル、推論レベルを用いた別の AI 検証担当が、公開版に変更を適用し、例の再現、エラー検出、5 言語版の表とリンク、ワークフローの設定をローカル環境で確認した。検証時点では GitHub 上での実行は未確認だった。人による学術面の査読や翻訳の監修は受けていない。

[トップページと索引](RESEARCH.md#ja) · OpenAI Codex `gpt-6.3-astra` (`high`) · 独立検証なし

研究者の決定により、リポジトリを Metasociology に移管した。OpenAI Codex `gpt-6.3-astra`（`ultra`）が移管、リンクと引用情報の更新、5言語版の編集、自己点検を担当した。同じ設定の補助セッションが移管前のリンクを調べた。研究結果に変更はない。

</details>
