# Black Box et al.

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**複数の論文が同じ結論に達した。共通して引用した資料は何か。それぞれが独自に得た証拠もあるのだろうか。**

Black Box et al. は、論文どうしの関係を調べる知識社会学の研究プロジェクトだ。一方が他方を引用している論文を結ぶと引用ネットワークができる。内容の似た論文を結ぶと意味ネットワークができる。互いに引用していない論文でも、似た問いを立てていれば、意味ネットワークでは近くに位置することがある。

全文を比べたときと研究上の問いだけを比べたときで、似ている論文の組み合わせはどう変わるだろうか。設計案では、同じ論文群を対象に、言語モデルを使って研究上の問い、理論、方法、結論の四つの要素を抽出する。要素ごとに作った意味ネットワークと全文に基づく意味ネットワークを、それぞれ引用ネットワークと照らし合わせる。第三の層として、各論文が先行研究のどの部分をどう用いたかを示す引用機能ネットワークを設計している。

研究計画と合成データによる例を公開している。実証分析の結果は未公開である。

[一覧](INDEX.ja.md) · [documents.tsv](documents.tsv)

**ブラックボックスを恐れず、ブラックボックスを積み上げて塔を築こう。**

同じ問いを立てた二つの論文が、まったく違う方法で答えを求めることがある。研究の問いをもとに描いた意味ネットワークでは近くに位置する二つの論文が、研究方法をもとに描いた意味ネットワークでは遠く離れているかもしれない。同じ箇所を読ませても、モデルが変われば、どの論文が隣に来るかも変わりうる。

こうして得た意味ネットワークを一つずつ重ねてみる。いくつものネットワークで繰り返し隣り合う二つの論文には、何が共通しているのだろうか。一つのネットワークでだけ近づいたとすれば、そこでは何を読み取ったのだろうか。

<a id="metasociology-研究プログラム--34"></a>

## Metasociologyの第三の柱

wom で結論を支える仮定を問い、ここでは後続の論文がその結論をどう引用したかを問う。たとえば「処罰によって過ちが減った」という結論を論拠にしたのか、繰り返しただけなのか、それとも反論したのか。引用機能ネットワークは、こうした違いを記録するための設計案だ。証拠が互いに独立しているかを判断するには、各論文が使った元データも照合する必要がある。公開中の設計案には、その手順はまだない。

複数の論文が同じ結論を引用し、それらの論文を根拠に処罰が重くなったとしよう。その後も人々は以前と同じように自分の過ちを認めるだろうか。この問いが、研究の第四の柱である Words & Conditions につながる。

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ja.md) · [wom問題](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ja.md) · [wom-researchの研究テーマ](https://github.com/Metasociology/wom-research/blob/main/INDEX.ja.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.ja.md) · [wom](https://github.com/Metasociology/wom/blob/main/README.ja.md) · **Black Box et al.** · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.ja.md)

[編集・検討の記録](RESEARCH.md#ja)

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
<summary>設計案の公開時の貢献と検証範囲</summary>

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

[初版のトップページと索引](RESEARCH.md#ja) · OpenAI Codex `gpt-6.3-astra` (`high`) · 独立検証なし

研究者の決定により、リポジトリを Metasociology に移管した。OpenAI Codex `gpt-6.3-astra`（`ultra`）が移管、リンクと引用情報の更新、5言語版の編集、自己点検を担当した。同じ設定の補助セッションが移管前のリンクを調べた。研究結果に変更はない。

</details>
