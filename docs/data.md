# Black Box et al. · 자료 명세 / Data specification

[한국어](#ko) · [English](#en) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="ko"></a>

## 한국어 · 자료 명세

모든 값은 가상이다. A가 인용할 수 있는 선행 문헌은 B와 C뿐이다. `observed`는 확인된 인용 대상 목록이다. `complete`가 참이면 미수록은 `absent`, 거짓이면 `unknown`이다. 확인된 대상은 항상 `cited`다. `similarity_to_A`는 미리 정한 코사인 유사도이며 `nearest`에는 최고점인 문헌을 동점까지 모두 담는다. 예제에서는 모델을 호출하지 않는다.

[input.json](../examples/minimal/input.json) · [check.py](../examples/minimal/check.py) · [01](../RESEARCH.md#ko)

[← README](../README.md)

<a name="en"></a>

## English · Data specification

All values are synthetic. Only B and C precede A in this example. `observed` lists known references. An unlisted candidate is `absent` when `complete` is true and `unknown` otherwise. Observed references are always `cited`. `similarity_to_A` supplies fixed cosine scores. `nearest` includes every paper tied for the highest score. The example makes no model calls.

[input.json](../examples/minimal/input.json) · [check.py](../examples/minimal/check.py) · [01](../RESEARCH.md#en)

[← README](../README.en.md)

<a name="ja"></a>

## 日本語 · データ仕様

値はすべて架空のもので、Aに先行する文献はBとCのみとする。`observed`は確認済みの引用先を示す。未掲載の場合、`complete`が真なら`absent`、偽なら`unknown`となる。確認済みの引用先は常に`cited`である。`similarity_to_A`には所与のコサイン類似度を使い、`nearest`には最高得点の文献を同点も含めてすべて記録する。モデルは呼び出さない。

[input.json](../examples/minimal/input.json) · [check.py](../examples/minimal/check.py) · [01](../RESEARCH.md#ja)

[← README](../README.ja.md)

<a name="es"></a>

## Español · Especificación de los datos

Los datos son sintéticos. Solo B y C preceden a A. `observed` contiene las referencias confirmadas. Una referencia que no figure en la lista se marca como `absent` si `complete` es verdadero y como `unknown` en caso contrario. Las referencias observadas siempre se marcan como `cited`. `similarity_to_A` contiene valores fijos de similitud del coseno. `nearest` incluye todos los artículos que comparten el valor máximo. El ejemplo no ejecuta ningún modelo.

[input.json](../examples/minimal/input.json) · [check.py](../examples/minimal/check.py) · [01](../RESEARCH.md#es)

[← README](../README.es.md)

<a name="pt-br"></a>

## Português (Brasil) · Especificação dos dados

Os dados são sintéticos. Apenas B e C antecedem A. `observed` contém as referências confirmadas. Uma referência fora da lista recebe `absent` se `complete` for verdadeiro e `unknown` em caso contrário. As referências observadas sempre recebem `cited`. `similarity_to_A` contém valores fixos de similaridade de cosseno. `nearest` inclui todos os artigos empatados na pontuação máxima. O exemplo não executa nenhum modelo.

[input.json](../examples/minimal/input.json) · [check.py](../examples/minimal/check.py) · [01](../RESEARCH.md#pt-br)

[← README](../README.pt-BR.md)
