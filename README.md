# Black Box et al.

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

같은 논문 집합에서 인용망과 여러 의미 유사도망을 비교하는 지식사회학 연구다. 논문 전문으로 구한 유사도와 언어 모델로 구분한 연구 질문·이론·방법·결론별 유사도가 인용 관계와 어떻게 달라지는지 살펴본다. 세 번째 층으로, 인용한 논문이 선행연구의 무엇을 어떻게 쓰는지 기록하는 인용 기능망을 설계하고 있다.

공개 자료는 연구 설계와 합성 예제다. 실증 분석 결과는 아직 공개하지 않았다.

[전체 목록](INDEX.md) · [documents.tsv](documents.tsv)

## Metasociology 연구 프로그램 · 3/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.md) · 사회과학 논문의 측정 규칙을 여러 언어로 구현하고 같은 입력에서 결과가 달라지는 조건을 확인한다.
2. [wom](https://github.com/Metasociology/wom/blob/main/README.md) · 판단을 다시 검토할 수 있도록 측정과 추론의 전제, 결론과 근거를 함께 기록하는 언어를 설계한다.
3. **Black Box et al.** · 논문의 인용 관계와 의미 유사도를 비교하고, 인용 문맥에서 어떤 해석을 뒷받침할 수 있는지 연구한다.
4. [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.md) · 사람이 말하고 쓰는 방식에 영향을 미치는 심리적·사회적 조건과 그 상호작용을 연구한다.

[연구 간 연결과 편집·검토 범위](RESEARCH.md#ko)

## 예제

논문 A는 B를 인용했다(`A → B`). A와의 유사도는 B가 0.61, C가 0.89다. 두 점수는 예제에 주어진 값이다.

저장소 최상위에서 Python 3.12로 실행한다.

```sh
python -B examples/minimal/check.py
```

두 경우 모두 A와 가장 유사한 논문은 C다. 참고문헌 목록이 완전하면 A가 C를 인용하지 않았다고 판정한다(`absent`). 목록이 불완전하면 판단을 보류한다(`unknown`).

인용만으로 저자의 동의 여부를 판단할 수 없다. 유사도 순위와 인용 관계의 차이만으로 배제의 원인을 알 수도 없다.

[Python](examples/minimal/check.py) · [input.json](examples/minimal/input.json)

## 연구 자료

[인용 기능망 · 설계안](docs/methods.md#ko) — 논문 A가 B의 방법을 쓰면서 B의 결론은 반박한다면, 두 논문은 어떤 점에서 가까울까?

<details>
<summary>설계안 기여와 검토 범위</summary>

OpenAI Codex `gpt-6.3-astra` 기여 범위는 구상 자문과 공개 범위 확인(`ultra`), 원전 대조·설계 문서 작성·다섯 언어 번역 및 자체 검사(`high`), 조율과 버전 관리 담당(`medium`)이다. 자문은 독립 검토에 해당하지 않는다. 같은 모델의 별도 검토자(`ultra`)는 사전 반례 점검, 원전 대조와 고정 문안 검토를 맡는다. 이번 판은 사람 감수와 Claude 검토를 거치지 않았다.

</details>

- [연구 방법](docs/methods.md#ko)
- [자료 명세](docs/data.md#ko)
- [같은 오차, 다른 이웃](examples/mean-and-rank/README.md)
- [문장 하나를 빼는 것과 비교 한 쌍을 빼는 것은 다르다](examples/shared-sentence/README.md)

## 기록과 기여

[연구 기록과 AI 기여](RESEARCH.md#ko) · [인용](CITATION.cff) · [기여 방법](CONTRIBUTING.md#ko) · [이용 조건](LICENSING.md#ko) · [LICENSE](LICENSE) · [AI 작업 지침](AGENTS.md)

<details>
<summary>예제와 검사</summary>

```sh
python -B examples/mean-and-rank/check.py
python -B examples/shared-sentence/check.py
```

모든 예제 실행

```sh
python -B tools/check_public.py
```

</details>

<details>
<summary>기존 연구의 AI 기여</summary>

[기존 연구의 AI 기여](RESEARCH.md#ko) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — 검사 코드와 다섯 언어 안내를 작성하고 자체 검사했다. 같은 도구와 모델, 추론 수준을 사용한 별도 AI 검토자는 공개 기준판에 변경분을 합쳐 로컬에서 합성 예제 재현, 오류 검출, 다섯 언어의 표와 링크, 워크플로 구성을 확인했다. 검토 당시 GitHub에서의 실행은 미확인 상태였다. 사람의 학술 검토와 번역 감수는 없었다.

[첫 화면과 색인](RESEARCH.md#ko) · OpenAI Codex `gpt-6.3-astra` (`high`) · 별도 검토 없음

연구자의 결정으로 저장소를 Metasociology로 옮겼다. OpenAI Codex `gpt-6.3-astra` (`ultra`)가 이전과 주소·인용 정보 갱신, 다섯 언어 문서 수정 및 자체 점검을 맡았다. 같은 설정의 보조 세션이 이전 전 링크를 조사했다. 연구 결과는 그대로다.

</details>
