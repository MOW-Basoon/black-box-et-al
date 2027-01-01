# Black Box et al.

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Varios artículos llegan a la misma conclusión. ¿Qué fuentes tienen en común? ¿Aporta cada uno pruebas independientes?**

Black Box et al. es un proyecto de sociología del conocimiento que estudia las relaciones entre artículos científicos. En una red de citas conectamos dos artículos cuando uno cita al otro. En una red semántica los conectamos por la semejanza de sus contenidos. Dos artículos que plantean preguntas parecidas pueden quedar cerca en la red semántica aunque ninguno cite al otro.

¿Qué artículos se parecen al comparar sus textos completos y cómo cambian los pares si comparamos solo las preguntas de investigación? Proponemos usar modelos de lenguaje para identificar las preguntas, las teorías, los métodos y las conclusiones de cada artículo. Con el mismo conjunto de artículos, la idea es construir una red semántica para cada uno de esos cuatro elementos y otra para los textos completos, y contrastar cada red con la de citas. Estamos diseñando una tercera capa, la red de funciones de las citas, para mostrar qué parte de un trabajo anterior utiliza cada artículo y cómo.

Se publican el diseño del estudio y ejemplos sintéticos. Los resultados empíricos aún no se han publicado.

[Índice completo](INDEX.es.md) · [documents.tsv](documents.tsv)

**No tengamos miedo de las cajas negras. Construyamos una torre con ellas.**

Dos artículos que plantean la misma pregunta pueden buscar la respuesta con métodos completamente distintos. En una red semántica trazada a partir de las preguntas de investigación, esos dos artículos pueden quedar cerca el uno del otro y, en una red trazada a partir de los métodos, muy lejos. Incluso si los modelos leen los mismos pasajes, los vecinos más cercanos pueden cambiar de un modelo a otro.

Superponemos estas redes semánticas una a una. ¿Qué comparten dos artículos que aparecen una y otra vez como vecinos en varias de ellas? Si solo quedan cerca en una, ¿qué detectó esa red?

<a id="programa-de-investigación-metasociology--34"></a>

## Tercera línea de investigación de Metasociology

En wom preguntamos en qué supuestos se apoya una conclusión. Aquí examinamos cómo la citan otros artículos. ¿Usan como premisa la afirmación de que las sanciones redujeron las faltas, se limitan a repetirla o la cuestionan? La red de funciones de las citas que proponemos permitiría registrar estas diferencias. Para evaluar si las pruebas son independientes también hay que comparar los datos de origen de cada estudio. El diseño publicado aún no especifica cómo hacerlo.

Supongamos que varios artículos citan la misma conclusión y que las autoridades se basan en ellos para endurecer las sanciones. ¿Seguiría siendo igual de probable que una persona admitiera su falta? Esta pregunta nos lleva a Words & Conditions, la cuarta línea de investigación.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.es.md) · [El problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.es.md) · [Temas de wom-research](https://github.com/Metasociology/wom-research/blob/main/INDEX.es.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.es.md) · [wom](https://github.com/Metasociology/wom/blob/main/README.es.md) · **Black Box et al.** · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.es.md)

[Registro de edición y revisión](RESEARCH.md#es)

## Ejemplo

El artículo A cita a B (`A → B`). El ejemplo asigna a B y C una similitud con A de 0,61 y 0,89, respectivamente.

Ejecuta el ejemplo desde la raíz del repositorio con Python 3.12.

```sh
python -B examples/minimal/check.py
```

En ambos casos, C es el artículo más similar a A. Si la lista de referencias está completa, se descarta que A cite a C (`absent`). Si está incompleta, se desconoce si lo cita (`unknown`).

Una cita por sí sola no demuestra acuerdo. La diferencia entre el orden de similitud y las citas tampoco explica por qué se omitió un artículo.

[Python](examples/minimal/check.py) · [input.json](examples/minimal/input.json)

## Estudios

[Red de funciones de las citas · Propuesta de diseño](docs/methods.md#es) — Si el artículo A utiliza el método de B y a la vez rebate su conclusión, ¿en qué se parecen?

<details>
<summary>Contribuciones y revisión al publicarse la propuesta</summary>

OpenAI Codex `gpt-6.3-astra` participó en el asesoramiento sobre el diseño y el alcance de la publicación (`ultra`), el cotejo de fuentes, la redacción, las cinco versiones lingüísticas y las comprobaciones propias (`high`), y se encarga de la coordinación y el control de versiones (`medium`). El asesoramiento no constituye una revisión independiente. La revisión a cargo de otra instancia del mismo modelo (`ultra`) abarca la comprobación previa de contraejemplos, el cotejo de fuentes primarias y el examen del texto fijado. Esta versión no ha pasado por revisión humana ni por una revisión de Claude.

</details>

- [Métodos](docs/methods.md#es)
- [Especificación de los datos](docs/data.md#es)
- [El mismo error con vecinos distintos](examples/mean-and-rank/README.es.md)
- [Excluir un par y eliminar una oración responden a preguntas distintas](examples/shared-sentence/README.es.md)

## Créditos y contribuciones

[Registro de investigación y contribuciones de la IA](RESEARCH.md#es) · [Cómo citar](CITATION.cff) · [Cómo contribuir](CONTRIBUTING.md#es) · [Licencias](LICENSING.md#es) · [LICENSE](LICENSE) · [Instrucciones para agentes](AGENTS.md)

<details>
<summary>Ejemplos y comprobaciones</summary>

```sh
python -B examples/mean-and-rank/check.py
python -B examples/shared-sentence/check.py
```

Ejecutar todos los ejemplos

```sh
python -B tools/check_public.py
```

</details>

<details>
<summary>Contribuciones de la IA a los estudios previos</summary>

[Contribuciones de la IA a los estudios previos](RESEARCH.md#es) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Implementó las comprobaciones, redactó las instrucciones en cinco idiomas y verificó su propio trabajo. En otra sesión de IA con la misma herramienta, el mismo modelo y el mismo nivel de razonamiento se aplicaron los cambios a la versión publicada y se verificaron en local la reproducción de los ejemplos, la detección de errores, las tablas y los enlaces de las cinco versiones y la configuración del flujo de trabajo. En ese momento aún no se había comprobado la ejecución en GitHub. No hubo revisión académica ni lingüística por parte de personas.

[Portada e índice originales](RESEARCH.md#es) · OpenAI Codex `gpt-6.3-astra` (`high`) · Sin revisión independiente

Por decisión de la persona responsable de la investigación, se transfirió el repositorio a Metasociology. OpenAI Codex `gpt-6.3-astra` (`ultra`) realizó la transferencia, actualizó los enlaces y los datos de citación, editó las cinco versiones y efectuó comprobaciones propias. Una sesión de apoyo con la misma configuración examinó los enlaces antes del traslado. Los resultados de investigación no han cambiado.

</details>
