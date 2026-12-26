# Black Box et al.

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · **Español** · [Português (Brasil)](README.pt-BR.md)

Entre los artículos publicados en el mismo período y con ventanas de citación de igual duración, ¿cuánto varía el número de citas recibidas por artículos de contenido similar?

Black Box et al. es un proyecto de investigación independiente que compara las relaciones de citación entre artículos con su similitud semántica. El estudio y las herramientas de análisis de código abierto están en fase de diseño. Aún no se han publicado resultados empíricos.

## Relaciones de citación en un ejemplo con datos sintéticos

Ejecute el siguiente comando desde la raíz del repositorio con Python 3.10 o posterior. Solo se utiliza la biblioteca estándar.

```sh
python -B examples/minimal/check.py
```

La lista completa de referencias del artículo A incluye únicamente a B. El ejemplo asigna una similitud semántica de 0,61 al par A–B y de 0,89 al par A–C.

- La dirección de la cita es `A → B`. B recibe una cita de A.
- C ocupa el primer lugar por similitud. Si la lista de referencias está incompleta, queda sin determinar si A cita a C.

Una cita por sí sola no demuestra que se esté de acuerdo con una afirmación. La discrepancia entre el orden de similitud y las relaciones de citación tampoco basta para inferir discriminación o causalidad.

## Investigación y contribuciones

[Métodos](docs/methods.md#es) · [Especificación de los datos](docs/data.md#es) · [Registro de investigación](RESEARCH.md#es) · [Cómo citar](CITATION.cff)

[Cómo contribuir](CONTRIBUTING.md#es) · [Condiciones de uso](LICENSING.md#es) · [Licencia](LICENSE) · [Instrucciones para agentes de IA](AGENTS.md)

Repositorios relacionados · [wom-research](https://github.com/MOW-Basoon/wom-research) · [wom](https://github.com/MOW-Basoon/wom)

### [01](RESEARCH.md#es) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

La sesión principal configuró el repositorio, implementó el ejemplo y ejecutó las comprobaciones. Una sesión auxiliar con la misma configuración redactó el README en los cinco idiomas. Quedan pendientes la revisión académica independiente y la revisión de las traducciones.
