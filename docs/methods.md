# Black Box et al. · 연구 방법 / Methods

[한국어](#ko) · [English](#en) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="ko"></a>

## 한국어 · 연구 방법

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

[← README](../README.md)

<a name="en"></a>

## English · Methods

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

[← README](../README.en.md)

<a name="ja"></a>

## 日本語 · 研究方法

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
