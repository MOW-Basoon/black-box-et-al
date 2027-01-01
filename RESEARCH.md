# Black Box et al. · Research record / 연구 기록

[English](#en) · [한국어](#ko) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="en"></a>

## English · Research record

<a id="en-meaning"></a>

### [When citations shape policy](README.md) · 2027-01-01

Suppose several papers cite the same conclusion and policymakers use them to justify harsher penalties. The opening page now asks how this might change what people say, a question for the fourth line of research.

OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) edited and checked the five editions against the researcher’s comparisons. A separate reviewer using the same configuration checked the revised explanations and translations. The review covered the documentation only.

<a id="en-dec31-edit"></a>

### [How the lines of research fit together](README.md) · 2026-12-31

A citation alone cannot tell us whether two papers that cite the same claim each tested it with new data. We clarified what the design and synthetic examples can show and asked how that claim might affect what people say, a question for the next line of research.

At the researcher’s request, we give each line its place in the sequence and leave room for more. Anthropic Claude Code `claude-opus-5-6` reviewed the earlier text (reported effort `8`, interface label unknown). OpenAI Codex `gpt-6.3-astra` (`ultra`) edited all five language editions and checked the links. A separate review with the same settings compared key passages and connections between the lines of research.

### [Topics in wom-research](README.md) · 2026-12-31

The link to the first line of research now names the topic guide without specifying a count, so it applies as the guide grows.

OpenAI Codex `gpt-6.3-astra` (`ultra`) edited the five language editions and checked the links. Separate Codex sessions using the same model and setting reviewed the wording and navigation. No human translator reviewed the editions.

### [Lines of research and topics](README.md) · 2026-12-31

The researcher described the four lines of research then under way at Metasociology. Each line can cover several topics.

OpenAI Codex `gpt-6.3-astra` (`ultra`) edited the five editions and checked the links. A separate Codex session with the same model and settings reviewed the wording and links. The translations have not undergone human review.

### Revised introduction · 2026-12-30

The introduction distinguishes the networks we compare from the citation function network we are designing.

At the researcher’s request, OpenAI Codex `gpt-6.3-astra` (`ultra`) edited, translated and checked the five editions. Anthropic Claude Code `claude-opus-5-6` (effort set to `high`) separately reviewed the revised passages for tone and meaning. This was an editorial review. Research findings are unchanged.

### Reading across the four projects · 2026-12-30

Each project opens with a different part of the research question. English is the default. Korean editions use `.ko.md` and existing `.en.md` addresses retain the same English text.

