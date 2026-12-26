# Black Box et al.

**한국어** · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

같은 시기에 발표된 논문을 같은 기간 동안 관찰할 때, 내용이 유사한 논문들 사이에서 피인용 횟수는 얼마나 차이 나는가?

Black Box et al.은 논문 간 인용 관계와 의미 유사도를 비교하는 독립 연구 프로젝트다. 현재 연구 방법과 오픈소스 분석 도구를 설계하고 있다. 공개된 실증 결과는 없다.

## 합성 자료로 확인하는 인용 관계

저장소 최상위에서 Python 3.10 이상으로 실행한다. 표준 라이브러리만 사용한다.

```sh
python -B examples/minimal/check.py
```

예제에서 논문 A의 전체 참고문헌 목록에는 B만 있다. A와의 의미 유사도는 B가 0.61, C가 0.89로 주어져 있다.

- 인용 방향은 `A → B`다. B가 A로부터 인용 1회를 받는다.
- 유사도 순위는 C가 1위다. 목록이 불완전하면 A가 C를 인용했는지는 미확정으로 남긴다.

인용만으로 저자가 상대의 주장에 동의했다고 볼 수 없다. 유사도 순위와 인용 관계가 어긋났다는 사실만으로 차별이나 인과관계를 추론할 수도 없다.

## 연구 자료와 기여

[연구 방법](docs/methods.md#ko) · [자료 명세](docs/data.md#ko) · [연구 기록](RESEARCH.md#ko) · [인용 정보](CITATION.cff)

[기여 절차](CONTRIBUTING.md#ko) · [이용 조건](LICENSING.md#ko) · [라이선스](LICENSE) · [AI 작업 지침](AGENTS.md)

관련 저장소 · [wom-research](https://github.com/MOW-Basoon/wom-research) · [wom](https://github.com/MOW-Basoon/wom)

### [01](RESEARCH.md#ko) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

주 세션이 저장소 설정, 예제 구현과 검사를 맡았다. 같은 설정의 보조 세션 1개가 다섯 언어의 README를 작성했다. 독립적인 학술 검토와 번역 감수는 아직 이루어지지 않았다.
