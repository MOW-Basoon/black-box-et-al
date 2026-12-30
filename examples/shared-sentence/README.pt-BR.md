# Excluir um par e retirar uma frase respondem a perguntas diferentes

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Imagine um artigo que apresenta a pergunta de pesquisa e descreve os dados em uma só frase. A similaridade de cosseno dessa frase com ela mesma é 1. Quanto esse par eleva a média? Os três casos são sintéticos. Não usamos artigos reais nem saídas de modelos.

## Entradas e cálculo

Em cada artigo, registramos as posições das frases sobre a pergunta de pesquisa (Q) e os dados (D), sem repetir posições dentro de cada lista. Todos os pares entre as listas têm o mesmo peso. Para os vetores unitários abaixo, o produto escalar equivale à similaridade de cosseno. As posições a e d têm vetores idênticos.

```text
a = (1, 0)     b = (0, 1)     c = (3/5, 4/5)     d = (1, 0)
```

- `all` · Calcular a média de todos os pares.
- `off` · Excluir apenas os pares com a mesma posição nas duas listas.
- `drop` · Retirar as posições compartilhadas das duas listas e calcular a média dos pares restantes.

Sejam N o número total de pares, s o número de pares com posições iguais e m a média dos demais pares. A identidade exige que reste pelo menos um par.

```text
N > s
all = (s + (N − s) × m) / N
all − off = (s / N) × (1 − m)
```

Se houver pares com posições iguais e m for menor que 1, excluí-los necessariamente reduz a média. O que se mede é a magnitude da queda. A fórmula não determina se foi um erro atribuir as duas funções à mesma frase.

## Conferência manual

Em A, Q contém a,b e D contém a,c. Os produtos escalares são, na ordem, 1, 3/5, 0 e 4/5. Excluir apenas (a,a) deixa três pares. Retirar a das duas listas deixa apenas (b,c), com média superior à inicial. B distingue o zero observado de uma média indefinida. Em C, os vetores de posições diferentes são idênticos e a média permanece em 1 ao excluir o par de posições iguais.

Cada célula mostra a média e o número de pares n.

| case | all | off | drop |
|---|---|---|---|
| A | 3/5 (n=4) | 7/15 (n=3) | 4/5 (n=1) |
| B | 1/2 (n=2) | 0 (n=1) | NA (n=0) |
| C | 1 (n=2) | 1 (n=1) | NA (n=0) |

Execute o comando na raiz do repositório com Python 3.10 ou posterior. Basta a biblioteca padrão. A verificação falha se o resultado for diferente do valor esperado.

```sh
python -B examples/shared-sentence/check.py
```

[cases.tsv](cases.tsv) · [check.py](check.py)

Na tabela da versão 1, os campos são separados por tabulações. A coluna case identifica o exemplo e as colunas question e data contêm posições separadas por vírgulas. O sufixo `_n` indica quantos pares restam e `_mean` dá a média como fração irredutível ou inteiro. NA indica que não restam pares. Posições desconhecidas ou repetidas dentro de uma lista geram erro.

O exemplo calcula a média das similaridades de cosseno entre frases do mesmo artigo. Não mede a similaridade de textos concatenados, a vizinhança entre artigos, as diferenças nas contagens de citações recebidas nem efeitos causais. Não houve avaliações humanas independentes.

## Fontes e escopo da revisão

Exemplo sintético 04 de Black Box et al. contributors. O código e os dados sintéticos usam a licença Apache-2.0, e as explicações e traduções usam CC BY 4.0. Ao citar, informe o commit utilizado.

OpenAI Codex Desktop 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` — Cálculo, implementação do exemplo, documentação em cinco idiomas e verificações próprias. Outra conversa com a mesma configuração conferiu a análise de base.

Anthropic Claude Code · `claude-opus-5-6` · `high` — Revisou a análise de base. Nenhuma das duas revisões avaliou este exemplo ou as traduções para publicação. Não houve revisão acadêmica nem linguística por pessoas.

[Black Box et al.](../../README.pt-BR.md) · [Registro de pesquisa](../../RESEARCH.md#pt-br) · [Licenças](../../LICENSING.md#pt-br) · [Citação](../../CITATION.cff)
