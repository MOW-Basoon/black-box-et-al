# Black Box et al.

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · **Português (Brasil)**

Entre artigos publicados no mesmo período e com janelas de citação de igual duração, quanto varia o número de citações recebidas por artigos de conteúdo semelhante?

Black Box et al. é um projeto de pesquisa independente que compara as relações de citação entre artigos com a similaridade semântica entre eles. O estudo e as ferramentas de análise de código aberto estão em fase de planejamento. Ainda não há resultados empíricos publicados.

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

### [01](RESEARCH.md#pt-br) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

A sessão principal configurou o repositório, implementou o exemplo e executou as verificações. Uma sessão auxiliar com a mesma configuração redigiu o README nos cinco idiomas. A revisão acadêmica independente e a revisão das traduções estão pendentes.
