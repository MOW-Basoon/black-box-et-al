# Black Box et al.

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Este projeto de sociologia do conhecimento compara a rede de citações com várias redes de similaridade semântica para os mesmos artigos. Compara a similaridade do texto integral com a das perguntas de pesquisa, das teorias, dos métodos e das conclusões que os modelos de linguagem identificam. Está em fase de desenho uma terceira camada, a rede de funções das citações, para registrar que partes de um trabalho anterior cada artigo aborda e de que modo.

O repositório apresenta o desenho da pesquisa e exemplos sintéticos. Os resultados empíricos ainda não foram publicados.

[Índice completo](INDEX.pt-BR.md) · [documents.tsv](documents.tsv)

## Programa de pesquisa Metasociology · 3/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.pt-BR.md) · Implementar em várias linguagens as regras de mensuração de artigos de ciências sociais e identificar quando os mesmos dados geram resultados diferentes.
2. [wom](https://github.com/Metasociology/wom/blob/main/README.pt-BR.md) · Projetar uma linguagem que registre os pressupostos da mensuração e da inferência junto com as conclusões e seus fundamentos para permitir a revisão do raciocínio.
3. **Black Box et al.** · Comparar as relações de citação entre artigos com sua semelhança semântica e examinar quais interpretações o contexto de uma citação sustenta.
4. [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.pt-BR.md) · Investigar como interagem as condições psicológicas e sociais que influenciam a maneira de falar e escrever.

[Relações entre os estudos e alcance da revisão editorial](RESEARCH.md#pt-br)

## Exemplo

O artigo A cita B (`A → B`). Neste exemplo, os valores de similaridade com A foram fixados em 0,61 para B e 0,89 para C.

Execute o exemplo na raiz do repositório com Python 3.12.

```sh
python -B examples/minimal/check.py
```

Nos dois casos, C é o artigo mais semelhante a A. Se a lista de referências estiver completa, conclui-se que A não citou C (`absent`). Se estiver incompleta, a citação fica indeterminada (`unknown`).

Uma citação por si só não demonstra concordância. A diferença entre a ordem de similaridade e as citações tampouco explica por que um artigo foi omitido.

[Python](examples/minimal/check.py) · [input.json](examples/minimal/input.json)

## Estudos

[Rede de funções das citações · Proposta de pesquisa](docs/methods.md#pt-br) — Se o artigo A usa o método de B e contesta sua conclusão, em que sentido eles se aproximam?

<details>
<summary>Contribuições e revisão da proposta</summary>

O OpenAI Codex `gpt-6.3-astra` participou da orientação sobre o desenho e da delimitação do escopo de publicação (`ultra`), do cotejo das fontes, da redação, das cinco versões linguísticas e das verificações próprias (`high`), com responsabilidade pela coordenação e pelo controle de versões no nível `medium`. A orientação não constitui revisão independente. Outra instância do mesmo modelo (`ultra`) é responsável pela verificação prévia de contraexemplos, pelo cotejo das fontes primárias e pela revisão do texto fixado. Esta versão não passou por revisão humana nem por revisão do Claude.

</details>

- [Métodos](docs/methods.md#pt-br)
- [Especificação dos dados](docs/data.md#pt-br)
- [Mesmo erro, vizinhos diferentes](examples/mean-and-rank/README.pt-BR.md)
- [Excluir um par e retirar uma frase respondem a perguntas diferentes](examples/shared-sentence/README.pt-BR.md)

## Créditos e contribuições

[Registro da pesquisa e contribuições da IA](RESEARCH.md#pt-br) · [Como citar](CITATION.cff) · [Como contribuir](CONTRIBUTING.md#pt-br) · [Licenças](LICENSING.md#pt-br) · [LICENSE](LICENSE) · [Instruções para agentes](AGENTS.md)

<details>
<summary>Exemplos e verificações</summary>

```sh
python -B examples/mean-and-rank/check.py
python -B examples/shared-sentence/check.py
```

Executar todos os exemplos

```sh
python -B tools/check_public.py
```

</details>

<details>
<summary>Contribuições da IA aos estudos anteriores</summary>

[Contribuições da IA aos estudos anteriores](RESEARCH.md#pt-br) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Implementou as verificações, redigiu as instruções em cinco idiomas e conferiu o próprio trabalho. Em outra sessão de IA com a mesma ferramenta, o mesmo modelo e o mesmo nível de raciocínio, as alterações foram aplicadas à versão publicada e foram verificadas localmente a reprodução dos exemplos, a detecção de erros, as tabelas e os links das cinco versões e a configuração do fluxo de trabalho. Na ocasião, a execução no GitHub ainda não havia sido verificada. Não houve revisão acadêmica ou linguística por pessoas.

[Página inicial e índice](RESEARCH.md#pt-br) · OpenAI Codex `gpt-6.3-astra` (`high`) · Sem revisão independente

Por decisão da pessoa responsável pela pesquisa, o repositório foi transferido para Metasociology. O OpenAI Codex `gpt-6.3-astra` (`ultra`) realizou a transferência, atualizou os links e os dados de citação, editou as cinco versões e fez as próprias verificações. Uma sessão de apoio com a mesma configuração examinou os links antes da transferência. Os resultados da pesquisa permanecem os mesmos.

</details>
