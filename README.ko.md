# Black Box et al.

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**여러 논문이 같은 결론을 내렸다. 어떤 자료를 함께 인용했을까? 각 논문이 독립적으로 얻은 증거도 있을까?**

Black Box et al.은 논문 사이의 관계를 연구하는 지식사회학 프로젝트다. 한 논문이 다른 논문을 인용했을 때 두 논문을 연결하면 인용망이 된다. 내용이 비슷한 논문끼리 연결하면 의미망이 된다. 서로 인용하지 않은 두 논문도 비슷한 질문을 던졌다면 의미망에서 가까울 수 있다.

논문 전체를 비교할 때와 연구 질문만 비교할 때, 서로 비슷한 논문의 조합이 어떻게 달라질까? 설계안에서는 같은 논문들을 대상으로 언어 모델을 써서 연구 질문·이론·방법·결론을 찾아낸다. 네 항목별로 의미망을 하나씩 그리고 논문 전체를 바탕으로도 하나를 그린 뒤, 각각을 인용망과 대조한다. 세 번째 층으로는 한 논문이 선행연구의 어느 부분을 어떻게 활용했는지 보여 주는 인용 기능망을 설계하고 있다.

공개 자료는 연구 설계와 합성 예제다. 실증 분석 결과는 아직 공개하지 않았다.

[전체 목록](INDEX.ko.md) · [documents.tsv](documents.tsv)

**블랙박스를 무서워하지 말고 블랙박스들로 탑을 쌓자.**

같은 질문을 던진 두 논문이 전혀 다른 방법으로 답을 구하기도 한다. 그 두 논문은 연구 질문을 기준으로 그린 의미망에서는 가까이, 방법을 기준으로 그린 의미망에서는 멀리 놓일 수 있다. 같은 대목을 읽혀도 모델이 달라지면 가까운 이웃이 바뀔 수 있다.

이렇게 얻은 의미망을 하나씩 겹쳐 본다. 여러 망에서 거듭 이웃이 된 두 논문은 무엇을 공유할까? 단 하나의 망에서만 가까워졌다면, 그 망은 무엇을 읽어 냈을까?

<a id="metasociology-연구-프로그램--34"></a>

## Metasociology의 세 번째 갈래

wom에서는 결론이 어떤 가정에 기대는지 묻고, 여기서는 후속 논문이 그 결론을 어떻게 인용했는지 묻는다. 예컨대 ‘처벌이 잘못을 줄였다’는 결론을 논거로 썼을까, 그대로 되풀이했을까, 반박했을까? 인용 기능망은 이런 차이를 기록하려는 설계안이다. 증거가 서로 독립적인지 판단하려면 각 논문이 어떤 원자료를 썼는지도 대조해야 한다. 그 절차는 공개한 설계안에 아직 없다.

같은 결론을 인용한 여러 논문이 처벌을 강화하는 근거로 쓰였다고 하자. 그 뒤에도 사람들은 자기 잘못을 예전만큼 선뜻 인정할까? 이 질문이 네 번째 갈래인 Words & Conditions로 이어진다.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ko.md) · [wom 문제](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ko.md) · [wom-research의 꼭지별 안내](https://github.com/Metasociology/wom-research/blob/main/INDEX.ko.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.ko.md) · [wom](https://github.com/Metasociology/wom/blob/main/README.ko.md) · **Black Box et al.** · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.ko.md)

[편집·검토 기록](RESEARCH.md#ko)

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
<summary>설계안 공개 당시의 기여와 검토 범위</summary>

OpenAI Codex `gpt-6.3-astra` 기여 범위는 구상 자문과 공개 범위 확인(`ultra`), 원전 대조·설계 문서 작성·다섯 언어 번역 및 자체 검사(`high`), 조율과 버전 관리 담당(`medium`)이다. 자문은 독립 검토에 해당하지 않는다. 같은 모델의 별도 검토자(`ultra`)는 사전 반례 점검, 원전 대조와 고정 문안 검토를 맡는다. 이번 판은 사람 감수와 Claude 검토를 거치지 않았다.

</details>

- [연구 방법](docs/methods.md#ko)
- [자료 명세](docs/data.md#ko)
- [같은 오차, 다른 이웃](examples/mean-and-rank/README.ko.md)
- [문장 하나를 빼는 것과 비교 한 쌍을 빼는 것은 다르다](examples/shared-sentence/README.ko.md)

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

[초기 첫 화면과 색인](RESEARCH.md#ko) · OpenAI Codex `gpt-6.3-astra` (`high`) · 별도 검토 없음

연구자의 결정으로 저장소를 Metasociology로 옮겼다. OpenAI Codex `gpt-6.3-astra` (`ultra`)가 이전과 주소·인용 정보 갱신, 다섯 언어 문서 수정 및 자체 점검을 맡았다. 같은 설정의 보조 세션이 이전 전 링크를 조사했다. 연구 결과는 그대로다.

</details>
