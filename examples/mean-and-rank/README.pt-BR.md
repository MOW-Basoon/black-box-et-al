# Mesmo erro, vizinhos diferentes

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · **Português (Brasil)**

Duas estimativas do número de citações recebidas podem ter o mesmo erro ainda que o artigo mais próximo mude. Um artigo também pode liderar pela pontuação média sem nunca ficar em primeiro lugar nas classificações individuais. Examinamos as duas situações separadamente com um artigo de referência fictício e três candidatos, X, Y e Z.

Execute o comando na raiz do repositório com Python 3.10 ou superior. O [código de verificação](check.py) gera os próprios dados usando apenas a biblioteca padrão. Não usa artigos reais nem modelos de linguagem. Os três testes verificam o erro e a escolha do vizinho, a ordem das operações de cálculo da média e de classificação, e os empates em primeiro lugar.

```sh
python -B examples/mean-and-rank/check.py
```

## O que se perde ao calcular a média

Na mesma janela de observação, o artigo de referência recebe 2 citações e os candidatos X, Y e Z recebem 0, 1 e 5, respectivamente. O próprio artigo de referência fica fora do conjunto de candidatos. Só mudam as pontuações de similaridade.

| Distribuição | X | Y | Z | Média | Primeiro lugar | Diferença de citações recebidas |
|---|---:|---:|---:|---:|---|---:|
| A | 0,9 | 0,5 | 0,1 | 0,5 | X | +2 |
| B | 0,1 | 0,5 | 0,9 | 0,5 | Z | −3 |

Com um vizinho, subtraímos do número de citações recebidas pelo artigo de referência o número de citações do primeiro colocado. Com vários vizinhos, subtraímos a média de suas contagens. Aqui a diferença passa de `2 − 0 = +2` para `2 − 5 = −3`.

Usamos $n$ para o número de candidatos, $s_j$ para a similaridade com o candidato $j$, $y$ para a contagem de citações recebidas pelo artigo de referência, $N_k$ para o conjunto dos $k$ vizinhos mais próximos e $y_j$ para a contagem do candidato. Aqui $k=1$.

$$
m=\frac{1}{n}\sum_{j=1}^{n}s_j,\qquad \Delta_k=y-\frac{1}{k}\sum_{j\in N_k}y_j
$$

No primeiro exemplo não há empates e selecionamos exatamente $k$ artigos. Se mantivermos todos os empatados em primeiro lugar conforme a regra do segundo exemplo, dividimos pela quantidade efetiva de artigos selecionados, $|N|$, em que $N$ é o conjunto escolhido. Se X e Z empatarem em primeiro lugar, a diferença será de `2 − (0 + 5)/2 = −0,5` citação.

A regra linear fixa $\hat z=2m$ usa apenas a similaridade média $m$ com todos os candidatos. O resultado é 1 nas duas linhas. O valor observado é $z=\ln(1+y)$, em que $y$ é o número de citações recebidas, inclusive zero. O erro absoluto $|z-\hat z|=|\ln(3)-1|$ é de aproximadamente 0,0986 nos dois casos. A média desses erros entre os artigos é o erro absoluto médio. Escolhemos o coeficiente para ilustrar o cálculo. Esse erro, por si só, não valida a seleção de vizinhos.

Na primeira linha, em escala logarítmica, tanto o valor do vizinho X, 0, quanto a estimativa linear, 1, ficam abaixo do valor observado. A média dos logaritmos dos candidatos, $\ln(12)/3$, fica entre os dois. Ao subtrair cada estimativa do valor observado, obtemos o mesmo sinal, embora as estimativas se afastem em sentidos opostos de uma referência comum.

## Quem lidera quando calculamos primeiro a média das pontuações?

Em outro exemplo, calculamos a similaridade de cosseno pelo produto escalar de vetores unitários. Cada coordenada representa um termo. Os dois primeiros termos aparecem em dois candidatos cada um, e o terceiro em apenas um. No vetor de referência, damos o mesmo peso às duas maneiras de distribuir 1 e 0 entre as coordenadas de mesma frequência documental. Incluímos a distribuição original.

`X = (1, 0, 0)` · `Y = (0, 1, 0)` · `Z = (2/3, 2/3, 1/3)`

| Vetor de referência | X | Y | Z | Primeiro lugar |
|---|---:|---:|---:|---|
| `(1, 0, 0)` | 1 | 0 | 2/3 | X |
| `(0, 1, 0)` | 0 | 1 | 2/3 | Y |
| **Pontuação esperada** | 1/2 | 1/2 | 2/3 | **Z** |

X e Y ficam em primeiro lugar uma vez cada um. Z nunca fica em primeiro, mas lidera sozinho quando calculamos a média das pontuações antes de ordenar os candidatos. A pontuação esperada de um candidato e a proporção de distribuições em que ele lidera respondem a perguntas diferentes. Mantemos todos os empatados em primeiro lugar.

Seja $s_{bj}$ a pontuação do candidato $j$ na distribuição $b$. Calculamos as duas quantidades a seguir para $B$ distribuições equiprováveis. A expressão à direita inclui os empates em primeiro lugar.

$$
\bar{s}_j=\frac{1}{B}\sum_{b=1}^{B}s_{bj},\qquad p_j=\frac{1}{B}\sum_{b=1}^{B}\mathbf{1}\{s_{bj}=\max_{\ell}s_{b\ell}\}
$$

$(p_X,p_Y,p_Z)=(1/2,1/2,0)$

## Cálculos que convém distinguir em um estudo empírico

Mantemos fixos os vizinhos de cada rede. A cada redistribuição das contagens de citações entre os artigos, usamos a mesma distribuição em todas as redes. Assim, em cada distribuição, um artigo presente em várias redes recebe a mesma contagem em todas elas. Ao calcular a proporção de movimentos opostos entre os casos com sinais iguais, usamos como denominador o número de coincidências de sinal em cada distribuição. Se esse número for zero, a proporção fica indefinida. Também distinguimos a exclusão de um período inteiro durante a estimação da exclusão desse período apenas na avaliação de estimativas já fixadas.

As verificações desta seção fazem parte do desenho da pesquisa. Os exemplos sintéticos não determinam quais referências foram citadas, por que foram escolhidas ou qual vizinho está mais próximo em termos de conteúdo.

## Edição 03 · Contribuições e escopo da revisão

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` realizou a análise, implementou os métodos, preparou os exemplos sintéticos e a documentação em cinco idiomas e fez as verificações internas. OpenAI Codex · `gpt-6.3-astra` · `ultra` responde pela coordenação do escopo da publicação e pelos testes de integração.

O mesmo revisor de IA, Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`, examinou a análise de base e depois a versão revisada. As mudanças posteriores, o novo código dos exemplos, as traduções e a preparação da versão pública passaram apenas por verificações internas. Não houve revisão acadêmica nem revisão das traduções por pessoas.

[← Black Box et al.](../../README.pt-BR.md) · [Registro de pesquisa](../../RESEARCH.md#pt-br) · [Métodos](../../docs/methods.md#pt-br) · [Condições de uso](../../LICENSING.md#pt-br)
