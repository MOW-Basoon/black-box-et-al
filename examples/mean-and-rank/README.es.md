# El mismo error con vecinos distintos

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · **Español** · [Português (Brasil)](README.pt-BR.md)

Dos estimaciones del número de citas recibidas pueden tener el mismo error aunque cambie el artículo más cercano. Un artículo también puede encabezar la clasificación por puntuación media sin quedar nunca primero en las clasificaciones individuales. Examinamos ambos casos por separado con un artículo de referencia ficticio y tres candidatos, X, Y y Z.

Ejecute este comando desde la raíz del repositorio con Python 3.10 o posterior. El [código de verificación](check.py) genera los datos con la biblioteca estándar. No utiliza artículos reales ni modelos de lenguaje. Las tres pruebas comprueban el error y la elección del vecino, el orden en que se calcula la media y se establece la clasificación, y los empates en primer lugar.

```sh
python -B examples/mean-and-rank/check.py
```

## Qué se pierde al calcular la media

Durante el mismo periodo de observación, el artículo de referencia recibe 2 citas y los candidatos X, Y y Z reciben 0, 1 y 5, respectivamente. El artículo de referencia queda fuera del conjunto de candidatos. Solo cambian las puntuaciones de similitud.

| Asignación | X | Y | Z | Media | Primer puesto | Diferencia de citas recibidas |
|---|---:|---:|---:|---:|---|---:|
| A | 0,9 | 0,5 | 0,1 | 0,5 | X | +2 |
| B | 0,1 | 0,5 | 0,9 | 0,5 | Z | −3 |

Con un vecino, restamos del número de citas recibidas por el artículo de referencia las que recibió el primer clasificado. Con varios vecinos, restamos la media de sus recuentos. Aquí la diferencia pasa de `2 − 0 = +2` a `2 − 5 = −3`.

Sea $n$ el número de candidatos, $s_j$ la similitud con el candidato $j$, $y$ el número de citas recibidas por el artículo de referencia, $N_k$ el conjunto de sus $k$ vecinos más cercanos. El número de citas recibidas por el candidato se representa con $y_j$. Aquí $k=1$.

$$
m=\frac{1}{n}\sum_{j=1}^{n}s_j,\qquad \Delta_k=y-\frac{1}{k}\sum_{j\in N_k}y_j
$$

En el primer ejemplo no hay empates y se seleccionan exactamente $k$ artículos. Si conservamos a todos los que empatan en primer lugar como en la regla del segundo ejemplo, para calcular la diferencia dividimos por el número real de artículos seleccionados, $|N|$, donde $N$ es el conjunto elegido. Si X y Z empatan en primer lugar, la diferencia es de `2 − (0 + 5)/2 = −0,5` citas.

La regla lineal fija $\hat z=2m$ solo utiliza la similitud media $m$ con todos los candidatos. Da 1 en ambas filas. El valor observado es $z=\ln(1+y)$, donde $y$ es el número de citas recibidas, incluido el cero. El error absoluto $|z-\hat z|=|\ln(3)-1|$ es aproximadamente 0,0986 en ambos casos. La media de estos errores entre artículos es el error absoluto medio. Elegimos el coeficiente para ilustrar el cálculo. Este error por sí solo no permite validar la elección de vecinos.

En la primera fila, en escala logarítmica, tanto el valor del vecino X, 0, como la estimación lineal, 1, quedan por debajo del valor observado. La media de los logaritmos de los candidatos, $\ln(12)/3$, queda entre ambos. Al restar cada estimación del valor observado se obtiene el mismo signo, aunque las estimaciones se desvían en sentidos opuestos respecto de una referencia común.

## ¿Quién queda primero si antes se promedian las puntuaciones?

En otro ejemplo calculamos la similitud del coseno mediante el producto escalar de vectores unitarios. Cada coordenada representa un término. Los dos primeros aparecen en dos candidatos cada uno y el tercero en uno solo. En el vector de referencia damos el mismo peso a las dos formas de asignar 1 y 0 a las coordenadas con la misma frecuencia documental. Incluimos la asignación original.

`X = (1, 0, 0)` · `Y = (0, 1, 0)` · `Z = (2/3, 2/3, 1/3)`

| Vector de referencia | X | Y | Z | Primer puesto |
|---|---:|---:|---:|---|
| `(1, 0, 0)` | 1 | 0 | 2/3 | X |
| `(0, 1, 0)` | 0 | 1 | 2/3 | Y |
| **Puntuación esperada** | 1/2 | 1/2 | 2/3 | **Z** |

X e Y quedan primeros una vez cada uno. Z nunca queda primero, pero ocupa en solitario el primer puesto si promediamos las puntuaciones antes de ordenar. La puntuación esperada y la proporción de asignaciones en que el candidato queda primero responden a preguntas distintas. En caso de empate conservamos a todos los primeros clasificados.

Sea $s_{bj}$ la puntuación del candidato $j$ en la asignación $b$. Calculamos estas dos cantidades sobre $B$ asignaciones equiprobables. La expresión de la derecha incluye los empates en primer lugar.

$$
\bar{s}_j=\frac{1}{B}\sum_{b=1}^{B}s_{bj},\qquad p_j=\frac{1}{B}\sum_{b=1}^{B}\mathbf{1}\{s_{bj}=\max_{\ell}s_{b\ell}\}
$$

$(p_X,p_Y,p_Z)=(1/2,1/2,0)$

## Cálculos que conviene distinguir en un estudio empírico

Mantenemos fijos los vecinos de cada red. Cada vez que redistribuimos los recuentos de citas entre los artículos, aplicamos la misma asignación a todas las redes. Así, en cada asignación, un artículo presente en varias redes conserva el mismo recuento en todas ellas. Al calcular la proporción de movimientos opuestos entre los casos con el mismo signo, usamos como denominador el número de coincidencias de signo en cada asignación. Si es cero, la proporción queda sin definir. También distinguimos entre excluir un periodo completo al estimar y excluirlo solo al evaluar estimaciones ya fijadas.

Las comprobaciones de esta sección forman parte del diseño de investigación. Los ejemplos sintéticos no determinan qué referencias se citaron, por qué se eligieron ni qué vecino es más próximo por su contenido.

## Edición 03 · Contribuciones y alcance de la revisión

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` realizó el análisis, implementó los métodos, preparó los ejemplos sintéticos y la documentación en cinco idiomas y efectuó las comprobaciones internas. OpenAI Codex · `gpt-6.3-astra` · `ultra` se encarga de coordinar el alcance de la publicación y las pruebas de integración.

Un mismo revisor de IA, Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`, examinó primero el análisis de base y después su versión revisada. Los cambios posteriores, el nuevo código de los ejemplos, las traducciones y la preparación de la versión pública solo pasaron controles internos. No ha habido revisión académica ni lingüística por parte de personas.

[← Black Box et al.](../../README.es.md) · [Registro de investigación](../../RESEARCH.md#es) · [Métodos](../../docs/methods.md#es) · [Condiciones de uso](../../LICENSING.md#es)
