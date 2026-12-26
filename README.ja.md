# Black Box et al.

[한국어](README.md) · [English](README.en.md) · **日本語** · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

同じ時期に発表された論文について、被引用回数の集計期間を同じ長さにそろえると、内容が類似した論文の間で被引用回数にどの程度の差があるか。

Black Box et al. は、論文間の引用関係と意味的類似度を比較する独立した研究プロジェクトである。現在、研究方法とオープンソースの分析ツールを設計している。実証分析の結果はまだ公表していない。

## 合成データで確認する引用関係

リポジトリのルートで Python 3.10 以降を使って次のコマンドを実行する。標準ライブラリのみを使用する。

```sh
python -B examples/minimal/check.py
```

論文 A の参考文献リストが完全な場合、掲載されているのは B のみである。この例では、A との意味的類似度を B では 0.61、C では 0.89 と設定した。

- 引用の向きは `A → B` であり、B は A から 1 回引用される。
- 類似度が最も高いのは C である。参考文献リストが不完全な場合、A が C を引用したかどうかは未確定とする。

引用の事実だけでは、引用した側が相手の主張に同意したとは判断できない。類似度による順位と引用関係のずれだけから、差別の有無や因果関係を推論することもできない。

## 研究資料と参加方法

[研究方法](docs/methods.md#ja) · [データ仕様](docs/data.md#ja) · [研究記録](RESEARCH.md#ja) · [引用情報](CITATION.cff)

[貢献の手順](CONTRIBUTING.md#ja) · [利用条件](LICENSING.md#ja) · [ライセンス](LICENSE) · [AI エージェント向けの指針](AGENTS.md)

関連リポジトリ · [wom-research](https://github.com/MOW-Basoon/wom-research) · [wom](https://github.com/MOW-Basoon/wom)

### [01](RESEARCH.md#ja) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

主セッションがリポジトリの設定、例の実装と検証を担当した。同じ設定の補助セッション 1 件が 5 言語の README を執筆した。独立した学術的な査読と翻訳の監修はまだ行われていない。
