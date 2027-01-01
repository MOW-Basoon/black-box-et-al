# Black Box et al.

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Vários artigos chegam à mesma conclusão. Quais fontes eles têm em comum? Que evidências independentes cada um apresenta, se houver?**

Black Box et al. é um projeto de sociologia do conhecimento que investiga as relações entre artigos científicos. Em uma rede de citações, ligamos dois artigos quando um cita o outro. Em uma rede semântica, ligamos artigos com conteúdo semelhante. Dois artigos que fazem perguntas parecidas podem ficar próximos na rede semântica mesmo que nenhum deles cite o outro.

Quais artigos se parecem quando comparamos os textos completos e como mudam os pares se compararmos apenas as perguntas de pesquisa? Propomos usar modelos de linguagem para identificar as perguntas, as teorias, os métodos e as conclusões de cada artigo. Com o mesmo conjunto de artigos, a proposta é construir uma rede semântica para cada um desses quatro elementos e outra para os textos completos e comparar cada rede com a de citações. Estamos projetando uma terceira camada, a rede de funções das citações, para mostrar que parte de um trabalho anterior cada artigo utiliza e como.

O repositório apresenta o desenho da pesquisa e exemplos sintéticos. Os resultados empíricos ainda não foram publicados.

[Índice completo](INDEX.pt-BR.md) · [documents.tsv](documents.tsv)

**Não tenhamos medo das caixas-pretas. Vamos erguer uma torre com elas.**

Dois artigos podem buscar respostas para a mesma pergunta por métodos inteiramente diferentes. Em uma rede semântica construída a partir das perguntas de pesquisa, esses artigos podem ficar próximos. Em outra, construída a partir dos métodos, podem ficar distantes. Mesmo que o trecho analisado seja o mesmo, a lista dos vizinhos mais próximos pode mudar de um modelo para outro.

Sobrepomos essas redes semânticas uma a uma. O que têm em comum dois artigos que aparecem como vizinhos em várias delas? Se ficam próximos em uma só, o que essa rede captou?

<a id="programa-de-pesquisa-metasociology--34"></a>

## Terceira linha de pesquisa da Metasociology

Em wom, perguntamos em quais premissas se apoia uma conclusão. Aqui examinamos como outros artigos a citam. Eles usam como premissa a afirmação de que as punições reduziram as faltas, apenas a repetem ou a contestam? A rede de funções das citações que propomos permitiria registrar essas diferenças. Para avaliar se as evidências são independentes, também é preciso comparar os dados de origem de cada estudo. O desenho publicado ainda não especifica como fazer essa comparação.

Suponha que vários artigos citem a mesma conclusão e que as autoridades se apoiem neles para tornar as punições mais severas. A probabilidade de alguém admitir a própria falta continuaria a mesma? Essa pergunta nos leva a Words & Conditions, a quarta linha de pesquisa.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.pt-BR.md) · [O problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.pt-BR.md) · [Temas de wom-research](https://github.com/Metasociology/wom-research/blob/main/INDEX.pt-BR.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.pt-BR.md) · [wom](https://github.com/Metasociology/wom/blob/main/README.pt-BR.md) · **Black Box et al.** · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.pt-BR.md)

[Registro de edição e revisão](RESEARCH.md#pt-br)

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
<summary>Contribuições e revisão na época da publicação da proposta</summary>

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

[Página inicial e índice originais](RESEARCH.md#pt-br) · OpenAI Codex `gpt-6.3-astra` (`high`) · Sem revisão independente

Por decisão da pessoa responsável pela pesquisa, o repositório foi transferido para Metasociology. O OpenAI Codex `gpt-6.3-astra` (`ultra`) realizou a transferência, atualizou os links e os dados de citação, editou as cinco versões e fez as próprias verificações. Uma sessão de apoio com a mesma configuração examinou os links antes da transferência. Os resultados da pesquisa permanecem os mesmos.

</details>
