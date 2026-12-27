# Excluir un par y eliminar una oración responden a preguntas distintas

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Supongamos que un artículo plantea su pregunta y describe los datos en una misma oración. La similitud del coseno de esa oración consigo misma es 1. ¿Cuánto sube la media por ese par? Los tres casos son sintéticos. No se usaron artículos reales ni resultados de modelos.

## Datos de entrada y cálculo

Para cada artículo se anotan las posiciones de las oraciones sobre la pregunta de investigación (Q) y los datos (D), sin repetir posiciones dentro de cada lista. Todos los pares entre las listas tienen el mismo peso. Con los vectores unitarios siguientes, el producto escalar equivale a la similitud del coseno. Las posiciones a y d tienen vectores idénticos.

```text
a = (1, 0)     b = (0, 1)     c = (3/5, 4/5)     d = (1, 0)
```

- `all` · Calcular la media de todos los pares.
- `off` · Excluir solo los pares con la misma posición en ambas listas.
- `drop` · Quitar las posiciones compartidas de ambas listas y calcular la media de los pares restantes.

Sean N el número total de pares, s el número de pares de posición idéntica y m la media de los demás pares. La identidad exige que quede al menos un par.

```text
N > s
all = (s + (N − s) × m) / N
all − off = (s / N) × (1 − m)
```

Si hay pares de posición idéntica y m es menor que 1, excluirlos necesariamente reduce la media. Lo que se mide es la magnitud del descenso. La fórmula no determina si fue un error asignar la oración a ambas funciones.

## Comprobación a mano

En A, Q contiene a,b y D contiene a,c. Los productos escalares son, en orden, 1, 3/5, 0 y 4/5. Al excluir solo (a,a) quedan tres pares. Al quitar a de ambas listas solo queda (b,c), con una media superior a la inicial. B distingue el cero observado de una media indefinida. En C, los vectores de posiciones distintas son idénticos y la media sigue siendo 1 al excluir el par de posición idéntica.

Cada celda indica la media y el número de pares n.

| case | all | off | drop |
|---|---|---|---|
| A | 3/5 (n=4) | 7/15 (n=3) | 4/5 (n=1) |
| B | 1/2 (n=2) | 0 (n=1) | NA (n=0) |
| C | 1 (n=2) | 1 (n=1) | NA (n=0) |

Ejecute el comando desde la raíz del repositorio con Python 3.10 o posterior. Solo se usa la biblioteca estándar. La comprobación falla si el resultado difiere del valor esperado.

```sh
python -B examples/shared-sentence/check.py
```

[cases.tsv](cases.tsv) · [check.py](check.py)

En la tabla delimitada por tabulaciones de la versión 1, case identifica el ejemplo. Las columnas question y data contienen posiciones separadas por comas. El sufijo `_n` indica cuántos pares quedan y `_mean` da la media como fracción irreducible o entero. NA indica que no quedan pares. Se rechazan las posiciones desconocidas y las repetidas dentro de una lista.

El ejemplo calcula la media de las similitudes del coseno entre oraciones de un mismo artículo. No mide la similitud de textos concatenados, la vecindad entre artículos, las diferencias de citas recibidas ni efectos causales. No hubo evaluaciones humanas independientes.

## Fuentes y alcance de la revisión

Ejemplo sintético 04 de Black Box et al. contributors. El código y los datos sintéticos se distribuyen bajo Apache-2.0, y las explicaciones y traducciones bajo CC BY 4.0. Indique el commit utilizado al citar.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Cálculo, programación del ejemplo, cinco versiones lingüísticas y comprobaciones propias. Otra conversación con la misma configuración comprobó el análisis de base.

Anthropic Claude Code · `claude-opus-5-6` · `high` — Revisó el análisis de base. Ninguna de las dos revisiones evaluó este ejemplo o sus traducciones para su publicación. No hubo revisión académica ni lingüística por personas.

[Black Box et al.](../../README.es.md) · [Registro de investigación](../../RESEARCH.md#es) · [Licencias](../../LICENSING.md#es) · [Cita](../../CITATION.cff)
