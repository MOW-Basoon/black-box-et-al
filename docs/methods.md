# Black Box et al. · 연구 방법 / Methods

[한국어](#ko) · [English](#en) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="ko"></a>

## 한국어 · 연구 방법

논문별 피인용 횟수를 비교하려면 출판 시기, 분야, 인용 관찰 기간과 후보 문헌의 범위를 먼저 정해야 한다. 인용한 문헌에서 인용된 문헌으로 향하는 관계와 두 문헌의 의미 유사도를 별도로 기록한다. 상위 k개 이웃만 고르면 원래 유사도가 대칭이어도 이웃 관계는 비대칭일 수 있다.

분석 전에 초록과 전문 중 어느 쪽을 쓰는지, 언어, 모델 판본, 학습에 인용 정보를 사용했는지, 동점 처리 기준을 밝힌다. 인용 정보로 학습한 모델의 결과에는 학습에 사용한 관계가 반영될 수 있다. 비교 조건을 바꿔도 차이가 유지되는지 점검한다. 피인용 횟수의 차이만으로 연구의 질이나 차별을 판정할 수 없다.

[SPECTER2](https://github.com/allenai/SPECTER2/blob/fac1cb0940fe7bd3c0db00973f6889ca0b481b63/README.md) · [Ciotti et al.](https://arxiv.org/abs/1511.07643) · [01](../RESEARCH.md#ko)

[← README](../README.md)

<a name="en"></a>

## English · Methods

Comparing citation counts requires a publication cohort, field, citation window and eligible set of papers. Record directed links from citing to cited work separately from semantic similarity. Selecting the top k neighbors can yield asymmetric neighborhoods even when similarity is symmetric.

Specify abstract or full text, language, model revision, use of citation links in training and treatment of ties. Models trained on citations may reproduce relationships supplied during training. Test whether differences persist across these choices. Differences in citation counts alone cannot establish research quality or discrimination.

[SPECTER2](https://github.com/allenai/SPECTER2/blob/fac1cb0940fe7bd3c0db00973f6889ca0b481b63/README.md) · [Ciotti et al.](https://arxiv.org/abs/1511.07643) · [01](../RESEARCH.md#en)

[← README](../README.en.md)

<a name="ja"></a>

## 日本語 · 研究方法

被引用回数を比較する前に、発表時期、分野、引用の観察期間、対象文献の範囲を定める。引用する文献から引用される文献への有向関係と意味的類似度を別々に記録する。類似度が対称でも上位k件だけを近傍に選ぶと近傍関係は非対称になり得る。

抄録と全文のどちらを使うか、言語、モデルの版、学習での引用情報の利用、同順位の扱いを明記する。引用情報で学習したモデルには学習時の関係が反映され得る。条件を変えても差が残るかを検討する。被引用回数の差だけでは研究の質や差別の有無は判断できない。

[SPECTER2](https://github.com/allenai/SPECTER2/blob/fac1cb0940fe7bd3c0db00973f6889ca0b481b63/README.md) · [Ciotti et al.](https://arxiv.org/abs/1511.07643) · [01](../RESEARCH.md#ja)

[← README](../README.ja.md)

<a name="es"></a>

## Español · Métodos

Antes de comparar las citas recibidas, defínanse la cohorte de publicación, el campo, la ventana de citación y el conjunto de artículos admisibles. Regístrese por separado el vínculo dirigido del artículo citante al citado y la similitud semántica. Elegir solo los k vecinos más próximos puede producir relaciones asimétricas incluso con una medida simétrica.

Especifíquense el uso de resúmenes o textos completos, el idioma, la versión del modelo, el uso de citas en el entrenamiento y el tratamiento de los empates. El modelo puede reproducir relaciones de citación usadas en su entrenamiento. Hay que evaluar si las diferencias persisten al cambiar estas decisiones. La diferencia de citas por sí sola no permite determinar la calidad ni demostrar discriminación.

[SPECTER2](https://github.com/allenai/SPECTER2/blob/fac1cb0940fe7bd3c0db00973f6889ca0b481b63/README.md) · [Ciotti et al.](https://arxiv.org/abs/1511.07643) · [01](../RESEARCH.md#es)

[← README](../README.es.md)

<a name="pt-br"></a>

## Português (Brasil) · Métodos

Antes de comparar as citações recebidas, defina a coorte de publicação, a área, a janela de citação e o conjunto de artigos elegíveis. Registre separadamente o vínculo dirigido do artigo citante ao citado e a similaridade semântica. Ao selecionar apenas os k vizinhos mais próximos, a relação de vizinhança pode ser assimétrica mesmo que a medida seja simétrica.

Especifique o uso de resumos ou textos completos, o idioma, a versão do modelo, o uso de citações no treinamento e o tratamento dos empates. O modelo pode reproduzir relações de citação usadas no treinamento. Avalie se as diferenças persistem quando essas escolhas variam. A diferença de citações por si só não determina a qualidade da pesquisa nem comprova discriminação.

[SPECTER2](https://github.com/allenai/SPECTER2/blob/fac1cb0940fe7bd3c0db00973f6889ca0b481b63/README.md) · [Ciotti et al.](https://arxiv.org/abs/1511.07643) · [01](../RESEARCH.md#pt-br)

[← README](../README.pt-BR.md)
