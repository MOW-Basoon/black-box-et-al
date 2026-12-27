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

## Mesmo erro, vizinhos diferentes

O vizinho mais próximo pode mudar sem que a similaridade média mude? [Dois contraexemplos com os cálculos](examples/mean-and-rank/README.pt-BR.md) permitem distinguir o erro de estimação das citações recebidas da classificação dos vizinhos.

```sh
python -B examples/mean-and-rank/check.py
```

## O que muda quando uma frase cumpre duas funções?

Quando uma frase descreve a pergunta de pesquisa e os dados, podemos excluir apenas o par que compara a frase com ela mesma ou retirá-la das duas listas. [04 · Excluir um par e retirar uma frase respondem a perguntas diferentes](examples/shared-sentence/README.pt-BR.md)

```sh
python -B examples/shared-sentence/check.py
```

## Pesquisa e contribuições

[Métodos](docs/methods.md#pt-br) · [Especificação dos dados](docs/data.md#pt-br) · [Registro da pesquisa](RESEARCH.md#pt-br) · [Como citar](CITATION.cff)

[Como contribuir](CONTRIBUTING.md#pt-br) · [Condições de uso](LICENSING.md#pt-br) · [Licença](LICENSE) · [Instruções para agentes de IA](AGENTS.md)

Repositórios relacionados · [wom-research](https://github.com/MOW-Basoon/wom-research) · [wom](https://github.com/MOW-Basoon/wom)

### Verificação dos exemplos públicos e da documentação

Execute `python -B tools/check_public.py` na raiz do repositório para reproduzir os três exemplos sintéticos e verificar as tabelas e os links internos das cinco versões linguísticas.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Implementou as verificações, redigiu as instruções em cinco idiomas e conferiu o próprio trabalho. Em outra sessão de IA com a mesma ferramenta, o mesmo modelo e o mesmo nível de raciocínio, as alterações foram aplicadas à versão publicada e foram verificadas localmente a reprodução dos exemplos, a detecção de erros, as tabelas e os links das cinco versões e a configuração do fluxo de trabalho. Na ocasião, a execução no GitHub ainda não havia sido verificada. Não houve revisão acadêmica ou linguística por pessoas.

### [04](RESEARCH.md#pt-br) · Fontes e escopo da revisão

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Cálculo, implementação do exemplo, documentação em cinco idiomas e verificações próprias. Outra conversa com a mesma configuração conferiu a análise de base.

Anthropic Claude Code · `claude-opus-5-6` · `high` — Revisou a análise de base. Nenhuma das duas revisões avaliou este exemplo ou as traduções para publicação. Não houve revisão acadêmica nem linguística por pessoas.

### [03](RESEARCH.md#pt-br) · Contribuições e escopo da revisão

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` realizou a análise, implementou os métodos, preparou os exemplos sintéticos e a documentação em cinco idiomas e fez as verificações internas. OpenAI Codex · `gpt-6.3-astra` · `ultra` responde pela coordenação do escopo da publicação e pelos testes de integração.

O mesmo revisor de IA, Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`, examinou a análise de base e depois a versão revisada. As mudanças posteriores, o novo código dos exemplos, as traduções e a preparação da versão pública passaram apenas por verificações internas. Não houve revisão acadêmica nem revisão das traduções por pessoas.

<details>
<summary>Contribuições para versões anteriores</summary>

### [02](RESEARCH.md#pt-br) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

A pessoa responsável pela pesquisa propôs o desenho comparativo. A sessão principal redigiu as versões nos cinco idiomas e verificou o exemplo e os links. Uma sessão auxiliar com a mesma configuração conferiu a terminologia e as unidades de análise. As verificações foram internas. A revisão acadêmica independente e a revisão das traduções estão pendentes.

### [01](RESEARCH.md#pt-br) · OpenAI Codex · `gpt-6.3-astra` · `ultra`

A sessão principal configurou o repositório, implementou o exemplo e executou as verificações. Uma sessão auxiliar com a mesma configuração redigiu o README nos cinco idiomas. A revisão acadêmica independente e a revisão das traduções estão pendentes.

</details>
