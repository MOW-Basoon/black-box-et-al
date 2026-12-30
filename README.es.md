# Black Box et al.

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Este proyecto de sociología del conocimiento compara la red de citas con varias redes de similitud semántica para los mismos artículos. Se compara la similitud del texto completo con la de las preguntas de investigación, las teorías, los métodos y las conclusiones que distinguen los modelos de lenguaje. Se está diseñando una tercera capa, la red de funciones de las citas, para registrar qué partes de un trabajo previo retoma cada artículo y cómo las trata.

Se publican el diseño del estudio y ejemplos sintéticos. Los resultados empíricos aún no se han publicado.

[Índice completo](INDEX.es.md) · [documents.tsv](documents.tsv)

## Programa de investigación Metasociology · 3/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.es.md) · Reproducir en varios lenguajes las reglas de medición de artículos de ciencias sociales e identificar cuándo los mismos datos producen resultados distintos.
2. [wom](https://github.com/Metasociology/wom/blob/main/README.es.md) · Diseñar un lenguaje que permita revisar el razonamiento al registrar los supuestos de la medición y la inferencia junto con las conclusiones y sus fundamentos.
3. **Black Box et al.** · Comparar las relaciones de citación entre artículos con su similitud semántica y examinar qué interpretaciones respalda el contexto de una cita.
4. [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.es.md) · Investigar cómo interactúan las condiciones psicológicas y sociales que influyen en la manera de hablar y escribir.

[Relación entre los estudios y alcance de la revisión editorial](RESEARCH.md#es)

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
<summary>Contribuciones y revisión de la propuesta</summary>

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

[Página de inicio e índice](RESEARCH.md#es) · OpenAI Codex `gpt-6.3-astra` (`high`) · Sin revisión independiente

Por decisión de la persona responsable de la investigación, se transfirió el repositorio a Metasociology. OpenAI Codex `gpt-6.3-astra` (`ultra`) realizó la transferencia, actualizó los enlaces y los datos de citación, editó las cinco versiones y efectuó comprobaciones propias. Una sesión de apoyo con la misma configuración examinó los enlaces antes del traslado. Los resultados de investigación no han cambiado.

</details>
