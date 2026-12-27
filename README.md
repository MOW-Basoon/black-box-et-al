# Black Box et al.

**한국어** · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

한 논문이 같은 질문을 다룬 선행연구를 인용할 확률은 두 논문의 결론까지 비슷할 때 더 높을까?

Black Box et al.은 학술 문헌의 인용을 연구하는 독립적인 지식사회학 프로젝트다. 같은 논문 집합에서 관측한 인용망에 여러 의미 유사도망을 겹쳐 본다. 논문 전문을 하나의 벡터로 나타내는 방식과, 대규모 언어 모델(LLM)로 연구 질문·이론·방법·결론을 구분해 각각 벡터로 나타내는 방식을 비교한다.

모델이 두 논문을 가깝게 평가한 이유를 온전히 설명하기 어려워도, 어떤 관계가 여러 모델에서 일관되게 나타나고 어떤 관계가 입력에 따라 달라지는지는 검증할 수 있다. 이런 차이는 사회학적 상상력을 발휘할 출발점이다. 예를 들어 내용이 비슷한 논문들의 피인용 격차를 설명할 때, 독자가 논문에 접근할 기회와 학문 분야마다 다른 인용 관행을 어떻게 구별할 수 있을까?

**공개 범위** · [연구 설계](docs/methods.md#ko)와 합성 예제를 제공한다. 실증 분석 결과는 아직 공개하지 않았다.

## 합성 자료로 확인하는 인용 관계

저장소 최상위에서 Python 3.10 이상으로 실행한다. 표준 라이브러리만 사용한다.

```sh
python -B examples/minimal/check.py
```

예제에서 논문 A의 전체 참고문헌 목록에는 B만 있다. A와의 의미 유사도는 B가 0.61, C가 0.89로 주어져 있다.

- 인용 방향은 `A → B`다. B가 A로부터 인용 1회를 받는다.
- 유사도 순위는 C가 1위다. 목록이 불완전하면 A가 C를 인용했는지는 미확정으로 남긴다.

인용만으로 저자가 상대의 주장에 동의했다고 볼 수 없다. 유사도 순위와 인용 관계가 어긋났다는 사실만으로 차별이나 인과관계를 추론할 수도 없다.

## 같은 오차, 다른 이웃

평균 유사도가 같아도 가장 가까운 논문은 달라질까? [두 반례와 계산표](examples/mean-and-rank/README.md)에서 피인용 추정 오차와 이웃 순위를 따로 확인할 수 있다.

```sh
python -B examples/mean-and-rank/check.py
```

## 같은 문장을 두 번 쓰면 유사도는 어떻게 달라질까?

한 문장이 연구 질문과 자료를 모두 설명할 때, 자기 자신과의 비교 한 쌍을 빼는 방법과 그 문장을 양쪽에서 빼는 방법을 비교한다. [04 · 문장 하나를 빼는 것과 비교 한 쌍을 빼는 것은 다르다](examples/shared-sentence/README.md)

```sh
python -B examples/shared-sentence/check.py
```

## 연구 자료와 기여

[연구 방법](docs/methods.md#ko) · [자료 명세](docs/data.md#ko) · [연구 기록](RESEARCH.md#ko) · [인용 정보](CITATION.cff)

[기여 절차](CONTRIBUTING.md#ko) · [이용 조건](LICENSING.md#ko) · [라이선스](LICENSE) · [AI 작업 지침](AGENTS.md)

관련 저장소 · [wom-research](https://github.com/MOW-Basoon/wom-research) · [wom](https://github.com/MOW-Basoon/wom)

### 공개 예제와 문서 검사

저장소 최상위에서 `python -B tools/check_public.py`를 실행하면 합성 예제 세 개를 재현하고 다섯 언어의 표와 내부 링크를 확인할 수 있다.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — 검사 코드와 다섯 언어 안내를 작성하고 자체 검사했다. 같은 도구와 모델, 추론 수준을 사용한 별도 AI 검토자는 공개 기준판에 변경분을 합쳐 로컬에서 합성 예제 재현, 오류 검출, 다섯 언어의 표와 링크, 워크플로 구성을 확인했다. 검토 당시 GitHub에서의 실행은 미확인 상태였다. 사람의 학술 검토와 번역 감수는 없었다.

### [04](RESEARCH.md#ko) · 출처와 검토 범위

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — 산식·예제 구현, 다섯 언어 문서와 자체 검사. 같은 설정의 별도 대화에서 기초 분석을 검산했다.

Anthropic Claude Code · `claude-opus-5-6` · `high` — 기초 분석을 검토했다. 두 검토는 이 예제와 번역의 공개 심사가 아니다. 사람의 학술 검토와 번역 감수는 없었다.

### [03](RESEARCH.md#ko) · 기여와 검토 범위

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra`가 분석과 방법 구현을 맡고 합성 예제와 다섯 언어 문서를 작성해 자체 검사했다. OpenAI Codex · `gpt-6.3-astra` · `ultra`가 공개 범위 조율과 통합 검사를 맡는다.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`의 동일한 AI 검토자가 기초 분석과 그 수정안을 차례로 검토했다. 두 차례의 검토 뒤에 고친 설명과 새 합성 코드, 번역, 공개판 구성은 자체 검사만 거쳤다. 사람의 학술 검토와 번역 감수는 없었다.

<details>
<summary>이전 판본의 기여 기록</summary>

### [02](RESEARCH.md#ko) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

연구자가 비교 설계를 제안했다. 주 세션이 다섯 언어의 문서를 작성하고 예제와 링크를 검사했다. 같은 설정의 보조 세션 1개가 용어와 분석 단위를 대조했다. 자체 점검 단계로, 독립적인 학술 검토와 번역 감수는 아직 이루어지지 않았다.

### [01](RESEARCH.md#ko) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

주 세션이 저장소 설정, 예제 구현과 검사를 맡았다. 같은 설정의 보조 세션 1개가 다섯 언어의 README를 작성했다. 독립적인 학술 검토와 번역 감수는 아직 이루어지지 않았다.

</details>
