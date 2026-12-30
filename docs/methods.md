# Black Box et al. · Methods / 연구 방법

[English](#en) · [한국어](#ko) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="en"></a>

## English · Methods

### Citation Function Network

**If paper A uses B’s method but disputes B’s conclusion, in what respect are they close?**

**Proposed design · hypothetical example.** A introduces B and C together, applies B’s procedure in the methods section, then challenges the claim that B’s conclusion extends to another population. A → B is one directed pair with three passages targeting B. The second passage documents use of B’s procedure. The first alone cannot establish use of both procedures.

This design compares passage functions across semantic networks. Annotation and empirical analysis are pending.

#### What to record

We read the same set of versions through three layers. The **citation network** records observed A → B links. **Semantic networks** record similarity and rank for inputs such as title and abstract, body text, research question, methods or results. The third layer, the **citation function network**, records which part of B is addressed and how. The layers have no hierarchy. They reuse text and links, so their agreement cannot count as independent evidence.

- **One row per passage and cited work.** Record both work and version identifiers, reference entry, section, paragraph and sentence span, marker position, group and occurrence IDs, evidence, confidence, annotator and coding version. Split grouped citations by target. Leave functions of uncertain attribution unknown. Retain a reference-only link with context unverified. Never invent a passage.
- Link each **object, function and stance** to evidence. Objects include claims, methods, data and findings. Functions include background, use, comparison, building on prior work, deepening and extension. Stances include support, reservation and disagreement. Allow multiple values and unknowns on each axis. Specify what was retained, which mechanism or condition was explored further, or which proposition was challenged on what grounds. Critical uptake requires identifying both the retained element and the part criticized or revised. Mere mention or criticism elsewhere is insufficient.
- Record **authorship** separately. Document identity evidence and coverage, distinguishing verified overlap, none within the checked scope and unresolved identity. Define self-citation in advance and compare inclusion with exclusion. Neither similar names nor shared authors establish stance.

#### What previous work establishes

1. [CiTO](https://sparontologies.github.io/cito/current/cito.html) expresses method use, extension, disagreement and author self-citation. Its vocabulary alone cannot assign a passage to a target. [SciCite (Cohan et al., 2019, §3.2)](https://aclanthology.org/N19-1361/) classifies sentences as background, method or result comparison. [MultiCite (Lauscher et al., 2022, §§5–7)](https://aclanthology.org/2022.naacl-main.137/) covers multiple sentences, multiple labels, repeated mentions and evidence-based questions about paper pairs.
2. [Jurgens et al. (2018, Table 1)](https://aclanthology.org/Q18-1028/) distinguished six functions and released [a citation network with predicted functions](https://jurgens.people.si.umich.edu/citation-function/). [Phan & Jung (2026)](https://doi.org/10.1007/s10791-026-09995-x) incorporated predicted functions into direct citation, bibliographic coupling and co-citation and evaluated textual coherence within clusters. Both network construction by function and coherence assessment have precedents.
3. [Bascur et al. (2024, §3.1)](https://arxiv.org/pdf/2406.06454) compared clusters on the same corpus using extended direct citation and BM25 similarity of noun phrases from titles and abstracts, evaluating topic representation with MeSH. Similar patterns across topic categories cannot establish method use in a particular passage.

#### Open question and test

**Hypothesis.** The improvement in B’s rank from the body-text network to the methods network is greater for actual use than for background mention alone. A rebuttal may share the question while disputing the conclusion. Check who or what acts on which object and whether the claim is negated. High similarity cannot establish agreement.

The units and aggregation rules below are proposals. Keep both records when use of a method coexists with criticism of a conclusion. If A uses B’s method but only compares it with C in the same passage, keep those functions distinct. Apply the same coding rules to every work cited by A, with B standing for each target in turn.

1. Fix the observation window and citation network. For each A, fix eligible versions published before the cutoff and rank B among the same candidates. Rank 1 is closest. Average tied ranks. Subtract method rank from body rank so a positive value favors methods. With fewer than two candidates or a missing representation, withhold the contrast and report reasons and denominators. Publication does not establish access.
2. Before seeing ranks or citation counts, annotators independently read enough surrounding sentences to assign labels. Report agreement, disagreements and unknown rates separately for span, object, function and stance. Require an identifiable step performed by A for use. If B’s text is unavailable, distinguish A’s account from verified correspondence. Do not infer private motives or actual influence.
3. Count each pair with documented use once in the use group. Require complete context and exclusively introductory mentions for the background group. Report other pairs separately. Within each A with both groups, subtract the background mean rank improvement from the use mean. Weight each A equally. Count passages, unique directed pairs and distinct citing papers separately. Repeated mentions are dependent. Citation choice among candidates including uncited works is a separate question. Unknown function does not imply no citation.
4. Hold labels fixed. Recompute only A’s semantic representation with the original text, markers masked and the full citation context masked. Check whether masking also removes method names, relations or negation. Separate direct text from evidence-based readings. Keep ranks by tokenizer, segmentation, model version, exposure to citation training and run. Identical deterministic reruns check reproducibility. Withhold a general interpretation if the contrast is nonpositive or disappears after masking or excluding pairs with shared authors. Compare fields, periods, languages and missing context.

For each function and network, also report the share of unique cited pairs with B in the top k. Fix k in advance, include all ties at the boundary and separate automatic inclusion when there are at most k candidates. Denominators can overlap across functions.

[CiTO · terms](https://www.sparontologies.net/ontologies/cito) — `usesMethodIn`, `extends`, `disagreesWith`, `AuthorSelfCitation`.

[Research record and contributions](../RESEARCH.md#en) · OpenAI Codex `gpt-6.3-astra` contributions cover design advice and release scope (`ultra`), source comparison, drafting, five language editions and self-checks (`high`), and responsibility for coordination and version control (`medium`). The adviser was not an independent reviewer. A separate reviewer using the same model (`ultra`) is responsible for checking counterexamples in advance, comparing primary sources and reviewing the frozen text. Neither a human nor Claude reviewed this edition.

### One citation network, several semantic similarity networks

Hold the observed citations fixed for the same set of papers and vary what counts as similarity. Suppose A shares a research question with an earlier paper B and a method with an earlier paper C. If A cites only B, the link follows the shared question. Across many such cases, we can ask whether citations across disciplinary boundaries are more closely associated with shared questions or shared methods.

### Three comparisons

| Research question | Unit | Comparison |
|---|---|---|
| How much do citation counts vary among papers with similar content? | Paper | Subtract the mean citation count of a paper’s semantic neighbors, excluding the paper itself, from its own count. |
| How much of the difference remains after accounting for publication date, field and other factors? | Paper | For example, use each paper’s mean similarity to its neighbors, publication date and field to predict its citation count. The regression residual is the observed value minus the predicted value on the same scale. |
| Which of the works available to cite at the time received a citation? | Ordered pair of papers | Define the eligible works at the time of citation and estimate how the probability that A cites B varies with each measure of similarity. |

### Measurement and interpretation

Compare abstracts, full texts and individual components extracted by a large language model. Check each extraction against the source and mark unverifiable components as unknown. Record model and tokenizer versions, chunk boundaries, aggregation, similarity measures and rules for selecting neighbors. Test whether the same papers remain neighbors after masking reference lists and in-text citation markers.

Models can agree because they share biases in their training data. When results diverge, first check for extraction errors and missing records. A regression residual measures what the model leaves unexplained. To interpret citation gaps across fields, for example, examine which papers authors could find and read at the time. Present-day open access does not establish past availability.

### Comparison criteria and limitations

Comparing citation counts requires a publication cohort, field, citation window and eligible set of papers. Record directed links from citing to cited work separately from semantic similarity. Selecting the top k neighbors can yield asymmetric neighborhoods even when similarity is symmetric.

Specify abstract or full text, language, model revision, use of citation links in training and treatment of ties. Models trained on citations may reproduce relationships supplied during training. Test whether differences persist across these choices. Differences in citation counts alone cannot establish research quality or discrimination.

[SPECTER2](https://github.com/allenai/SPECTER2/blob/fac1cb0940fe7bd3c0db00973f6889ca0b481b63/README.md) · [Ciotti et al.](https://arxiv.org/abs/1511.07643) · [02](../RESEARCH.md#en)

[← README](../README.md)

<a name="ko"></a>

## 한국어 · 연구 방법

### 인용 기능망 (Citation Function Network)

**논문 A가 B의 방법을 쓰면서 B의 결론은 반박한다면, 두 논문은 어떤 점에서 가까울까?**

**설계안 · 예시는 가상이다.** A가 서론에서 B와 C를 함께 소개하고, 방법 절에서 B의 절차를 실제로 적용하며, 논의에서 B의 결론이 다른 집단에도 성립한다는 주장을 반박한다고 하자. A에서 B로 향하는 인용은 한 쌍이고 B를 지목한 대목은 세 곳이다. B의 절차를 썼다는 근거는 두 번째 대목에 있다. 첫 대목만으로 B와 C의 절차를 모두 썼다고 판정하면 안 된다.

한 대목의 기능을 여러 의미망에서 비교하려는 설계다. 분류와 실증 분석은 아직 수행하지 않았다.

#### 무엇을 기록할까

같은 판본 집합을 세 관점에서 읽는다. **인용망**은 관측된 A → B를, **여러 의미망**은 제목·초록, 본문, 연구 질문, 방법, 결과 등에서 구한 유사도와 순위를, 세 번째 층인 **인용 기능망**은 A가 B의 무엇을 어떻게 다루는지를 기록한다. 세 층의 순서는 우열을 뜻하지 않는다. 같은 글과 링크를 재사용하므로 서로 독립된 증거로 합산하지 않는다.

- **한 행은 인용 대목 × 피인용 대상이다.** 인용·피인용 판본과 문헌 식별자, 참고문헌 항목, 절·문단·문장 범위, 표지 위치, 묶음과 반복 번호, 판정 근거와 신뢰도, 판정자와 규칙 판본을 남긴다. 한 묶음은 대상별로 나눈다. 어느 대상에 해당하는지 불분명한 기능은 미상으로 둔다. 참고문헌에만 있는 연결은 인용망에 남기고 문맥 미확인으로 표시한다. 대목을 지어내지 않는다.
- **대상·기능·입장**을 근거별로 연결한다. 대상은 주장·방법·자료·결과 등, 기능은 배경 소개·사용·비교·계승·심화·확장 등, 입장은 지지·유보·반대 등이다. 각각 복수와 미상을 허용한다. 계승에는 무엇을 이어받았는지, 심화에는 어떤 기제나 조건을 더 살폈는지, 반박에는 어느 명제와 어떤 반대 근거가 있는지 요구한다. 비판적 계승은 유지한 부분과 비판·수정한 부분을 모두 짚을 수 있을 때만 부여한다. 단순 언급이나 다른 대목의 비판만으로는 부족하다.
- **저자 관계**는 별도로 기록한다. 식별 근거와 확인 범위를 남기고 공통 저자 확인, 확인 범위에서 겹침 없음, 식별 불충분을 나눈다. 자기인용의 기준을 미리 정해 포함·제외를 비교한다. 동명이인 가능성이나 공통 저자 여부로 입장을 정하지 않는다.

#### 선행연구가 이미 보여 준 것

1. [CiTO](https://sparontologies.github.io/cito/current/cito.html)는 방법 사용, 확장, 이견과 저자 자기인용을 표현한다. 이 어휘만으로 대목별 귀속이 결정되지는 않는다. [SciCite (Cohan et al., 2019, §3.2)](https://aclanthology.org/N19-1361/)는 문장 단위에서 배경·방법·결과 비교를 분류한다. [MultiCite (Lauscher et al., 2022, §§5–7)](https://aclanthology.org/2022.naacl-main.137/)는 여러 문장과 복수 기능, 반복 언급 및 근거를 동반한 논문 쌍 단위 질문까지 다뤘다.
2. [Jurgens et al. (2018, Table 1)](https://aclanthology.org/Q18-1028/)는 여섯 기능을 구분했고 [기능이 부착된 실제 인용망](https://jurgens.people.si.umich.edu/citation-function/)도 제공했다. 기능은 자동 예측값이다. [Phan & Jung (2026)](https://doi.org/10.1007/s10791-026-09995-x)은 예측 기능을 직접 인용·서지결합·공동인용에 반영하고 군집 내 텍스트 응집성을 평가했다. 기능별 망 구축과 응집성 평가는 이미 선례가 있다.
3. [Bascur et al. (2024, §3.1)](https://arxiv.org/pdf/2406.06454)는 같은 문헌 집합에서 확장 직접 인용과 제목·초록 명사구의 BM25 유사도로 만든 군집을 MeSH 주제로 비교했다. 양쪽에서 잘 표현되는 주제 범주가 비슷해도 특정 대목이 방법을 썼는지는 따로 판정해야 한다.

#### 남은 질문과 판별 방법

**검정할 가설**은 방법을 실제로 쓴 쌍에서 B의 순위가 본문 전체보다 방법망에서 더 높아지는 정도가 소개만 한 쌍보다 크다는 것이다. 반박하는 쌍에서도 질문은 가깝고 결론은 다를 수 있다. 결론의 방향은 주체·대상·부정과 함께 확인한다. 유사도가 높아도 동의를 뜻하지 않는다.

이 검정의 단위와 집계 규칙은 제안이다. 방법 사용과 결론 비판이 함께 관측되면 두 기록을 유지한다. 같은 대목에서 B의 방법을 사용하고 C는 비교만 했다면 기능을 서로 바꾸어 붙이지 않는다. A가 인용한 각 문헌을 차례로 B로 두고 같은 규칙으로 판정한다.

1. 관찰창과 인용망을 고정한다. A별로 기준 시점 이전에 나온 후보와 판본을 정하고 같은 후보에서 B의 순위를 구한다. 각 망에서 1위가 가장 가깝고 동점은 평균 순위다. 본문 순위에서 방법 순위를 뺀 값이 양수면 방법망에서 더 가깝다. 후보가 두 편 미만이거나 한쪽 표현이 없으면 비교에서 보류하고 분모와 이유를 밝힌다. 발행일과 실제 접근 가능성은 구분한다.
2. 판정자는 순위와 피인용 수를 보기 전에 필요한 앞뒤 문장까지 읽고 독립적으로 표시한다. 범위·대상·기능·입장별 일치와 이견, 미상 비율을 따로 보고한다. A가 실제로 적용한 단계가 있어야 사용으로 센다. B 원문을 확인하지 못하면 A의 서술과 실제 일치 여부를 나눈다. 저자의 속마음이나 실제 영향까지 추정하지 않는다.
3. 한 쌍에 사용 근거가 있으면 사용군, 모든 확인 대목이 소개뿐이고 문맥이 완전하면 소개군으로 둔다. 나머지는 따로 보고한다. 두 군이 모두 있는 A별로 사용군의 평균 순위 상승 폭에서 소개군의 평균 상승 폭을 빼고 A마다 같은 비중을 준다. 대목 수, 고유 방향 쌍 수, 고유 인용 논문 수를 구별한다. 반복을 독립 표본으로 세지 않는다. 미인용 후보의 인용 선택은 별도 문제이며 기능 미상을 비인용으로 바꾸지 않는다.
4. 기능 판정은 고정하고 A의 의미 표현만 원문, 인용 표지 가림, 해당 문맥 전체 가림으로 바꾼다. 가림이 핵심 방법명·관계·부정까지 지웠는지 확인한다. 직접 본문과 근거 기반 독해를 나누고 토큰화·분절·모형 판본·인용 학습 여부와 반복별 순위를 보존한다. 같은 설정 재생은 재현 확인이다. 차이가 0 이하이거나 문맥을 가린 뒤 또는 공통 저자가 있는 쌍을 제외한 뒤 사라지면 일반적인 기능 차이라는 해석을 보류한다. 분야·시기·언어와 문맥 누락도 대조한다.

기능별로 고유 인용 쌍 중 B가 상위 k위 안에 드는 비율도 망마다 비교한다. k는 사전에 정하고 경계 동점은 모두 포함한다. 후보가 k편 이하면 자동으로 포함되므로 따로 센다. 복수 기능의 분모는 겹칠 수 있다.

[CiTO · 어휘](https://www.sparontologies.net/ontologies/cito) — `usesMethodIn`, `extends`, `disagreesWith`, `AuthorSelfCitation`.

[연구 기록과 기여](../RESEARCH.md#ko) · OpenAI Codex `gpt-6.3-astra` 기여 범위는 구상 자문과 공개 범위 확인(`ultra`), 원전 대조·설계 문서 작성·다섯 언어 번역 및 자체 검사(`high`), 조율과 버전 관리 담당(`medium`)이다. 자문은 독립 검토에 해당하지 않는다. 같은 모델의 별도 검토자(`ultra`)는 사전 반례 점검, 원전 대조와 고정 문안 검토를 맡는다. 이번 판은 사람 감수와 Claude 검토를 거치지 않았다.

### 하나의 인용망과 여러 의미 유사도망

같은 논문 집합에서 관측된 인용 관계를 고정하고, 무엇을 기준으로 두 논문을 가깝다고 볼지 바꾼다. 예를 들어 논문 A가 선행연구 B와는 연구 질문을, C와는 연구 방법을 공유한다고 하자. A가 B만 인용했다면 인용 관계는 질문의 유사성과 맞아떨어진다. 이런 사례를 모으면 학문 분야의 경계를 넘을 때 질문과 방법 중 어느 쪽의 유사성이 인용과 더 밀접하게 관련되는지 검토할 수 있다.

### 세 가지 비교

| 연구 질문 | 분석 단위 | 비교 방법 |
|---|---|---|
| 내용이 가까운 논문들의 피인용 횟수는 얼마나 다른가? | 논문 | 해당 논문의 피인용 횟수에서 자신을 제외한 의미적 이웃들의 평균 피인용 횟수를 뺀다. |
| 출판 시기와 분야 등을 고려해도 어느 정도 차이가 남는가? | 논문 | 예를 들어 각 논문과 이웃 논문들 사이의 평균 유사도, 출판 시기, 분야로 피인용 횟수를 예측한다. 회귀 잔차는 같은 척도로 나타낸 관측값에서 예측값을 뺀 값이다. |
| 당시 인용할 수 있었던 문헌 중 어느 것이 인용됐는가? | 방향이 있는 논문 쌍 | 인용 당시의 후보 문헌을 정하고, 어떤 유사성 기준에서 A가 B를 인용할 확률이 달라지는지 추정한다. |

### 측정과 해석

초록, 전문, 대규모 언어 모델로 추출한 개별 요소를 각각 사용해 의미망을 만든다. 추출한 내용은 원문과 대조하고 확인할 수 없는 요소는 미상으로 남긴다. 모델과 토크나이저의 판본, 텍스트를 나눈 위치, 조각을 합치는 방식, 유사도 척도와 이웃 선정 규칙을 기록한다. 참고문헌 목록과 본문 인용 표지를 가린 뒤에도 같은 논문들이 이웃으로 남는지 확인한다.

여러 모델이 같은 결과를 내도 학습 자료의 편향을 공유할 수 있다. 결과가 달라지면 추출 오류와 자료 누락을 먼저 점검한다. 회귀 잔차는 모형이 설명하지 못한 차이다. 예를 들어 분야 간 인용 격차를 해석하려면 저자들이 당시 어떤 문헌을 검색하고 열람할 수 있었는지 살펴봐야 한다. 현재의 공개 여부로 과거의 접근 가능성을 판단하지 않는다.

### 비교 조건과 한계

논문별 피인용 횟수를 비교하려면 출판 시기, 분야, 인용 관찰 기간과 후보 문헌의 범위를 먼저 정해야 한다. 인용한 문헌에서 인용된 문헌으로 향하는 관계와 두 문헌의 의미 유사도를 별도로 기록한다. 상위 k개 이웃만 고르면 원래 유사도가 대칭이어도 이웃 관계는 비대칭일 수 있다.

분석 전에 초록과 전문 중 어느 쪽을 쓰는지, 언어, 모델 판본, 학습에 인용 정보를 사용했는지, 동점 처리 기준을 밝힌다. 인용 정보로 학습한 모델의 결과에는 학습에 사용한 관계가 반영될 수 있다. 비교 조건을 바꿔도 차이가 유지되는지 점검한다. 피인용 횟수의 차이만으로 연구의 질이나 차별을 판정할 수 없다.

[SPECTER2](https://github.com/allenai/SPECTER2/blob/fac1cb0940fe7bd3c0db00973f6889ca0b481b63/README.md) · [Ciotti et al.](https://arxiv.org/abs/1511.07643) · [02](../RESEARCH.md#ko)

[← README](../README.ko.md)

<a name="ja"></a>

## 日本語 · 研究方法

### 引用機能ネットワーク (Citation Function Network)

**論文AがBの方法を用いながらBの結論に反論するとき、両論文はどの点で近いのか。**

**設計案・架空の例。** Aが序論でBとCをまとめて紹介し、方法の節でBの手順を適用し、考察でBの結論が別の集団にも当てはまるという主張に反論したとする。A → Bは一つの有向ペアで、Bへの言及は三か所ある。Bの手順を使った根拠は二番目の箇所にある。最初の箇所だけで両方の手順を使ったとは判断できない。

引用箇所の機能を複数の意味ネットワークで比較する設計である。分類と実証分析は未実施である。

#### 記録する内容

同じ版の集合を三つの層から調べる。**引用ネットワーク**は観測されたA → Bを、**複数の意味ネットワーク**は表題と抄録、本文、研究上の問い、方法、結果などに基づく類似度と順位を、第3の層である**引用機能ネットワーク**はAがBの何をどう扱うかを記録する。層に上下関係はない。同じ文章やリンクを再利用するため、一致を独立した証拠として合算しない。

- **引用箇所と被引用文献の組を一行とする。** 両文献と版の識別子、参考文献項目、節・段落・文の範囲、引用標識の位置、併記と反復の識別子、根拠、確信度、判定者、判定規則の版を残す。併記は文献別に分ける。帰属できない機能は不明とする。参考文献一覧だけで確認したリンクは文脈未確認として残し、箇所を推定で補わない。
- 根拠ごとに**対象・機能・立場**を結び付ける。対象には主張・方法・データ・結果、機能には背景の紹介・使用・比較・継承・深化・拡張、立場には支持・留保・反対がある。各軸で複数の値と不明を認める。何を継承したか、どの機序や条件を掘り下げたか、どの命題にどんな根拠で反論したかを示す。批判的継承には、保持した部分と批判・修正した部分の双方を特定する必要がある。単なる言及や別の箇所での批判だけでは足りない。
- **著者の関係**は別に記録する。同定の根拠と確認範囲を示し、著者の重複を確認、確認範囲で重複なし、同定不十分を区別する。自己引用の基準を事前に定め、含めた場合と除いた場合を比較する。名前の類似や著者の重複から立場を決めない。

#### 先行研究の到達点

1. [CiTO](https://sparontologies.github.io/cito/current/cito.html)は方法の使用、拡張、異論、著者の自己引用を表現する。語彙だけでは各箇所の帰属は決まらない。[SciCite (Cohan et al., 2019, §3.2)](https://aclanthology.org/N19-1361/)は文単位で背景・方法・結果の比較を分類する。[MultiCite (Lauscher et al., 2022, §§5–7)](https://aclanthology.org/2022.naacl-main.137/)は複数文、複数ラベル、反復言及、論文ペアについて根拠を示して答える課題まで扱った。
2. [Jurgens et al. (2018, Table 1)](https://aclanthology.org/Q18-1028/)は六つの機能を区別し、[機能の予測値を付した引用ネットワーク](https://jurgens.people.si.umich.edu/citation-function/)を公開した。[Phan & Jung (2026)](https://doi.org/10.1007/s10791-026-09995-x)は予測した機能を直接引用・書誌結合・共引用に取り入れ、クラスタ内のテキストの一貫性を評価した。機能別のネットワーク構築と一貫性評価には先例がある。
3. [Bascur et al. (2024, §3.1)](https://arxiv.org/pdf/2406.06454)は同じ文献集合で、拡張直接引用と表題・抄録の名詞句に基づくBM25類似度から作ったクラスタをMeSHの主題で比較した。よく表現される主題の傾向が似ていても、ある箇所で方法を使ったかは別途判定する必要がある。

#### 残る問いと検証方法

**仮説。** 本文全体から方法のネットワークに替えたときのBの順位上昇幅は、紹介だけの場合より実際に方法を使った場合の方が大きい。反論する論文同士でも問いは近く、結論は異なり得る。主語・対象・否定を含めて結論の向きを確認する。類似度の高さは同意を保証しない。

以下の単位と集計規則は提案である。方法の使用と結論への批判が並存すれば両方を残す。同じ箇所でBの方法を使い、Cとは比較するだけなら、両者の機能を混同しない。Aが引用する各文献を順にBとして同じ規則で判定する。

1. 観測期間と引用ネットワークを固定する。Aごとに基準時点より前に刊行された候補と版を固定し、同じ候補間でBを順位付けする。最も近いものを1位とし、同順位には平均順位を割り当てる。本文順位から方法順位を引き、正なら方法の方が近い。候補が二つ未満、または一方の表現が欠ける場合は比較を保留し、分母と理由を示す。刊行と実際のアクセスは区別する。
2. 判定者は順位や被引用数を見る前に必要な前後の文を読み、独立に判定する。範囲・対象・機能・立場ごとに一致、不一致、不明率を示す。使用にはAが実行した手順を特定できることを求める。Bの本文を確認できなければ、Aの記述と実際の対応を分ける。著者の内心や実際の影響は推定しない。
3. 使用の根拠があるペアは使用群に一度だけ入れる。文脈がそろい、すべてが紹介に限られるペアを紹介群とし、残りは別に示す。両群のあるAごとに使用群の平均上昇幅から紹介群の平均上昇幅を引き、各Aを等しく重み付けする。箇所数、異なる有向ペア数、異なる引用元論文数を分け、反復を独立標本としない。未引用候補を含む引用選択は別の問いであり、機能不明を未引用に変えない。
4. 判定を固定し、Aの意味表現だけを原文、引用標識を隠した文、引用文脈全体を隠した文で作り直す。方法名・関係・否定まで消えていないか確認する。本文から直接作る表現と根拠付きの読解を分け、トークン化、分割、モデルの版、引用情報による学習の有無、試行ごとに順位を残す。決定的な同条件の再実行は再現確認である。差が0以下、またはマスキングや著者重複の除外で消える場合は一般的な解釈を保留する。分野・時期・言語・文脈の欠落も比較する。

機能別に、異なる引用ペアのうちBが上位k位以内に入る割合もネットワーク間で比較する。kは事前に定め、境界の同順位はすべて含める。候補がk件以下なら自動的に入るので別に数える。機能間で分母は重なり得る。

[CiTO · 用語](https://www.sparontologies.net/ontologies/cito) — `usesMethodIn`, `extends`, `disagreesWith`, `AuthorSelfCitation`.

[研究記録と貢献](../RESEARCH.md#ja) · OpenAI Codex `gpt-6.3-astra` の分担は、設計への助言と公開範囲の確認（`ultra`）、原典の照合・執筆・5言語版の作成と自己点検（`high`）、調整と版管理の担当（`medium`）である。助言者は独立した査読者ではない。同じモデルを使う別の検証担当（`ultra`）が反例の事前点検、原典との照合、固定した文面の確認を担う。本版では人による監修もClaudeによる検証も行っていない。

### 一つの引用ネットワークと複数の意味的類似度ネットワーク

同じ論文群で観測された引用関係を固定し、論文同士の近さを測る基準を変える。例えば、論文 A は先行研究 B と研究上の問いを共有し、別の先行研究 C と方法を共有しているとする。A が B だけを引用した場合、この引用は問いの類似性に対応する。こうした事例を集めると、専門分野を越えた引用には、問いと方法のどちらの類似性がより強く関連するかを検討できる。

### 三つの比較

| 研究上の問い | 分析単位 | 比較方法 |
|---|---|---|
| 内容の近い論文同士で被引用回数はどの程度異なるか。 | 論文 | 対象論文の被引用回数から、その論文自体を除いた意味的近傍の論文の平均被引用回数を引く。 |
| 発表時期や分野などを考慮しても、どの程度の差が残るか。 | 論文 | 例えば、各論文とその近傍の論文との平均類似度、発表時期、分野から被引用回数を予測する。同一尺度上で観測値から予測値を引いた差が回帰残差である。 |
| 当時引用できた文献のうち、どの文献が引用されたか。 | 引用の向きを区別した論文対 | 引用時点で候補となり得た文献を定め、A が B を引用する確率と各類似度指標との関連を推定する。 |

### 測定と解釈

抄録、全文、大規模言語モデルが抽出した個々の要素を比較する。抽出内容は原文と照合し、確認できない要素は不明とする。モデルとトークナイザーの版、テキストの分割位置と集約方法、類似度の尺度、近傍の選択基準を記録する。参考文献リストと本文中の引用標識を伏せても、同じ論文が近傍に残るかを確かめる。

複数のモデルで結果が一致しても、学習データに共通の偏りがある可能性がある。結果が異なる場合は、まず抽出の誤りとデータの欠落を調べる。回帰残差はモデルで説明できなかった差を表す。例えば、分野間の被引用回数の差を解釈するには、著者が当時どの文献を検索し、入手できたかを調べる必要がある。現在の公開状況から当時の入手可能性を推定しない。

### 比較条件と限界

被引用回数を比較する前に、発表時期、分野、引用の観察期間、対象文献の範囲を定める。引用する文献から引用される文献への有向関係と意味的類似度を別々に記録する。類似度が対称でも上位k件だけを近傍に選ぶと近傍関係は非対称になり得る。

抄録と全文のどちらを使うか、言語、モデルの版、学習での引用情報の利用、同順位の扱いを明記する。引用情報で学習したモデルには学習時の関係が反映され得る。条件を変えても差が残るかを検討する。被引用回数の差だけでは研究の質や差別の有無は判断できない。

[SPECTER2](https://github.com/allenai/SPECTER2/blob/fac1cb0940fe7bd3c0db00973f6889ca0b481b63/README.md) · [Ciotti et al.](https://arxiv.org/abs/1511.07643) · [02](../RESEARCH.md#ja)

[← README](../README.ja.md)

<a name="es"></a>

## Español · Métodos

### Red de funciones de las citas (Citation Function Network)

**Si el artículo A utiliza el método de B y a la vez rebate su conclusión, ¿en qué se parecen?**

**Propuesta de diseño · ejemplo hipotético.** A presenta juntos a B y C en la introducción, aplica el procedimiento de B en la sección de métodos y, en la discusión, rebate la afirmación de que la conclusión de B sea válida en otra población. A → B es un par dirigido con tres pasajes que aluden a B. El segundo documenta el uso del procedimiento de B. El primero por sí solo no demuestra que se usaran ambos procedimientos.

Se propone comparar las funciones de los pasajes en varias redes semánticas. Quedan pendientes la anotación y el análisis empírico.

#### Qué registrar

Examinamos las mismas versiones en tres capas. La **red de citas** recoge los enlaces observados A → B. Las **redes semánticas** recogen similitudes y posiciones según el título y el resumen, el cuerpo del texto, la pregunta, los métodos o los resultados. La tercera capa, la **red de funciones de las citas**, registra qué parte de B aborda A y cómo. Las capas carecen de jerarquía y reutilizan textos y enlaces. Sus coincidencias no constituyen pruebas independientes.

- **Una fila por pasaje y obra citada.** Conservar identificadores de ambas obras y versiones, entrada bibliográfica, sección, párrafos y oraciones abarcados, posición de la marca de cita, identificadores de grupo y aparición, pruebas, confianza, responsable de la anotación y versión del protocolo. Separar los destinos de una cita agrupada. Dejar como desconocida toda función de atribución incierta. Mantener los enlaces que solo constan en la bibliografía con contexto sin verificar, sin inventar pasajes.
- Vincular **objeto, función y postura** a cada evidencia. Los objetos incluyen afirmaciones, métodos, datos y resultados. Las funciones abarcan contextualizar, usar, comparar, dar continuidad, profundizar y ampliar. Las posturas incluyen apoyo, reserva y desacuerdo. Admitir varios valores e incógnitas por eje. Identificar qué se retoma, qué mecanismo o condición se estudia con mayor detalle o qué proposición se rebate y con qué pruebas. La continuidad crítica requiere identificar tanto lo conservado como lo criticado o revisado. Una mención o una crítica aislada en otro pasaje no basta.
- Registrar la **autoría** por separado. Documentar las pruebas de identidad y su cobertura. Distinguir autores comunes verificados, ausencia de coincidencia en lo comprobado e identidad sin resolver. Definir de antemano la autocita y comparar resultados con y sin ella. Ni la semejanza de nombres ni la autoría compartida determinan la postura.

#### Qué han establecido los estudios anteriores

1. [CiTO](https://sparontologies.github.io/cito/current/cito.html) permite expresar uso de métodos, ampliación, desacuerdo y autocita de autor. El vocabulario por sí solo no resuelve la atribución de un pasaje. [SciCite (Cohan et al., 2019, §3.2)](https://aclanthology.org/N19-1361/) clasifica oraciones según aporten antecedentes, indiquen método o comparen resultados. [MultiCite (Lauscher et al., 2022, §§5–7)](https://aclanthology.org/2022.naacl-main.137/) aborda varias oraciones, etiquetas múltiples, menciones repetidas y preguntas sobre pares de artículos con pruebas textuales.
2. [Jurgens et al. (2018, Table 1)](https://aclanthology.org/Q18-1028/) distinguieron seis funciones y publicaron [una red de citas con funciones predichas](https://jurgens.people.si.umich.edu/citation-function/). [Phan & Jung (2026)](https://doi.org/10.1007/s10791-026-09995-x) incorporaron las funciones predichas a la citación directa, el acoplamiento bibliográfico y la cocitación, y evaluaron la coherencia textual dentro de los grupos. Tanto las redes por función como esa evaluación tienen precedentes.
3. [Bascur et al. (2024, §3.1)](https://arxiv.org/pdf/2406.06454) compararon en un mismo corpus agrupaciones basadas en la citación directa ampliada y en la similitud BM25 de sintagmas nominales de títulos y resúmenes. Evaluaron la representación de temas con MeSH. La semejanza entre categorías bien representadas no demuestra el uso de un método en un pasaje concreto.

#### Pregunta pendiente y prueba propuesta

**Hipótesis.** Al pasar de la red del cuerpo del texto a la de métodos, B sube más posiciones cuando A usa su método que cuando solo lo presenta. Una refutación puede compartir la pregunta y discrepar de la conclusión. Comprobar el sujeto, el objeto y la negación de cada proposición. Una similitud alta no implica acuerdo.

Las unidades y reglas de agregación son propuestas. Conservar ambos registros si coinciden el uso del método y la crítica de la conclusión. Si en un mismo pasaje A usa el método de B y solo lo compara con C, distinguir ambas funciones. Aplicar las mismas reglas a todas las obras citadas por A, tomando cada una por turno como B.

1. Fijar la ventana de observación y la red de citas. Para cada A, fijar las versiones candidatas publicadas antes de la fecha de corte y ordenar a B entre los mismos candidatos. La posición 1 es la más próxima. Asignar el rango medio a los empates. Restar la posición en métodos de la posición en el cuerpo del texto. Un valor positivo favorece a métodos. Si hay menos de dos candidatos o falta una representación, suspender el contraste e indicar denominadores y motivos. Distinguir publicación y acceso efectivo.
2. Antes de conocer posiciones o recuentos de citas, cada anotador lee las oraciones adyacentes necesarias y decide de forma independiente. Informar de acuerdos, desacuerdos y proporción de incógnitas por extensión del pasaje, objeto, función y postura. El uso exige identificar un paso ejecutado por A. Si falta el texto de B, separar lo que declara A de la correspondencia verificada. No inferir motivos privados ni influencia efectiva.
3. Contar una vez en el grupo de uso cada par con uso documentado. Exigir contexto completo y solo menciones introductorias para el grupo de antecedentes. Informar aparte de los demás pares. Para cada A con ambos grupos, restar la mejora media de antecedentes de la mejora media de uso. Dar el mismo peso a cada A. Contar por separado pasajes, pares dirigidos únicos y artículos citantes distintos. Las repeticiones son dependientes. La selección entre candidatos que incluyen obras no citadas es otra pregunta. Función desconocida no significa ausencia de cita.
4. Fijar las etiquetas y recalcular solo la representación semántica de A con el original, ocultando las marcas de cita y ocultando todo el contexto de la cita. Comprobar si también se pierden nombres de métodos, relaciones o negaciones. Separar el texto directo de las interpretaciones documentadas. Conservar posiciones por tokenización, segmentación, versión del modelo, uso de citas en el entrenamiento y ejecución. Repetir un proceso determinista comprueba su reproducibilidad. Si el contraste es igual o inferior a 0 o desaparece al ocultar texto o excluir pares con autores comunes, suspender la interpretación general. Comparar también campos, épocas, lenguas y contextos ausentes.

Para cada función y red, calcular también la proporción de pares de citación únicos en que B está entre los primeros k. Fijar k de antemano, incluir todos los empates en el límite y separar la inclusión automática cuando hay como máximo k candidatos. Los denominadores pueden solaparse entre funciones.

[CiTO · términos](https://www.sparontologies.net/ontologies/cito) — `usesMethodIn`, `extends`, `disagreesWith`, `AuthorSelfCitation`.

[Registro de investigación y contribuciones](../RESEARCH.md#es) · OpenAI Codex `gpt-6.3-astra` participó en el asesoramiento sobre el diseño y el alcance de la publicación (`ultra`), el cotejo de fuentes, la redacción, las cinco versiones lingüísticas y las comprobaciones propias (`high`), y se encarga de la coordinación y el control de versiones (`medium`). El asesoramiento no constituye una revisión independiente. La revisión a cargo de otra instancia del mismo modelo (`ultra`) abarca la comprobación previa de contraejemplos, el cotejo de fuentes primarias y el examen del texto fijado. Esta versión no ha pasado por revisión humana ni por una revisión de Claude.

### Una red de citas y varias redes de similitud semántica

Para un mismo conjunto de artículos, mantenemos fijas las citas observadas y variamos el criterio de similitud. Supongamos que el artículo A comparte la pregunta de investigación con un estudio anterior B y el método con otro estudio anterior C. Si A solo cita a B, la cita corresponde a la pregunta compartida. Al reunir casos de este tipo, podemos investigar si las citas entre disciplinas se asocian más con preguntas compartidas o con métodos compartidos.

### Tres comparaciones

| Pregunta de investigación | Unidad de análisis | Comparación |
|---|---|---|
| ¿Cuánto varía el número de citas recibidas entre artículos de contenido similar? | Artículo | Al número de citas que recibe el artículo se le resta la media de citas recibidas por sus vecinos semánticos, excluido el propio artículo. |
| ¿Qué diferencia persiste al tener en cuenta la fecha de publicación, la disciplina y otros factores? | Artículo | Por ejemplo, se predice el número de citas recibidas a partir de la similitud media de cada artículo con sus vecinos, la fecha de publicación y la disciplina. El residuo de la regresión es el valor observado menos el predicho, ambos en la misma escala. |
| De los trabajos que se podían citar en aquel momento, ¿cuáles se citaron? | Par ordenado de artículos | Se delimitan los trabajos que podían citarse en ese momento y se estima cómo varía la probabilidad de que A cite a B en función de cada medida de similitud. |

### Medición e interpretación

Comparamos los resúmenes, los textos completos y los componentes que extrae un modelo de lenguaje de gran tamaño. Cotejamos cada componente con el original y marcamos como desconocidos los que no se puedan verificar. Registramos las versiones del modelo y del tokenizador, los límites de los fragmentos, el método de agregación, la medida de similitud y los criterios de selección de vecinos. Comprobamos si los mismos artículos siguen siendo vecinos al ocultar las listas de referencias y las marcas de citación en el texto.

Varios modelos pueden coincidir porque comparten sesgos en sus datos de entrenamiento. Si los resultados difieren, primero comprobamos si hay errores de extracción o registros faltantes. El residuo de la regresión refleja la diferencia que el modelo no explica. Para interpretar las diferencias de citación entre disciplinas, por ejemplo, conviene investigar qué trabajos podían localizar y consultar los autores en aquel momento. El acceso abierto actual no demuestra que esos trabajos estuvieran disponibles entonces.

### Criterios de comparación y limitaciones

Antes de comparar las citas recibidas, defínanse la cohorte de publicación, el campo, la ventana de citación y el conjunto de artículos admisibles. Regístrese por separado el vínculo dirigido del artículo citante al citado y la similitud semántica. Elegir solo los k vecinos más próximos puede producir relaciones asimétricas incluso con una medida simétrica.

Especifíquense el uso de resúmenes o textos completos, el idioma, la versión del modelo, el uso de citas en el entrenamiento y el tratamiento de los empates. El modelo puede reproducir relaciones de citación usadas en su entrenamiento. Hay que evaluar si las diferencias persisten al cambiar estas decisiones. La diferencia de citas por sí sola no permite determinar la calidad ni demostrar discriminación.

[SPECTER2](https://github.com/allenai/SPECTER2/blob/fac1cb0940fe7bd3c0db00973f6889ca0b481b63/README.md) · [Ciotti et al.](https://arxiv.org/abs/1511.07643) · [02](../RESEARCH.md#es)

[← README](../README.es.md)

<a name="pt-br"></a>

## Português (Brasil) · Métodos

### Rede de funções das citações (Citation Function Network)

**Se o artigo A usa o método de B e contesta sua conclusão, em que sentido eles se aproximam?**

**Proposta de pesquisa · exemplo hipotético.** A apresenta B e C juntos na introdução, aplica o procedimento de B na seção de métodos e, na discussão, contesta a afirmação de que a conclusão de B se aplica a outra população. A → B é um par direcionado com três passagens que mencionam B. A segunda documenta o uso do procedimento de B. A primeira, sozinha, não demonstra o uso dos dois procedimentos.

A proposta compara as funções das passagens em várias redes semânticas. A anotação e a análise empírica ainda estão pendentes.

#### O que registrar

Examinamos as mesmas versões em três camadas. A **rede de citações** registra as ligações observadas A → B. As **redes semânticas** registram semelhanças e posições segundo o título e o resumo, o corpo do texto, a pergunta, os métodos ou os resultados. A terceira camada, a **rede de funções das citações**, registra que parte de B é abordada por A e como. As camadas não têm hierarquia e reutilizam textos e ligações. Suas concordâncias não constituem evidências independentes.

- **Uma linha por passagem e obra citada.** Preservar os identificadores das duas obras e das versões, a entrada bibliográfica, a seção, os parágrafos e as frases abrangidos, a posição do marcador de citação, os identificadores de grupo e ocorrência, as evidências, a confiança, o responsável pela anotação e a versão do protocolo. Separar as obras de uma citação agrupada. Manter como desconhecida a função de atribuição incerta. Preservar ligações que só constam nas referências com contexto não verificado, sem inventar passagens.
- Vincular **objeto, função e posicionamento** às evidências. Os objetos incluem afirmações, métodos, dados e resultados. As funções incluem contextualizar, usar, comparar, dar continuidade, aprofundar e ampliar. Os posicionamentos incluem apoio, ressalva e discordância. Admitir múltiplos valores e casos desconhecidos em cada eixo. Identificar o que se retomou, qual mecanismo ou condição se aprofundou ou qual proposição se contestou e com que evidência. A continuidade crítica exige identificar tanto o que se manteve quanto o que se criticou ou revisou. Uma menção ou uma crítica isolada em outro trecho não basta.
- Registrar a **autoria** separadamente. Documentar as evidências de identidade e a cobertura da verificação. Distinguir autores em comum confirmados, ausência de coincidência no escopo verificado e identidade não resolvida. Definir a autocitação de antemão e comparar os resultados com e sem ela. Nem a semelhança dos nomes nem a autoria em comum determinam o posicionamento.

#### O que os estudos anteriores estabeleceram

1. [CiTO](https://sparontologies.github.io/cito/current/cito.html) permite expressar uso de métodos, ampliação, discordância e autocitação de autor. O vocabulário por si só não resolve a atribuição de uma passagem. [SciCite (Cohan et al., 2019, §3.2)](https://aclanthology.org/N19-1361/) classifica frases em contextualização, método ou comparação de resultados. [MultiCite (Lauscher et al., 2022, §§5–7)](https://aclanthology.org/2022.naacl-main.137/) trata de várias frases, múltiplos rótulos, menções repetidas e perguntas sobre pares de artigos com evidências textuais.
2. [Jurgens et al. (2018, Table 1)](https://aclanthology.org/Q18-1028/) distinguiram seis funções e disponibilizaram [uma rede de citações com funções previstas pelo modelo](https://jurgens.people.si.umich.edu/citation-function/). [Phan & Jung (2026)](https://doi.org/10.1007/s10791-026-09995-x) incorporaram as funções previstas à citação direta, ao acoplamento bibliográfico e à cocitação e avaliaram a coerência textual dentro dos agrupamentos. A construção de redes por função e a avaliação de coerência têm precedentes.
3. [Bascur et al. (2024, §3.1)](https://arxiv.org/pdf/2406.06454) compararam, no mesmo corpus, agrupamentos baseados na citação direta ampliada e na similaridade BM25 de sintagmas nominais de títulos e resumos. Avaliaram a representação dos temas com o MeSH. Padrões semelhantes entre categorias bem representadas não demonstram o uso de um método em determinada passagem.

#### Questão em aberto e teste proposto

**Hipótese.** Na passagem da rede do corpo do texto para a de métodos, B sobe mais posições quando A usa seu método do que quando apenas o apresenta. Uma refutação pode compartilhar a pergunta e divergir da conclusão. Verificar sujeito, objeto e negação em cada afirmação. Uma similaridade alta não implica concordância.

As unidades e as regras de agregação são propostas. Manter os dois registros quando o uso do método coexistir com a crítica à conclusão. Se na mesma passagem A usa o método de B e apenas o compara com C, distinguir as duas funções. Aplicar as mesmas regras a todas as obras citadas por A, tomando cada uma por vez como B.

1. Fixar a janela de observação e a rede de citações. Para cada A, fixar as versões candidatas publicadas antes da data de corte e classificar B entre os mesmos candidatos. A posição 1 indica a maior proximidade. Atribuir a posição média em caso de empate. Subtrair a posição em métodos da posição no corpo do texto. Um valor positivo favorece métodos. Com menos de dois candidatos ou uma representação ausente, suspender o contraste e informar os denominadores e motivos. Distinguir publicação de acesso efetivo.
2. Antes de conhecer posições ou contagens de citações, cada anotador lê as frases vizinhas necessárias e decide de forma independente. Relatar concordâncias, divergências e proporção de casos desconhecidos quanto à extensão da passagem, ao objeto, à função e ao posicionamento. O uso exige identificar uma etapa executada por A. Se faltar o texto de B, separar o relato de A da correspondência verificada. Não inferir motivações pessoais nem influência efetiva.
3. Contar uma vez no grupo de uso cada par com uso documentado. Exigir contexto completo e apenas menções introdutórias para o grupo de contextualização. Relatar os demais pares separadamente. Para cada A com ambos os grupos, subtrair o ganho médio de posições do grupo de contextualização do ganho médio do grupo de uso. Dar o mesmo peso a cada A. Contar separadamente passagens, pares direcionados únicos e artigos citantes distintos. Repetições são dependentes. A escolha entre candidatos que incluem obras não citadas é outra questão. Função desconhecida não significa ausência de citação.
4. Fixar os rótulos e recalcular apenas a representação semântica de A com o original, com os marcadores de citação ocultos e com todo o contexto da citação oculto. Verificar se também se perderam nomes de métodos, relações ou negações. Separar o texto direto das interpretações fundamentadas. Guardar as posições por tokenização, segmentação, versão do modelo, uso de citações no treinamento e execução. Repetir um processo determinístico verifica a reprodutibilidade. Se o contraste for igual ou inferior a 0 ou desaparecer ao ocultar o texto ou excluir pares com autores em comum, suspender a interpretação geral. Comparar também áreas, períodos, idiomas e contextos ausentes.

Para cada função e rede, calcular também a proporção de pares de citação únicos em que B está entre os primeiros k. Fixar k de antemão, incluir todos os empates no limite e separar a inclusão automática quando há no máximo k candidatos. Os denominadores podem se sobrepor entre funções.

[CiTO · termos](https://www.sparontologies.net/ontologies/cito) — `usesMethodIn`, `extends`, `disagreesWith`, `AuthorSelfCitation`.

[Registro de pesquisa e contribuições](../RESEARCH.md#pt-br) · O OpenAI Codex `gpt-6.3-astra` participou da orientação sobre o desenho e da delimitação do escopo de publicação (`ultra`), do cotejo das fontes, da redação, das cinco versões linguísticas e das verificações próprias (`high`), com responsabilidade pela coordenação e pelo controle de versões no nível `medium`. A orientação não constitui revisão independente. Outra instância do mesmo modelo (`ultra`) é responsável pela verificação prévia de contraexemplos, pelo cotejo das fontes primárias e pela revisão do texto fixado. Esta versão não passou por revisão humana nem por revisão do Claude.

### Uma rede de citações e várias redes de similaridade semântica

Para o mesmo conjunto de artigos, mantemos fixas as citações observadas e variamos o critério de similaridade. Suponha que o artigo A compartilhe a questão de pesquisa com um estudo anterior B e o método com outro estudo anterior C. Se A cita apenas B, a citação corresponde à questão de pesquisa em comum. Ao reunir casos desse tipo, podemos investigar se as citações entre áreas se associam mais a questões de pesquisa em comum ou a métodos em comum.

### Três comparações

| Questão de pesquisa | Unidade de análise | Comparação |
|---|---|---|
| Quanto varia o número de citações recebidas por artigos de conteúdo semelhante? | Artigo | Do número de citações recebidas pelo artigo, subtrai-se a média das citações recebidas por seus vizinhos semânticos, excluído o próprio artigo. |
| Que diferença persiste ao considerar a data de publicação, a área e outros fatores? | Artigo | Por exemplo, estima-se o número de citações recebidas com base na similaridade média de cada artigo com seus vizinhos, na data de publicação e na área. O resíduo da regressão é o valor observado menos o previsto, ambos na mesma escala. |
| Entre os trabalhos que podiam ser citados na época, quais foram citados? | Par ordenado de artigos | Delimitam-se os trabalhos que podiam ser citados na ocasião e estima-se como a probabilidade de A citar B varia de acordo com cada medida de similaridade. |

### Mensuração e interpretação

Comparamos os resumos, os textos completos e os componentes extraídos por um modelo de linguagem de grande porte. Conferimos cada componente no original e marcamos como desconhecido o que não for possível verificar. Registramos as versões do modelo e do tokenizador, os limites dos segmentos de texto, a forma de agregação, a medida de similaridade e os critérios de seleção de vizinhos. Verificamos se os mesmos artigos continuam vizinhos quando ocultamos as listas de referências e as marcações de citação no texto.

Vários modelos podem concordar por compartilharem vieses nos dados de treinamento. Quando os resultados divergem, verificamos primeiro se há erros de extração ou registros ausentes. O resíduo da regressão representa a diferença que o modelo não explica. Para interpretar as diferenças de citação entre áreas, por exemplo, é preciso investigar quais trabalhos os autores podiam localizar e consultar na época. O acesso aberto hoje não comprova que esses trabalhos estivessem disponíveis naquela ocasião.

### Critérios de comparação e limitações

Antes de comparar as citações recebidas, defina a coorte de publicação, a área, a janela de citação e o conjunto de artigos elegíveis. Registre separadamente o vínculo dirigido do artigo citante ao citado e a similaridade semântica. Ao selecionar apenas os k vizinhos mais próximos, a relação de vizinhança pode ser assimétrica mesmo que a medida seja simétrica.

Especifique o uso de resumos ou textos completos, o idioma, a versão do modelo, o uso de citações no treinamento e o tratamento dos empates. O modelo pode reproduzir relações de citação usadas no treinamento. Avalie se as diferenças persistem quando essas escolhas variam. A diferença de citações por si só não determina a qualidade da pesquisa nem comprova discriminação.

[SPECTER2](https://github.com/allenai/SPECTER2/blob/fac1cb0940fe7bd3c0db00973f6889ca0b481b63/README.md) · [Ciotti et al.](https://arxiv.org/abs/1511.07643) · [02](../RESEARCH.md#pt-br)

[← README](../README.pt-BR.md)
