# Black Box et al.

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · **Español** · [Português (Brasil)](README.pt-BR.md)

Entre los estudios previos que plantean la misma pregunta que un artículo, ¿es más probable que este cite los que llegan a conclusiones similares a las suyas?

Black Box et al. es un proyecto independiente de sociología del conocimiento. Superponemos a la red de citas observadas varias redes de similitud semántica construidas sobre el mismo conjunto de artículos. Un enfoque representa el texto completo de cada artículo mediante un único vector. El otro utiliza un modelo de lenguaje de gran tamaño (LLM) para identificar la pregunta de investigación, la teoría, los métodos y las conclusiones, y representa cada componente mediante un vector propio.

Aunque no podamos explicar por completo por qué un modelo sitúa dos artículos cerca uno del otro, podemos comprobar qué relaciones se mantienen al cambiar de modelo y cuáles varían según el texto de entrada. Estos contrastes ofrecen un punto de partida para la imaginación sociológica. Por ejemplo, cuando artículos de contenido similar reciben un número distinto de citas, ¿cómo podemos distinguir las diferencias de acceso a esos artículos de las prácticas de citación propias de cada disciplina?

**Materiales públicos** · El repositorio contiene el [diseño del estudio](docs/methods.md#es) y un ejemplo con datos sintéticos. Aún no hemos publicado resultados empíricos.

## Relaciones de citación en un ejemplo con datos sintéticos

Ejecute el siguiente comando desde la raíz del repositorio con Python 3.10 o posterior. Solo se utiliza la biblioteca estándar.

```sh
python -B examples/minimal/check.py
```

La lista completa de referencias del artículo A incluye únicamente a B. El ejemplo asigna una similitud semántica de 0,61 al par A–B y de 0,89 al par A–C.

- La dirección de la cita es `A → B`. B recibe una cita de A.
- C ocupa el primer lugar por similitud. Si la lista de referencias está incompleta, queda sin determinar si A cita a C.

Una cita por sí sola no demuestra que se esté de acuerdo con una afirmación. La discrepancia entre el orden de similitud y las relaciones de citación tampoco basta para inferir discriminación o causalidad.

## El mismo error con vecinos distintos

¿Puede cambiar el vecino más cercano sin que cambie la similitud media? [Dos contraejemplos con sus cálculos](examples/mean-and-rank/README.es.md) permiten distinguir el error de estimación de las citas recibidas y la clasificación de los vecinos.

```sh
python -B examples/mean-and-rank/check.py
```

## ¿Qué cambia cuando una oración cumple dos funciones?

Si una oración describe la pregunta de investigación y los datos, se puede excluir solo el par que la compara consigo misma o eliminarla de ambas listas. [04 · Excluir un par y eliminar una oración responden a preguntas distintas](examples/shared-sentence/README.es.md)

```sh
python -B examples/shared-sentence/check.py
```

## Investigación y contribuciones

[Métodos](docs/methods.md#es) · [Especificación de los datos](docs/data.md#es) · [Registro de investigación](RESEARCH.md#es) · [Cómo citar](CITATION.cff)

[Cómo contribuir](CONTRIBUTING.md#es) · [Condiciones de uso](LICENSING.md#es) · [Licencia](LICENSE) · [Instrucciones para agentes de IA](AGENTS.md)

Repositorios relacionados · [wom-research](https://github.com/MOW-Basoon/wom-research) · [wom](https://github.com/MOW-Basoon/wom)

### Comprobación de los ejemplos públicos y la documentación

Ejecuta `python -B tools/check_public.py` desde la raíz del repositorio para reproducir los tres ejemplos sintéticos y comprobar las tablas y los enlaces internos de las cinco versiones lingüísticas.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Implementó las comprobaciones, redactó las instrucciones en cinco idiomas y verificó su propio trabajo. En otra sesión de IA con la misma herramienta, el mismo modelo y el mismo nivel de razonamiento se aplicaron los cambios a la versión publicada y se verificaron en local la reproducción de los ejemplos, la detección de errores, las tablas y los enlaces de las cinco versiones y la configuración del flujo de trabajo. En ese momento aún no se había comprobado la ejecución en GitHub. No hubo revisión académica ni lingüística por parte de personas.

### [04](RESEARCH.md#es) · Fuentes y alcance de la revisión

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Cálculo, programación del ejemplo, cinco versiones lingüísticas y comprobaciones propias. Otra conversación con la misma configuración comprobó el análisis de base.

Anthropic Claude Code · `claude-opus-5-6` · `high` — Revisó el análisis de base. Ninguna de las dos revisiones evaluó este ejemplo o sus traducciones para su publicación. No hubo revisión académica ni lingüística por personas.

### [03](RESEARCH.md#es) · Contribuciones y alcance de la revisión

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` realizó el análisis, implementó los métodos, preparó los ejemplos sintéticos y la documentación en cinco idiomas y efectuó las comprobaciones internas. OpenAI Codex · `gpt-6.3-astra` · `ultra` se encarga de coordinar el alcance de la publicación y las pruebas de integración.

Un mismo revisor de IA, Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`, examinó primero el análisis de base y después su versión revisada. Los cambios posteriores, el nuevo código de los ejemplos, las traducciones y la preparación de la versión pública solo pasaron controles internos. No ha habido revisión académica ni lingüística por parte de personas.

<details>
<summary>Contribuciones a versiones anteriores</summary>

### [02](RESEARCH.md#es) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

La persona responsable de la investigación propuso el diseño comparativo. La sesión principal redactó las cinco versiones lingüísticas y verificó el ejemplo y los enlaces. Una sesión auxiliar con la misma configuración cotejó la terminología y las unidades de análisis. Las comprobaciones fueron internas. Quedan pendientes la revisión académica independiente y la revisión de las traducciones.

### [01](RESEARCH.md#es) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

La sesión principal configuró el repositorio, implementó el ejemplo y ejecutó las comprobaciones. Una sesión auxiliar con la misma configuración redactó el README en los cinco idiomas. Quedan pendientes la revisión académica independiente y la revisión de las traducciones.

</details>