[Metasociology](https://github.com/Metasociology) · [The wom problem](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.md)

OpenAI Codex `gpt-6.3-astra` (`ultra`) contributed to editing, translation, comparison of the five editions and navigation checks in separate sessions. Separate sessions reviewed the copy and links. This edition reports no new empirical results and has had no human translation review.

<a id="metasociology-research-programme--2026-12-30"></a>

### [Metasociology research program](README.md) · 2026-12-30

To infer that a paper was not cited from its absence in a reference list, the list must be complete. To interpret its function, we need both the passage and its target. The example is hypothetical and illustrates the design.

The researcher set the reading order. Separate OpenAI Codex `gpt-6.3-astra` (`ultra`) sessions outlined the connections, edited and versioned the five language editions, and independently checked the final text against the examples, translations and links. This editorial review did not validate new empirical results.

### Citation Function Network · 2026-12-29

[Citation Function Network · Design proposal](docs/methods.md#en) — If paper A uses B’s method but disputes B’s conclusion, in what respect are they close? The researcher proposed the third layer and examples of relations. Since one citing paper can use the same work differently across passages, we keep separate evidence for each role. Implementation and empirical tests remain pending.

OpenAI Codex `gpt-6.3-astra` contributions cover design advice and release scope (`ultra`), source comparison, drafting, five language editions and self-checks (`high`), and responsibility for coordination and version control (`medium`). The adviser was not an independent reviewer. A separate reviewer using the same model (`ultra`) is responsible for checking counterexamples in advance, comparing primary sources and reviewing the frozen text. Neither a human nor Claude reviewed this edition.

### Repository transfer · 2026-12-28

The researcher chose to move this repository to Metasociology. OpenAI Codex `gpt-6.3-astra` (`ultra`) handled the transfer, link and citation updates, edits in five languages and self-checks. A supporting session with the same settings inspected the links before the move. Research results are unchanged.

### Neighborhoods in semantic networks and citation gaps · 2026-12-28

Reducing the time needed for analysis lets us explore more questions with the same data. We can first compare citation and semantic networks with existing tools, then express the analysis in wom to identify additional assumptions we can check.

Our [comparison](docs/methods.md#en) subtracts the mean citation count of a paper’s semantic neighbors from its own count. We propose holding the citation network and observation window fixed and comparing the paper’s count with the expected count at the end of a one-step or two-step walk on the semantic network. At each step we choose a neighbor uniformly. For a paper reachable by multiple routes, we sum the route probabilities. A walk stays put if there are no neighbors. We report returns to the starting paper separately.

The researcher set the direction. OpenAI Codex `gpt-6.3-astra` (`high`) proposed the comparison, prepared all five language editions and checked its own work. The new comparison has not been run. This entry has had no independent review or human translation review.

### Verification and research productivity · 2026-12-28

One reason to encode repeatable research checks is to examine more questions rigorously with limited time and computing resources. We therefore decided to assess research productivity alongside the scope of verification and the ability to detect errors.

The [shared sentence example](examples/shared-sentence/README.md) lets us check how the mean changes when we omit a self-pair or remove the sentence itself. Applying two rules to the same inputs does not add independent observations.

The proposed comparison applies the same criteria to questions of similar difficulty. It counts questions reviewed, records computing resources used and measures total time including independent review and revisions. It also measures how often deliberately introduced errors go undetected. Repeated runs of the same question count once.

Whether assigning different AI models and reasoning effort levels to different roles improves productivity remains an open question.

The researcher set the evaluation objective. OpenAI Codex `gpt-6.3-astra` (`high`) proposed the comparison procedure, prepared all five language editions and checked its own work. This entry has had no independent review or human translation review.

### Documentation and index · 2026-12-28

[README](README.md) · [INDEX](INDEX.md) · [documents.tsv](documents.tsv)

The researcher set the editorial scope. OpenAI Codex `gpt-6.3-astra` (`high`) edited the landing pages and topical indexes in five languages and checked file paths and example outputs. This documentation revision was self-checked. It received no independent review or human translation review. The entries below describe the review of each study. The existing checks now also verify index links.

### CI · 2026-12-27

The [check script](tools/check_public.py) runs the same examples locally and in [GitHub Actions](.github/workflows/public-checks.yml). In sentence example B, `off` leaves one pair with a mean of 0. With `drop`, no pairs remain, so the mean is `NA`. Swapping these values in row B of the shared-sentence results table in any of the five editions fails the check. A swap confined to the prose of this research record goes undetected. The script does not open external links.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Implemented the checks, wrote the instructions in five languages and ran self-checks. A separate AI reviewer using the same tool, model and reasoning effort applied the changes to the published revision and checked example reproduction, error detection, tables and links in all five editions, and workflow configuration locally. At review time, execution on GitHub was unverified. There was no human scholarly or translation review.

### 04 · 2026-12-27

[What happens when one sentence serves two roles?](examples/shared-sentence/README.md) · [check.py](examples/shared-sentence/check.py)

When a sentence describes both the research question and the data, compare removing one self-pair with removing the sentence from both lists. This example averages sentence-level cosines within a paper. It does not measure the cosine of concatenated texts, neighbors across papers, citation gaps or causal effects. No independent human judgments were collected.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Calculation, example code, five language editions and self-checks. A separate conversation with the same settings checked the underlying analysis.

Anthropic Claude Code · `claude-opus-5-6` · `high` — Reviewed the underlying analysis. Neither review assessed this example or its translations for publication. There was no human scholarly or translation review.

### 03 · 2026-12-27

Two synthetic counterexamples distinguish retrospective error based on mean similarity across all candidates from neighbor choice. We compared ranking the expected scores with counting first places across assignments. We also checked whether matching signs imply movement in the same direction from a common baseline. No empirical results are included.

[Same error, different neighbors](examples/mean-and-rank/README.md) · [check.py](examples/mean-and-rank/check.py)

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` conducted the analysis, implemented the methods, wrote the synthetic examples and documentation in five languages, and ran internal checks. OpenAI Codex · `gpt-6.3-astra` · `ultra` is responsible for coordinating the release scope and integration checks.

The same AI reviewer, Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`, reviewed the underlying analysis and then its revision. The subsequent changes, new synthetic code, translations and release package received internal checks only. No human scholarly or translation review has taken place.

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

[← README](README.md)

<a name="ko"></a>

## 한국어 · 연구 기록

<a id="ko-meaning"></a>

### [인용이 제도를 바꿀 때](README.ko.md) · 2027-01-01

여러 논문에서 같은 결론을 인용한 뒤 그 논문들이 처벌을 강화하는 근거로 쓰였다고 가정했다. 그 뒤 사람들의 말이 달라지는지를 묻는 네 번째 갈래의 질문을 첫 화면에 덧붙였다.

연구자가 정한 비교 조건과 다섯 언어의 뜻을 대조했다. OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`)가 문안을 편집하고 자체 점검했다. 같은 설정의 별도 검토자가 변경된 설명과 번역을 확인했다. 이번 검토는 문서에 한정했다.

<a id="ko-dec31-edit"></a>

### [하나의 문제를 다루는 연구의 갈래](README.ko.md) · 2026-12-31

같은 결론을 인용한 두 논문이 각각 새 자료로 그 결론을 검증했는지는 인용 관계만으로 알 수 없다. 설계와 합성 예제로 어디까지 확인할 수 있는지 밝히고, 그 결론이 사람들의 말에 미치는 영향을 다음 갈래의 질문으로 연결했다.

연구자의 요청에 따라 앞으로 갈래가 더 늘어날 수 있도록 각 갈래를 순서로 표시했다. Anthropic Claude Code `claude-opus-5-6`은 개정 전 문안을 검토했다(세션이 보고한 추론값 `8`, 화면의 설정명 미확인). OpenAI Codex `gpt-6.3-astra` (`ultra`)가 다섯 언어의 문안을 다듬고 링크를 확인했다. 같은 설정의 별도 세션이 주요 소개 문구와 갈래 간 연결을 대조했다.

### [wom-research의 꼭지별 안내](README.ko.md) · 2026-12-31

첫 번째 갈래의 연구 주제가 늘어나도 같은 안내를 이용할 수 있도록 링크 문구에서 꼭지 수를 뺐다.

OpenAI Codex `gpt-6.3-astra` (`ultra`)가 다섯 언어판을 편집하고 링크를 확인했다. 같은 모델과 설정을 사용한 별도 Codex 세션이 문구와 연결을 대조했다. 사람의 번역 감수는 받지 않았다.

### [네 갈래와 그 안의 꼭지](README.ko.md) · 2026-12-31

연구자가 정한 위계에 따라 당시 Metasociology의 네 연구를 ‘갈래’로, 한 갈래 안에서 다루는 연구 주제를 ‘꼭지’로 구분한다.

OpenAI Codex `gpt-6.3-astra` (`ultra`)가 다섯 언어판의 문구와 연결을 정리하고 확인했다. 같은 모델과 설정을 사용한 별도 Codex 세션이 표현과 링크를 대조했다. 사람의 번역 감수는 받지 않았다.

### 첫 문단 개정 · 2026-12-30

현재 비교하는 인용망과 의미망을 설명하고, 인용 기능망은 설계 중임을 밝혔다.

연구자의 요청에 따라 OpenAI Codex `gpt-6.3-astra`(`ultra`)가 다섯 언어의 문안을 편집·번역하고 점검했다. Anthropic Claude Code `claude-opus-5-6`(설정 `high`)이 수정한 대목의 문체와 의미를 별도로 검토했다. 이번 검토는 문안에 한정했고 연구 결과는 그대로 유지했다.

### 네 연구를 이어 읽는 방법 · 2026-12-30

연구자가 제시한 질문을 따라 네 연구를 연결했다. 각 연구의 첫 화면은 서로 다른 질문에서 출발한다. 영어를 기본으로 표시하며 한국어는 `.ko.md`에서 읽을 수 있다. 기존 영문 주소도 같은 내용을 가리킨다.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ko.md) · [wom 문제](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ko.md)

OpenAI Codex `gpt-6.3-astra` (`ultra`) 세션들이 편집, 초벌 번역, 다섯 언어 대조와 문서 경로 검사에 각각 참여했다. 별도 세션에서 편집안과 링크를 검토했다. 새 실증 결과나 사람의 번역 감수를 포함하지 않는다.

### [Metasociology 연구 프로그램](README.ko.md) · 2026-12-30

목록에 없는 논문을 인용하지 않았다고 판단하려면 참고문헌 목록이 완전해야 한다. 인용의 기능은 해당 대목과 인용 대상을 함께 살펴야 판단할 수 있다. 제시한 사례는 설계를 설명하기 위한 가상 예다.

연구자가 읽는 순서를 정했다. OpenAI Codex `gpt-6.3-astra` (`ultra`)의 별도 세션들이 연구 간 질문 정리, 다섯 언어 편집과 판본 관리, 최종 문안의 독립 대조를 나누어 맡았다. 대조 범위는 예제와 설명의 대응, 언어 간 의미와 링크다. 이 편집으로 새로운 실증 결과를 검증하지 않았다.

### 인용 기능망 · 2026-12-29

[인용 기능망 · 설계안](docs/methods.md#ko) — 논문 A가 B의 방법을 쓰면서 B의 결론은 반박한다면, 두 논문은 어떤 점에서 가까울까? 연구자가 세 번째 층과 관계의 예를 제안했다. 같은 논문 쌍에서도 대목별로 쓰임이 다르므로 한 가지 대표 기능을 정하는 대신 근거를 각각 남긴다. 설계 단계이며 구현과 실증 검증은 아직이다.

OpenAI Codex `gpt-6.3-astra` 기여 범위는 구상 자문과 공개 범위 확인(`ultra`), 원전 대조·설계 문서 작성·다섯 언어 번역 및 자체 검사(`high`), 조율과 버전 관리 담당(`medium`)이다. 자문은 독립 검토에 해당하지 않는다. 같은 모델의 별도 검토자(`ultra`)는 사전 반례 점검, 원전 대조와 고정 문안 검토를 맡는다. 이번 판은 사람 감수와 Claude 검토를 거치지 않았다.

### 저장소 이전 · 2026-12-28

연구자의 결정으로 저장소를 Metasociology로 옮겼다. OpenAI Codex `gpt-6.3-astra` (`ultra`)가 이전과 주소·인용 정보 갱신, 다섯 언어 문서 수정 및 자체 점검을 맡았다. 같은 설정의 보조 세션이 이전 전 링크를 조사했다. 연구 결과는 그대로다.

### 의미망에서 이웃의 범위와 피인용 격차 · 2026-12-28

분석 시간을 줄여 같은 자료로 더 다양한 질문을 검토하고자 한다. 기존 도구로 인용망과 의미망을 먼저 비교하고, 이후 wom으로 같은 분석을 표현해 어떤 전제를 추가로 검사할 수 있는지 살펴볼 수 있다.

[비교안](docs/methods.md#ko)에서 한 논문의 피인용 횟수와 의미적 이웃들의 평균 피인용 횟수 사이의 차이를 구한다. 이를 확장해 인용망과 관찰 기간을 고정하고, 출발 논문의 피인용 횟수를 의미망에서 한 걸음 또는 두 걸음 이동한 뒤 도달하는 논문의 피인용 횟수 기댓값과 비교할 것을 제안한다. 매 단계에서 이웃을 같은 확률로 고른다. 여러 경로가 같은 논문에 이르면 각 경로의 확률을 더한다. 이웃이 없으면 그 지점에 머문다. 출발 논문으로 돌아오는 경우는 따로 보고한다.

연구자가 방향을 정했다. OpenAI Codex `gpt-6.3-astra` (`high`)가 비교 방법을 제안하고 다섯 언어로 작성해 자체 점검했다. 새 비교는 실행 전이며 독립 검토와 사람의 번역 감수는 받지 않았다.

### 검증과 연구 생산성 · 2026-12-28

반복 가능한 검증 절차를 코드로 옮기는 목적 중 하나는 한정된 시간과 계산 자원으로 더 많은 연구 질문을 엄밀하게 검토하는 것이다. 이를 평가하기 위해 검토를 마친 질문 수와 함께 검증 범위와 오류 검출 능력을 기록하기로 했다.

[공유 문장 예제](examples/shared-sentence/README.ko.md)에서는 한 문장을 자신과 비교한 한 쌍을 뺄 때와 문장 자체를 뺄 때 평균이 어떻게 달라지는지 검산할 수 있다. 같은 입력에 두 규칙을 적용해도 독립적인 관측 자료가 늘어나지는 않는다.

제안한 비교 방법은 난이도가 비슷한 질문에 같은 판정 기준을 적용하는 것이다. 독립 검토와 수정에 든 시간을 포함한 총 소요 시간, 계산 자원 사용량, 검토를 마친 질문 수를 기록한다. 의도적으로 넣은 오류 중 검출하지 못한 비율도 비교한다. 같은 질문에 여러 번 답해도 한 건으로 센다.

AI 모델과 추론 수준을 역할별로 달리하면 생산성이 높아지는지는 아직 확인하지 않았다.

연구자가 평가 방향을 정했다. OpenAI Codex `gpt-6.3-astra` (`high`)가 비교 절차를 제안하고 다섯 언어로 작성해 자체 점검했다. 이 기록은 독립 검토와 사람의 번역 감수를 거치지 않았다.

### 문서와 색인 · 2026-12-28

[README](README.ko.md) · [INDEX](INDEX.ko.md) · [documents.tsv](documents.tsv)

연구자가 문서 개편 방향을 정했다. OpenAI Codex `gpt-6.3-astra` (`high`)가 다섯 언어의 첫 화면과 주제별 목록을 편집하고, 자료 경로와 예제 출력을 대조했다. 이번 문서 변경은 자체 검사만 거쳤다. 독립 검토와 사람의 번역 감수는 받지 않았다. 기존 연구의 검토 범위는 아래 판본별 기록을 따른다. 기존 자동 검사에 색인 링크 대조를 추가했다.

### CI · 2026-12-27

[검사 코드](tools/check_public.py)는 [GitHub Actions](.github/workflows/public-checks.yml)와 로컬에서 같은 예제를 실행한다. 문장 비교 예제 B에서 `off`는 한 쌍이 남아 평균이 0이다. `drop`은 남은 쌍이 없어 평균이 `NA`다. 다섯 언어 중 어느 한 판의 공유 문장 예제 결과표 B행에서 이 두 값을 바꾸면 검사가 실패한다. 연구 기록의 설명문에만 생긴 같은 오류는 자동으로 검출하지 못한다. 외부 링크는 열지 않는다.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — 검사 코드와 다섯 언어 안내를 작성하고 자체 검사했다. 같은 도구와 모델, 추론 수준을 사용한 별도 AI 검토자는 공개 기준판에 변경분을 합쳐 로컬에서 합성 예제 재현, 오류 검출, 다섯 언어의 표와 링크, 워크플로 구성을 확인했다. 검토 당시 GitHub에서의 실행은 미확인 상태였다. 사람의 학술 검토와 번역 감수는 없었다.

### 04 · 2026-12-27

[같은 문장을 두 번 쓰면 유사도는 어떻게 달라질까?](examples/shared-sentence/README.ko.md) · [check.py](examples/shared-sentence/check.py)

한 문장이 연구 질문과 자료를 모두 설명할 때, 자기 자신과의 비교 한 쌍을 빼는 방법과 그 문장을 양쪽에서 빼는 방법을 비교한다. 이 예제는 같은 논문 안에서 문장별 코사인을 평균한다. 문장을 먼저 이어 붙인 벡터의 유사도, 논문 간 이웃, 인용 격차나 인과효과는 측정하지 않는다. 사람의 독립 판정도 없다.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — 산식·예제 구현, 다섯 언어 문서와 자체 검사. 같은 설정의 별도 대화에서 기초 분석을 검산했다.

Anthropic Claude Code · `claude-opus-5-6` · `high` — 기초 분석을 검토했다. 두 검토는 이 예제와 번역의 공개 심사가 아니다. 사람의 학술 검토와 번역 감수는 없었다.

### 03 · 2026-12-27

두 합성 반례로 전체 평균 유사도를 쓰는 사후 추정 오차와 이웃 선택을 구분했다. 점수를 먼저 평균한 순위와 배치마다 1위를 센 결과도 대조했다. 같은 부호가 공통 기준에서 같은 방향의 변화를 뜻하는지 확인했다. 실제 논문의 결과는 포함하지 않았다.

[같은 오차, 다른 이웃](examples/mean-and-rank/README.ko.md) · [check.py](examples/mean-and-rank/check.py)

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra`가 분석과 방법 구현을 맡고 합성 예제와 다섯 언어 문서를 작성해 자체 검사했다. OpenAI Codex · `gpt-6.3-astra` · `ultra`가 공개 범위 조율과 통합 검사를 맡는다.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`의 동일한 AI 검토자가 기초 분석과 그 수정안을 차례로 검토했다. 두 차례의 검토 뒤에 고친 설명과 새 합성 코드, 번역, 공개판 구성은 자체 검사만 거쳤다. 사람의 학술 검토와 번역 감수는 없었다.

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

[← README](README.ko.md)

<a name="ja"></a>

## 日本語 · 研究記録

<a id="ja-meaning"></a>

### [引用が制度を変えるとき](README.ja.md) · 2027-01-01

同じ結論を引用した複数の論文を根拠に処罰が重くなったと仮定した。その後、人の発言が変わるかどうかという第四の柱の問いを冒頭に加えた。

研究者が指定した比較条件をもとに、OpenAI Codex Desktop `gpt-6.3-astra`（`ultra`）が5言語の文面を編集し、自己点検した。同じ設定の別の担当が、変更した説明と翻訳を確認した。今回の検討は文書に限った。

<a id="ja-dec31-edit"></a>

### [研究の柱のつながり](README.ja.md) · 2026-12-31

同じ結論を引用した二つの論文がそれぞれ新たなデータでそれを検証したかどうかは、引用関係だけではわからない。研究計画と合成データによる例からわかる範囲を示し、その結論が人の発言にどう影響するかという次の柱の問いにつなげた。

今後も柱が増えることを見込み、研究者の意向に沿って各柱の順序を示した。Anthropic Claude Code `claude-opus-5-6` が改訂前の文面を検討した（セッションが報告した推論設定値は `8`、画面上の設定名は未確認）。OpenAI Codex `gpt-6.3-astra`（`ultra`）が5言語の文面を整え、リンクを確認した。同じ設定の別セッションで主要な記述と柱どうしのつながりを照合した。

### [wom-researchの研究テーマ](README.ja.md) · 2026-12-31

第一の柱の研究テーマが増えても使えるように、一覧へのリンクから件数を省いた。

OpenAI Codex `gpt-6.3-astra`（`ultra`）が5言語版を編集し、リンクを確認した。同じモデルと設定の別のCodexセッションが表現とリンク先を照合した。翻訳は人による校閲を受けていない。

### [研究の柱と個別のテーマ](README.ja.md) · 2026-12-31

研究責任者の方針に沿って、当時のMetasociologyの研究を四つの柱に分け、各柱の中に研究テーマを位置づけた。

OpenAI Codex `gpt-6.3-astra`（`ultra`）が5言語の文面を整え、リンクを確認した。同じモデルと設定を使った別のCodexセッションで表現とリンクを点検した。翻訳はまだ人による校閲を受けていない。

### 導入文の改訂 · 2026-12-30

現在比較している引用ネットワークと意味ネットワークを説明し、引用機能ネットワークは設計中であることを明記した。

研究責任者の依頼で、OpenAI Codex `gpt-6.3-astra`（`ultra`）が5言語版を編集・翻訳し、点検した。Anthropic Claude Code `claude-opus-5-6`（設定は `high`）が改訂箇所の文体と意味を別途確認した。今回の確認は文章に限り、研究結果に変更はない。

### 四つの研究をつなぐ問い · 2026-12-30

四つの研究の入口に、それぞれの研究が受け持つ問いを置いた。英語を標準とし、韓国語版は `.ko.md` に移した。従来の `.en.md` でも同じ英語版を読める。

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ja.md) · [wom問題](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ja.md)

OpenAI Codex `gpt-6.3-astra` (`ultra`)が、編集、翻訳、五言語の照合、リンク検査を分担した。別のセッションで文面とリンクを確認した。新たな実証結果の報告や人による翻訳の監修は含まない。

### [Metasociology 研究プログラム](README.ja.md) · 2026-12-30

参考文献一覧にない論文を引用していないと判断するには、一覧が完全でなければならない。引用の機能を解釈するには、該当箇所と引用対象の双方を調べる必要がある。ここでは架空の例で設計を説明する。

研究者が読む順序を定めた。OpenAI Codex `gpt-6.3-astra`（`ultra`）の別々のセッションが、問いの関係の整理、5言語の編集と版管理、最終稿の独立した照合を分担した。照合の対象は事例と記述の対応、各言語の意味、リンクであり、新たな実証結果の検証は含まない。

### 引用機能ネットワーク · 2026-12-29

[引用機能ネットワーク · 設計案](docs/methods.md#ja) — 論文AがBの方法を用いながらBの結論に反論するとき、両論文はどの点で近いのか。 研究者が第3の層と関係の例を提案した。同じ論文の組でも箇所によって役割が異なるため、それぞれの根拠を残す。設計段階であり、実装と実証的検証は未実施である。

OpenAI Codex `gpt-6.3-astra` の分担は、設計への助言と公開範囲の確認（`ultra`）、原典の照合・執筆・5言語版の作成と自己点検（`high`）、調整と版管理の担当（`medium`）である。助言者は独立した査読者ではない。同じモデルを使う別の検証担当（`ultra`）が反例の事前点検、原典との照合、固定した文面の確認を担う。本版では人による監修もClaudeによる検証も行っていない。

### リポジトリの移管 · 2026-12-28

研究者の決定により、リポジトリを Metasociology に移管した。OpenAI Codex `gpt-6.3-astra`（`ultra`）が移管、リンクと引用情報の更新、5言語版の編集、自己点検を担当した。同じ設定の補助セッションが移管前のリンクを調べた。研究結果に変更はない。

### 意味ネットワークにおける近傍の範囲と被引用数の差 · 2026-12-28

分析時間を短縮し、同じデータからより多様な問いを検討する。まず既存のツールで引用ネットワークと意味ネットワークを比較し、後に同じ分析を wom で記述して、どのような前提を追加で検証できるかを調べられる。

[比較案](docs/methods.md#ja)では、ある論文の被引用数から意味的に近い論文の平均被引用数を引く。拡張案では、引用ネットワークと観測期間を固定し、意味ネットワーク上を1歩または2歩進んだ先の被引用数の期待値と、出発点の論文の被引用数を比べる。各段階で隣接する論文を等確率で選び、複数の経路で同じ論文に到達する場合は経路の確率を合計する。隣接する論文がなければその場にとどまる。出発点に戻る場合は別に報告する。

研究者が方針を定めた。OpenAI Codex `gpt-6.3-astra`（`high`） が比較方法を提案し、5言語版を作成して自己点検した。新たな比較は未実施であり、本項は独立した検証と人による翻訳の校閲を受けていない。

### 検証と研究の生産性 · 2026-12-28

反復可能な検証手順をコードで記述する目的の一つは、限られた時間と計算資源で、より多くの研究課題を厳密に検討することにある。そこで、研究の生産性を評価する際には、検証範囲と誤りの検出能力も記録することにした。

[共通の文を用いた例](examples/shared-sentence/README.ja.md)では、同じ文をそれ自身と比較する一組を除く場合と、文自体を除く場合で平均値がどう変わるかを検算できる。同じ入力に二つの規則を適用しても、独立した観測の数は増えない。

比較案では、難易度の近い研究課題に同じ判定基準を適用する。独立した検証と修正を含む総所要時間、計算資源の使用量、検討を終えた課題数を記録する。意図的に混入させた誤りの見落とし率も比較する。同じ課題を繰り返し実行しても1件と数える。

役割に応じてAIモデルや推論レベルを変えると生産性が向上するかどうかは未検証である。

研究者が評価の目的を定めた。OpenAI Codex `gpt-6.3-astra`（`high`） が比較手順を提案し、5言語版を作成して自己点検した。本項は独立した検証と人による翻訳の校閲を受けていない。

### 文書と索引 · 2026-12-28

[README](README.ja.md) · [INDEX](INDEX.ja.md) · [documents.tsv](documents.tsv)

研究者が編集方針を定めた。OpenAI Codex `gpt-6.3-astra`（`high`）が5言語のトップページと主題別索引を編集し、参照先と実行例の出力を照合した。今回の文書改訂は自己点検のみで、独立した検証と人による翻訳の校閲は受けていない。各研究の検証範囲は以下の版別記録に示す。 既存の自動検証に索引のリンク確認を追加した。

### CI · 2026-12-27

[検査コード](tools/check_public.py)はローカル環境でも [GitHub Actions](.github/workflows/public-checks.yml) でも同じ例を実行する。文を比較する例 B では、`off` で 1 組が残り平均は 0 になる。`drop` では比較できる組が残らず、平均は `NA` となる。どの言語版でも、共有文の例の結果表の B 行で 2 つの値を入れ替えると検査は失敗する。この研究記録の説明文だけで値が入れ替わっても自動検査では検出できない。外部リンクにはアクセスしない。

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — 検査コードと 5 言語の説明を作成し、自己点検を行った。同じツール、モデル、推論レベルを用いた別の AI 検証担当が、公開版に変更を適用し、例の再現、エラー検出、5 言語版の表とリンク、ワークフローの設定をローカル環境で確認した。検証時点では GitHub 上での実行は未確認だった。人による学術面の査読や翻訳の監修は受けていない。

### 04 · 2026-12-27

[一つの文が二つの役割を持つと類似度はどう変わるか](examples/shared-sentence/README.ja.md) · [check.py](examples/shared-sentence/check.py)

一つの文が研究上の問いとデータの両方を説明するとき、同じ位置の文どうしの組だけを除く方法と、その文を両方のリストから除く方法を比較する。 ここで求めるのは一つの論文内での文ごとのコサイン類似度の平均である。連結した文章の類似度、論文間の近傍関係、被引用数の差、因果効果は測定しない。人による独立した判定もない。

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — 計算方法と例の実装、五言語の文書作成、自己検査。 同一設定の別の対話で基礎分析を検算した。

Anthropic Claude Code · `claude-opus-5-6` · `high` — 基礎分析を検討した。 いずれもこの例や翻訳の公開審査ではない。人による学術的査読と翻訳監修は受けていない。

### 03 · 2026-12-27

二つの合成例で、候補全体との平均類似度を用いた事後的な推定誤差と近傍の選択を区別した。得点の期待値による順位と、各配置で首位になった回数を比較した。符号が同じとき、共通の基準から見た変化の向きも一致するかを確認した。実在の論文についての結果は含めていない。

[同じ推定誤差でも最近傍の論文は変わる](examples/mean-and-rank/README.ja.md) · [check.py](examples/mean-and-rank/check.py)

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` が分析と手法の実装、合成例と 5 言語の文書の作成、自己点検を担当した。公開範囲の調整と統合検査は OpenAI Codex · `gpt-6.3-astra` · `ultra` が担当する。

同じ AI 評価者である Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high` が、基礎となる分析とその改訂版を順に検討した。その後の修正、新しい合成例のコード、翻訳、公開版の構成は自己点検のみである。人による学術的な検討と翻訳の監修は受けていない。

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

<a id="es-meaning"></a>

### [Cuando las citas influyen en las normas](README.es.md) · 2027-01-01

Supongamos que varios artículos citan la misma conclusión y sirven de fundamento para endurecer las sanciones. La portada recoge la pregunta de la cuarta línea de investigación sobre cómo podría cambiar lo que dice la gente.

OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) editó y comprobó las cinco versiones a partir de las comparaciones que planteó el investigador. Una segunda instancia con la misma configuración revisó las explicaciones y las traducciones modificadas. La revisión se limitó a la documentación.

<a id="es-dec31-edit"></a>

### [Cómo se relacionan las líneas de investigación](README.es.md) · 2026-12-31

Las citas por sí solas no permiten saber si dos artículos que citan la misma conclusión la pusieron a prueba por separado con datos nuevos. Aclaramos el alcance del diseño y los ejemplos con datos sintéticos. La influencia de esa conclusión en lo que dice la gente da paso a la siguiente línea de investigación.

A petición de quien dirige la investigación, indicamos el orden de las líneas y dejamos abierta la posibilidad de añadir otras. Anthropic Claude Code `claude-opus-5-6` revisó la versión anterior (nivel de razonamiento comunicado por la sesión, `8`, sin confirmar el nombre en la interfaz). OpenAI Codex `gpt-6.3-astra` (`ultra`) editó los textos en los cinco idiomas y comprobó los enlaces. En una revisión aparte, con la misma configuración, se cotejaron pasajes clave y las conexiones entre las líneas de investigación.

### [Temas de wom-research](README.es.md) · 2026-12-31

El enlace a los temas de la primera línea de investigación ya no indica una cifra fija, para que siga siendo válido a medida que se amplíe el índice.

OpenAI Codex `gpt-6.3-astra` (`ultra`) editó las cinco versiones y comprobó los enlaces. Otras sesiones de Codex con el mismo modelo y la misma configuración revisaron la redacción y la navegación. Las traducciones no han pasado por una revisión humana.

### [Líneas de investigación y temas](README.es.md) · 2026-12-31

La persona responsable de la investigación agrupó los estudios que Metasociology tenía entonces en cuatro líneas, cada una de las cuales puede abarcar varios temas.

OpenAI Codex `gpt-6.3-astra` (`ultra`) editó las cinco versiones y comprobó los enlaces. En otra sesión de Codex, con el mismo modelo y la misma configuración, se revisaron la redacción y los enlaces. Las traducciones aún no han pasado por una revisión humana.

### Revisión de la introducción · 2026-12-30

Distinguimos las redes que comparamos de la red de funciones de las citas que estamos diseñando.

A petición del responsable de la investigación, OpenAI Codex `gpt-6.3-astra` (`ultra`) editó, tradujo y comprobó las cinco versiones. Anthropic Claude Code `claude-opus-5-6` (esfuerzo configurado en `high`) revisó por separado el tono y el sentido de los pasajes modificados. La revisión fue editorial. Los resultados de la investigación no cambiaron.

### Cómo se relacionan los cuatro proyectos · 2026-12-30

Cada proyecto parte de una pregunta distinta. El inglés es el idioma predeterminado. La versión coreana se encuentra en `.ko.md` y las direcciones anteriores con `.en.md` conservan el mismo texto en inglés.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.es.md) · [El problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.es.md)

OpenAI Codex `gpt-6.3-astra` (`ultra`) participó en la edición, la traducción, el cotejo de las cinco versiones y las pruebas de navegación en sesiones separadas. Otras sesiones revisaron los textos y los enlaces. No se presentan nuevos resultados empíricos ni se ha realizado una revisión humana de las traducciones.

### [Programa de investigación Metasociology](README.es.md) · 2026-12-30

Para concluir que no se citó un artículo ausente de la bibliografía, es preciso que la lista esté completa. Interpretar su función requiere examinar tanto el pasaje como el objeto de la cita. El ejemplo es hipotético e ilustra el diseño.

La persona responsable de la investigación fijó el orden de lectura. Distintas sesiones de OpenAI Codex `gpt-6.3-astra` (`ultra`) se repartieron la descripción de los vínculos, la edición en cinco idiomas y el control de versiones, y la revisión independiente del texto final. Se contrastaron los ejemplos, el sentido de las traducciones y los enlaces. Esta revisión editorial no validó resultados empíricos nuevos.

### Red de funciones de las citas · 2026-12-29

[Red de funciones de las citas · Propuesta de diseño](docs/methods.md#es) — Si el artículo A utiliza el método de B y a la vez rebate su conclusión, ¿en qué se parecen? La persona responsable de la investigación propuso la tercera capa y ejemplos de relaciones. Una misma pareja de artículos puede cumplir funciones distintas según el pasaje. Conservamos las pruebas de cada una. El diseño está pendiente de implementación y validación empírica.

OpenAI Codex `gpt-6.3-astra` participó en el asesoramiento sobre el diseño y el alcance de la publicación (`ultra`), el cotejo de fuentes, la redacción, las cinco versiones lingüísticas y las comprobaciones propias (`high`), y se encarga de la coordinación y el control de versiones (`medium`). El asesoramiento no constituye una revisión independiente. La revisión a cargo de otra instancia del mismo modelo (`ultra`) abarca la comprobación previa de contraejemplos, el cotejo de fuentes primarias y el examen del texto fijado. Esta versión no ha pasado por revisión humana ni por una revisión de Claude.

### Traslado del repositorio · 2026-12-28

Por decisión de la persona responsable de la investigación, se transfirió el repositorio a Metasociology. OpenAI Codex `gpt-6.3-astra` (`ultra`) realizó la transferencia, actualizó los enlaces y los datos de citación, editó las cinco versiones y efectuó comprobaciones propias. Una sesión de apoyo con la misma configuración examinó los enlaces antes del traslado. Los resultados de investigación no han cambiado.

### Vecindad en las redes semánticas y diferencias en el número de citas · 2026-12-28

Reducir el tiempo de análisis permite abordar más preguntas con los mismos datos. Podemos comparar primero las redes de citas y las redes semánticas con herramientas existentes y después expresar el análisis en wom para determinar qué supuestos adicionales pueden verificarse.

La [comparación](docs/methods.md#es) resta del número de citas que recibe un artículo la media de las citas que reciben sus vecinos semánticos. Proponemos mantener fijas la red de citas y la ventana de observación y comparar el recuento del artículo inicial con el número esperado de citas del artículo al que se llega tras uno o dos pasos en la red semántica. En cada paso se elige un vecino al azar con igual probabilidad. Si varias rutas llevan al mismo artículo, se suman sus probabilidades. Si no hay vecinos, se permanece en el mismo artículo. Los retornos al punto de partida se presentan por separado.

La persona responsable de la investigación fijó la orientación. OpenAI Codex `gpt-6.3-astra` (`high`) propuso el método de comparación, redactó las cinco versiones y revisó su propio trabajo. La nueva comparación está pendiente. Esta entrada no ha recibido una revisión independiente ni una revisión humana de las traducciones.

### Verificación y productividad de la investigación · 2026-12-28

Uno de los objetivos de expresar en código las comprobaciones repetibles es examinar con rigor más preguntas de investigación con tiempo y recursos de cómputo limitados. Por ello decidimos evaluar la productividad junto con el alcance de la verificación y la capacidad de detectar errores.

El [ejemplo de la oración compartida](examples/shared-sentence/README.es.md) permite comprobar cómo cambia la media al excluir la comparación de una oración consigo misma o al eliminar la propia oración. Aplicar dos reglas a los mismos datos no añade observaciones independientes.

La comparación propuesta aplica los mismos criterios a preguntas de dificultad similar. Se registran el número de preguntas revisadas, los recursos de cómputo utilizados y el tiempo total, incluidas la revisión independiente y las correcciones. También se compara la proporción de errores introducidos deliberadamente que pasan inadvertidos. Cada pregunta se cuenta una sola vez aunque se repita el cálculo.

Aún no se ha comprobado si asignar distintos modelos de IA y niveles de esfuerzo de razonamiento según la función mejora la productividad.

La persona responsable de la investigación fijó el objetivo de la evaluación. OpenAI Codex `gpt-6.3-astra` (`high`) propuso el procedimiento de comparación, redactó las cinco versiones lingüísticas y revisó su propio trabajo. Esta entrada no ha recibido una revisión independiente ni una revisión humana de las traducciones.

### Documentación e índice · 2026-12-28

[README](README.es.md) · [INDEX](INDEX.es.md) · [documents.tsv](documents.tsv)

El investigador definió el alcance de la revisión editorial. OpenAI Codex `gpt-6.3-astra` (`high`) editó las páginas de inicio y los índices temáticos en cinco idiomas y comprobó las rutas y los resultados de los ejemplos. Solo se realizó una comprobación propia. Esta actualización no tuvo revisión independiente ni revisión humana de las traducciones. Las entradas siguientes detallan el alcance de la revisión de cada estudio. Las comprobaciones automáticas ahora también verifican los enlaces del índice.

### CI · 2026-12-27

El [programa de comprobación](tools/check_public.py) ejecuta los mismos ejemplos en local y en [GitHub Actions](.github/workflows/public-checks.yml). En el ejemplo B de comparación de oraciones, con `off` queda un par cuya media es 0. Con `drop` no queda ningún par y la media figura como `NA`. Si se intercambian estos valores en la fila B de la tabla de resultados del ejemplo de la oración compartida en cualquiera de las cinco versiones, la comprobación falla. Si el intercambio solo afecta a la explicación de este registro de investigación, pasa inadvertido. El programa no abre enlaces externos.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Implementó las comprobaciones, redactó las instrucciones en cinco idiomas y verificó su propio trabajo. En otra sesión de IA con la misma herramienta, el mismo modelo y el mismo nivel de razonamiento se aplicaron los cambios a la versión publicada y se verificaron en local la reproducción de los ejemplos, la detección de errores, las tablas y los enlaces de las cinco versiones y la configuración del flujo de trabajo. En ese momento aún no se había comprobado la ejecución en GitHub. No hubo revisión académica ni lingüística por parte de personas.

### 04 · 2026-12-27

[¿Qué cambia cuando una oración cumple dos funciones?](examples/shared-sentence/README.es.md) · [check.py](examples/shared-sentence/check.py)

Si una oración describe la pregunta de investigación y los datos, se puede excluir solo el par que la compara consigo misma o eliminarla de ambas listas. El ejemplo calcula la media de las similitudes del coseno entre oraciones de un mismo artículo. No mide la similitud de textos concatenados, la vecindad entre artículos, las diferencias de citas recibidas ni efectos causales. No hubo evaluaciones humanas independientes.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Cálculo, programación del ejemplo, cinco versiones lingüísticas y comprobaciones propias. Otra conversación con la misma configuración comprobó el análisis de base.

Anthropic Claude Code · `claude-opus-5-6` · `high` — Revisó el análisis de base. Ninguna de las dos revisiones evaluó este ejemplo o sus traducciones para su publicación. No hubo revisión académica ni lingüística por personas.

### 03 · 2026-12-27

Dos contraejemplos sintéticos distinguen el error de estimación retrospectiva basado en la similitud media con todos los candidatos y la elección del vecino. Comparamos la clasificación por puntuación esperada con la frecuencia de primeros puestos entre asignaciones. También comprobamos si la coincidencia de signos implica un cambio en el mismo sentido respecto de una referencia común. No se incluyen resultados empíricos.

[El mismo error con vecinos distintos](examples/mean-and-rank/README.es.md) · [check.py](examples/mean-and-rank/check.py)

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` realizó el análisis, implementó los métodos, preparó los ejemplos sintéticos y la documentación en cinco idiomas y efectuó las comprobaciones internas. OpenAI Codex · `gpt-6.3-astra` · `ultra` se encarga de coordinar el alcance de la publicación y las pruebas de integración.

Un mismo revisor de IA, Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`, examinó primero el análisis de base y después su versión revisada. Los cambios posteriores, el nuevo código de los ejemplos, las traducciones y la preparación de la versión pública solo pasaron controles internos. No ha habido revisión académica ni lingüística por parte de personas.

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

<a id="pt-br-meaning"></a>

### [Quando as citações influenciam as regras](README.pt-BR.md) · 2027-01-01

Suponha que vários artigos citem a mesma conclusão e sirvam de base para tornar as punições mais severas. A apresentação inclui a pergunta da quarta linha de pesquisa sobre como isso poderia mudar o que as pessoas dizem.

OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) editou e conferiu as cinco versões com base nas comparações propostas pelo pesquisador. Outra instância com a mesma configuração revisou as explicações e as traduções alteradas. A revisão se limitou à documentação.

<a id="pt-br-dec31-edit"></a>

### [Como as linhas de pesquisa se articulam](README.pt-BR.md) · 2026-12-31

As citações, por si só, não revelam se dois artigos que citam uma mesma conclusão a testaram separadamente com novos dados. Esclarecemos o alcance do desenho da pesquisa e dos exemplos com dados sintéticos. A influência dessa conclusão sobre o que as pessoas dizem é uma questão para a linha de pesquisa seguinte.

A pedido de quem conduz a pesquisa, indicamos a ordem das linhas e deixamos espaço para novas linhas. O Claude Code da Anthropic `claude-opus-5-6` revisou o texto anterior (a sessão informou o valor `8` para o esforço de raciocínio, sem confirmação do nome na interface). O Codex da OpenAI `gpt-6.3-astra` (`ultra`) editou as cinco versões e conferiu os links. Uma revisão em separado, com a mesma configuração, comparou os trechos principais e as conexões entre as linhas de pesquisa.

### [Temas de wom-research](README.pt-BR.md) · 2026-12-31

O link para os temas da primeira linha de pesquisa deixou de indicar um número fixo, para continuar válido à medida que o índice crescer.

O OpenAI Codex `gpt-6.3-astra` (`ultra`) editou as cinco versões e verificou os links. Outras sessões do Codex com o mesmo modelo e a mesma configuração revisaram a redação e a navegação. As traduções não passaram por revisão humana.

### [Linhas de pesquisa e temas](README.pt-BR.md) · 2026-12-31

A pessoa responsável pela pesquisa organizou os estudos que a Metasociology conduzia na época em quatro linhas de pesquisa. Cada linha pode abranger vários temas.

O OpenAI Codex `gpt-6.3-astra` (`ultra`) editou as cinco versões e verificou os links. Em outra sessão do Codex, com o mesmo modelo e as mesmas configurações, o texto e os links foram revisados. As traduções ainda não passaram por revisão humana.

### Revisão da introdução · 2026-12-30

Distinguimos as redes que comparamos da rede de funções das citações que estamos projetando.

A pedido da coordenação da pesquisa, o OpenAI Codex `gpt-6.3-astra` (`ultra`) editou, traduziu e conferiu as cinco versões. O Anthropic Claude Code `claude-opus-5-6` (nível de esforço configurado como `high`) fez uma revisão à parte do tom e do sentido dos trechos alterados. A revisão foi editorial. Os resultados da pesquisa permanecem os mesmos.

### Como os quatro projetos se relacionam · 2026-12-30

Cada projeto parte de uma pergunta diferente. O inglês é o idioma padrão. A versão em coreano está em `.ko.md` e os endereços anteriores com `.en.md` mantêm o mesmo texto em inglês.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.pt-BR.md) · [O problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.pt-BR.md)

OpenAI Codex `gpt-6.3-astra` (`ultra`) participou da edição, da tradução, da comparação das cinco versões e dos testes de navegação em sessões distintas. Outras sessões revisaram os textos e os links. Esta edição não apresenta novos resultados empíricos. As traduções ainda não passaram por revisão humana.

### [Programa de pesquisa Metasociology](README.pt-BR.md) · 2026-12-30

Para concluir que um artigo ausente da lista de referências não foi citado, é preciso que a lista esteja completa. Interpretar a função da citação exige examinar tanto o trecho quanto o objeto da citação. O exemplo é hipotético e ilustra o desenho da pesquisa.

A pessoa responsável pela pesquisa definiu a ordem de leitura. Sessões distintas do OpenAI Codex `gpt-6.3-astra` (`ultra`) dividiram a descrição dos vínculos, a edição nos cinco idiomas e o controle de versões, e a revisão independente do texto final. A revisão abrangeu a correspondência com os exemplos, o sentido das traduções e os links. Não houve validação de novos resultados empíricos nessa revisão editorial.

### Rede de funções das citações · 2026-12-29

[Rede de funções das citações · Proposta de pesquisa](docs/methods.md#pt-br) — Se o artigo A usa o método de B e contesta sua conclusão, em que sentido eles se aproximam? A pessoa responsável pela pesquisa propôs a terceira camada e exemplos de relações. Como um mesmo par de artigos pode ter funções distintas em passagens diferentes, preservamos as evidências de cada uma. A implementação e a validação empírica ainda estão pendentes.

O OpenAI Codex `gpt-6.3-astra` participou da orientação sobre o desenho e da delimitação do escopo de publicação (`ultra`), do cotejo das fontes, da redação, das cinco versões linguísticas e das verificações próprias (`high`), com responsabilidade pela coordenação e pelo controle de versões no nível `medium`. A orientação não constitui revisão independente. Outra instância do mesmo modelo (`ultra`) é responsável pela verificação prévia de contraexemplos, pelo cotejo das fontes primárias e pela revisão do texto fixado. Esta versão não passou por revisão humana nem por revisão do Claude.

### Transferência do repositório · 2026-12-28

Por decisão da pessoa responsável pela pesquisa, o repositório foi transferido para Metasociology. O OpenAI Codex `gpt-6.3-astra` (`ultra`) realizou a transferência, atualizou os links e os dados de citação, editou as cinco versões e fez as próprias verificações. Uma sessão de apoio com a mesma configuração examinou os links antes da transferência. Os resultados da pesquisa permanecem os mesmos.

### Vizinhança nas redes semânticas e diferenças no número de citações · 2026-12-28

Reduzir o tempo de análise permite investigar mais perguntas com os mesmos dados. Podemos comparar primeiro as redes de citações e as redes semânticas com as ferramentas disponíveis e depois expressar a análise em wom para identificar quais pressupostos adicionais podem ser verificados.

A [comparação](docs/methods.md#pt-br) subtrai do número de citações recebidas por um artigo a média de citações recebidas por seus vizinhos semânticos. Propomos manter fixas a rede de citações e a janela de observação e comparar a contagem do artigo inicial com o número esperado de citações do artigo a que se chega após um ou dois passos na rede semântica. A cada passo, escolhe-se um vizinho com igual probabilidade. Se vários caminhos levam ao mesmo artigo, somam-se as probabilidades desses caminhos. Na ausência de vizinhos, permanece-se no mesmo artigo. Os retornos ao ponto de partida são apresentados separadamente.

A pessoa responsável pela pesquisa definiu a orientação. OpenAI Codex `gpt-6.3-astra` (`high`) propôs o método de comparação, redigiu as cinco versões e revisou o próprio trabalho. A nova comparação ainda não foi realizada. Este registro não passou por revisão independente nem por revisão humana das traduções.

### Verificação e produtividade da pesquisa · 2026-12-28

Um dos objetivos de expressar em código as verificações que podem ser repetidas é examinar com rigor mais perguntas de pesquisa com tempo e recursos computacionais limitados. Por isso, decidimos avaliar a produtividade em conjunto com o alcance da verificação e a capacidade de detectar erros.

O [exemplo da frase compartilhada](examples/shared-sentence/README.pt-BR.md) permite conferir como a média muda quando se exclui a comparação de uma frase consigo mesma ou quando se retira a própria frase. Aplicar duas regras aos mesmos dados não acrescenta observações independentes.

A comparação proposta aplica os mesmos critérios a perguntas de dificuldade semelhante. Registram-se o número de perguntas revisadas, os recursos computacionais utilizados e o tempo total, incluindo a revisão independente e as correções. Compara-se também a proporção de erros introduzidos deliberadamente que passam despercebidos. Cada pergunta conta uma única vez, mesmo que o cálculo seja repetido.

Ainda não se verificou se a escolha de modelos de IA e de níveis de esforço de raciocínio de acordo com cada função aumenta a produtividade.

A pessoa responsável pela pesquisa definiu o objetivo da avaliação. OpenAI Codex `gpt-6.3-astra` (`high`) propôs o procedimento de comparação, redigiu as cinco versões linguísticas e revisou o próprio trabalho. Este registro não passou por revisão independente nem por revisão humana das traduções.

### Documentação e índice · 2026-12-28

[README](README.pt-BR.md) · [INDEX](INDEX.pt-BR.md) · [documents.tsv](documents.tsv)

O pesquisador definiu o escopo da revisão editorial. O OpenAI Codex `gpt-6.3-astra` (`high`) editou as páginas iniciais e os índices temáticos em cinco idiomas e conferiu os caminhos dos arquivos e os resultados dos exemplos. Esta atualização passou apenas por verificação própria, sem revisão independente nem revisão humana das traduções. Os registros abaixo indicam o alcance da revisão de cada estudo. As verificações automáticas agora também conferem os links do índice.

### CI · 2026-12-27

O [programa de verificação](tools/check_public.py) executa os mesmos exemplos localmente e no [GitHub Actions](.github/workflows/public-checks.yml). No exemplo B de comparação de frases, com `off`, resta um par cuja média é 0. Com `drop`, não resta nenhum par e a média aparece como `NA`. Se esses valores forem trocados na linha B da tabela de resultados do exemplo da frase compartilhada em qualquer uma das cinco versões, a verificação falhará. A troca passa despercebida quando ocorre apenas no texto explicativo deste registro de pesquisa. O programa não abre links externos.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Implementou as verificações, redigiu as instruções em cinco idiomas e conferiu o próprio trabalho. Em outra sessão de IA com a mesma ferramenta, o mesmo modelo e o mesmo nível de raciocínio, as alterações foram aplicadas à versão publicada e foram verificadas localmente a reprodução dos exemplos, a detecção de erros, as tabelas e os links das cinco versões e a configuração do fluxo de trabalho. Na ocasião, a execução no GitHub ainda não havia sido verificada. Não houve revisão acadêmica ou linguística por pessoas.

### 04 · 2026-12-27

[O que muda quando uma frase cumpre duas funções?](examples/shared-sentence/README.pt-BR.md) · [check.py](examples/shared-sentence/check.py)

Quando uma frase descreve a pergunta de pesquisa e os dados, podemos excluir apenas o par que compara a frase com ela mesma ou retirá-la das duas listas. O exemplo calcula a média das similaridades de cosseno entre frases do mesmo artigo. Não mede a similaridade de textos concatenados, a vizinhança entre artigos, as diferenças nas contagens de citações recebidas nem efeitos causais. Não houve avaliações humanas independentes.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Cálculo, implementação do exemplo, documentação em cinco idiomas e verificações próprias. Outra conversa com a mesma configuração conferiu a análise de base.

Anthropic Claude Code · `claude-opus-5-6` · `high` — Revisou a análise de base. Nenhuma das duas revisões avaliou este exemplo ou as traduções para publicação. Não houve revisão acadêmica nem linguística por pessoas.

### 03 · 2026-12-27

Dois contraexemplos sintéticos distinguem o erro de estimação retrospectiva com base na similaridade média com todos os candidatos da escolha do vizinho. Comparamos a classificação pela pontuação esperada com a frequência de primeiros lugares nas distribuições. Também verificamos se a coincidência de sinais implica uma mudança no mesmo sentido em relação a uma referência comum. Não incluímos resultados empíricos.

[Mesmo erro, vizinhos diferentes](examples/mean-and-rank/README.pt-BR.md) · [check.py](examples/mean-and-rank/check.py)

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` realizou a análise, implementou os métodos, preparou os exemplos sintéticos e a documentação em cinco idiomas e fez as verificações internas. OpenAI Codex · `gpt-6.3-astra` · `ultra` responde pela coordenação do escopo da publicação e pelos testes de integração.

O mesmo revisor de IA, Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`, examinou a análise de base e depois a versão revisada. As mudanças posteriores, o novo código dos exemplos, as traduções e a preparação da versão pública passaram apenas por verificações internas. Não houve revisão acadêmica nem revisão das traduções por pessoas.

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
