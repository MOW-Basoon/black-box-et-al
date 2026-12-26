# Black Box et al. · 연구 기록 / Research record

[한국어](#ko) · [English](#en) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="ko"></a>

## 한국어 · 연구 기록

### 02 · 2026-12-26

관측된 인용망과 여러 의미 유사도망을 비교하는 연구 설계를 제시했다. 이웃 평균과의 차이, 회귀 잔차, 논문 쌍별 인용 확률을 구분했다. 합성 예제는 미리 정한 유사도 값을 사용하며 언어 모델을 호출하지 않는다.

[연구 방법](docs/methods.md#ko) · [check.py](examples/minimal/check.py)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

연구자가 비교 설계를 제안했다. 주 세션이 다섯 언어의 문서를 작성하고 예제와 링크를 검사했다. 같은 설정의 보조 세션 1개가 용어와 분석 단위를 대조했다. 자체 점검 단계로, 독립적인 학술 검토와 번역 감수는 아직 이루어지지 않았다.

### 01 · 2026-12-26

합성 입력으로 인용 관계와 유사도 순위를 구분했다. 목록의 완전성, 공동 1위와 잘못된 입력을 검사했다. 실제 논문의 인용 격차는 아직 추정하지 않았다.

[methods.md](docs/methods.md#ko) · [data.md](docs/data.md#ko) · [check.py](examples/minimal/check.py)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

연구자가 주제와 공개 범위를 정했다. 주 세션이 저장소 설정, 설계 문서와 검증을 담당했다. 같은 설정의 보조 세션 한 개가 README의 다섯 언어 초안을 작성했다. 자체 검사만 마쳤으며 독립적인 학술 검토와 번역 감수는 아직 없다. 주 세션이 예제를 구현했다.

[← README](README.md)

<a name="en"></a>

## English · Research record

### 02 · 2026-12-26

This revision describes a design for comparing one observed citation network with several semantic similarity networks. It distinguishes differences from neighborhood means, regression residuals and citation probabilities for ordered pairs of papers. The synthetic example uses preset scores and runs no language model.

[Methods](docs/methods.md#en) · [check.py](examples/minimal/check.py)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher proposed the comparative design. The lead session wrote the five language editions and checked the example and links. One supporting session with the same settings checked terminology and units of analysis. These were internal checks. Independent scholarly and translation reviews are pending.

### 01 · 2026-12-26

A synthetic example distinguishes citation links from similarity rankings. Checks cover list completeness, ties and invalid inputs. No empirical citation gap has been estimated.

[methods.md](docs/methods.md#en) · [data.md](docs/data.md#en) · [check.py](examples/minimal/check.py)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher chose the topic and publication scope. The lead session set up the repository, wrote the design documentation and ran the checks. One supporting session with the same settings drafted the README in five languages. Only internal checks have been completed. Independent scholarly and translation reviews are pending. The lead session implemented the example.

[← README](README.en.md)

<a name="ja"></a>

## 日本語 · 研究記録

### 02 · 2026-12-26

観測された引用ネットワークと複数の意味的類似度ネットワークを比較する研究設計を示した。近傍の平均被引用回数との差、回帰残差、論文の順序対ごとの引用確率をそれぞれ定義した。合成データの例では、あらかじめ設定した類似度を用い、言語モデルは実行しない。

[研究方法](docs/methods.md#ja) · [check.py](examples/minimal/check.py)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

研究者が比較設計を提案した。主セッションが5言語の文書を作成し、例とリンクを検証した。同じ設定の補助セッション1件が用語と分析単位を照合した。内部点検の段階であり、独立した学術的検証と翻訳の監修はまだ行われていない。

### 01 · 2026-12-26

合成データで引用関係と類似度順位を区別した。一覧の完全性、同順位、不正な入力を検証した。実際の論文の被引用回数の差はまだ推定していない。

[methods.md](docs/methods.md#ja) · [data.md](docs/data.md#ja) · [check.py](examples/minimal/check.py)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

研究者が主題と公開範囲を決めた。主セッションがリポジトリの設定、設計文書の作成、検証を担当し、同じ設定の補助セッション一つが5言語のREADMEの草稿を作成した。内部点検を実施した。独立した学術的検証と翻訳監修はまだ行われていない。 主セッションが例を実装した。

[← README](README.ja.md)

<a name="es"></a>

## Español · Registro de investigación

### 02 · 2026-12-26

Esta versión presenta un diseño para comparar una red de citas observadas con varias redes de similitud semántica. Distingue las diferencias respecto de la media de los vecinos, los residuos de la regresión y las probabilidades de citación para pares ordenados de artículos. El ejemplo sintético usa valores de similitud predefinidos y no ejecuta ningún modelo de lenguaje.

[Métodos](docs/methods.md#es) · [check.py](examples/minimal/check.py)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

La persona responsable de la investigación propuso el diseño comparativo. La sesión principal redactó las cinco versiones lingüísticas y verificó el ejemplo y los enlaces. Una sesión auxiliar con la misma configuración cotejó la terminología y las unidades de análisis. Las comprobaciones fueron internas. Quedan pendientes la revisión académica independiente y la revisión de las traducciones.

### 01 · 2026-12-26

El ejemplo sintético distingue las citas de la clasificación por similitud. Se comprobaron la integridad de la lista, los empates y las entradas no válidas. Aún no se ha estimado la diferencia de citas con datos empíricos.

[methods.md](docs/methods.md#es) · [data.md](docs/data.md#es) · [check.py](examples/minimal/check.py)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

La persona responsable de la investigación eligió el tema y el alcance de la publicación. La sesión principal configuró el repositorio, redactó la documentación de diseño y realizó las comprobaciones. Una sesión auxiliar con la misma configuración redactó el borrador del README en cinco idiomas. Solo se realizaron comprobaciones internas. Quedan pendientes la revisión académica independiente y la revisión de las traducciones. La sesión principal implementó el ejemplo.

[← README](README.es.md)

<a name="pt-br"></a>

## Português (Brasil) · Registro de pesquisa

### 02 · 2026-12-26

Esta versão apresenta um desenho de pesquisa para comparar uma rede de citações observadas com várias redes de similaridade semântica. Distingue as diferenças em relação à média dos vizinhos, os resíduos da regressão e as probabilidades de citação para pares ordenados de artigos. O exemplo sintético usa valores de similaridade predefinidos e não executa modelos de linguagem.

[Métodos](docs/methods.md#pt-br) · [check.py](examples/minimal/check.py)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

A pessoa responsável pela pesquisa propôs o desenho comparativo. A sessão principal redigiu as versões nos cinco idiomas e verificou o exemplo e os links. Uma sessão auxiliar com a mesma configuração conferiu a terminologia e as unidades de análise. As verificações foram internas. A revisão acadêmica independente e a revisão das traduções estão pendentes.

### 01 · 2026-12-26

O exemplo sintético distingue os vínculos de citação da ordenação por similaridade. Foram verificados a completude da lista, os empates e os dados inválidos. Ainda não se estimou a diferença nas citações com dados empíricos.

[methods.md](docs/methods.md#pt-br) · [data.md](docs/data.md#pt-br) · [check.py](examples/minimal/check.py)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

A pessoa responsável pela pesquisa escolheu o tema e o escopo da publicação. A sessão principal configurou o repositório, redigiu a documentação do projeto e fez as verificações. Uma sessão auxiliar com a mesma configuração elaborou o README em cinco idiomas. Houve apenas verificações internas. A revisão acadêmica independente e a revisão das traduções estão pendentes. A sessão principal implementou o exemplo.

[← README](README.pt-BR.md)
