# Black Box et al.

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · **Português (Brasil)**

Entre os estudos anteriores que investigam a mesma questão que um artigo, é mais provável que o artigo cite aqueles que chegam a conclusões semelhantes às suas?

Black Box et al. é um projeto independente de sociologia do conhecimento. Sobrepomos à rede de citações observadas várias redes de similaridade semântica construídas com o mesmo conjunto de artigos. Uma abordagem representa o texto completo de cada artigo por um único vetor. A outra usa um modelo de linguagem de grande porte (LLM) para identificar a questão de pesquisa, a teoria, os métodos e as conclusões, e representa cada componente por um vetor próprio.

Mesmo que não possamos explicar por completo por que um modelo aproxima dois artigos, podemos verificar quais relações se mantêm quando mudamos de modelo e quais variam conforme o texto de entrada. Esses contrastes oferecem um ponto de partida para a imaginação sociológica. Por exemplo, quando artigos de conteúdo semelhante recebem números diferentes de citações, como distinguir as diferenças de acesso a esses artigos das práticas de citação próprias de cada área?

**Materiais públicos** · O repositório contém o [desenho da pesquisa](docs/methods.md#pt-br) e um exemplo com dados sintéticos. Ainda não publicamos resultados empíricos.

## Relações de citação em um exemplo com dados sintéticos

Execute o comando a seguir na raiz do repositório com Python 3.10 ou superior. O exemplo usa apenas a biblioteca padrão.

```sh
python -B examples/minimal/check.py
```

A lista completa de referências do artigo A contém apenas B. O exemplo atribui uma similaridade semântica de 0,61 ao par A–B e de 0,89 ao par A–C.

- A direção da citação é `A → B`. B recebe uma citação de A.
- C ocupa o primeiro lugar em similaridade. Se a lista de referências estiver incompleta, fica indeterminado se A cita C.

Uma citação, por si só, não demonstra concordância com uma afirmação. A divergência entre a classificação por similaridade e as relações de citação tampouco permite inferir discriminação ou causalidade.

## Pesquisa e contribuições

[Métodos](docs/methods.md#pt-br) · [Especificação dos dados](docs/data.md#pt-br) · [Registro da pesquisa](RESEARCH.md#pt-br) · [Como citar](CITATION.cff)

[Como contribuir](CONTRIBUTING.md#pt-br) · [Condições de uso](LICENSING.md#pt-br) · [Licença](LICENSE) · [Instruções para agentes de IA](AGENTS.md)

Repositórios relacionados · [wom-research](https://github.com/MOW-Basoon/wom-research) · [wom](https://github.com/MOW-Basoon/wom)

### [02](RESEARCH.md#pt-br) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

A pessoa responsável pela pesquisa propôs o desenho comparativo. A sessão principal redigiu as versões nos cinco idiomas e verificou o exemplo e os links. Uma sessão auxiliar com a mesma configuração conferiu a terminologia e as unidades de análise. As verificações foram internas. A revisão acadêmica independente e a revisão das traduções estão pendentes.

<details>
<summary>Contribuições para a versão anterior</summary>

### [01](RESEARCH.md#pt-br) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

A sessão principal configurou o repositório, implementou o exemplo e executou as verificações. Uma sessão auxiliar com a mesma configuração redigiu o README nos cinco idiomas. A revisão acadêmica independente e a revisão das traduções estão pendentes.

</details>
