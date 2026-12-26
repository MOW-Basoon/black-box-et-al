# Same error, different neighbors

[한국어](README.md) · **English** · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Two methods can yield the same error when estimating citation counts and still pick different nearest neighbors. A paper can also lead on average without ever finishing first. We show these effects separately with one fictional focal paper and three candidates, X, Y and Z.

Run this command from the repository root with Python 3.10 or later. The [test code](check.py) generates its own inputs using only the standard library. It uses no real papers or language models. Three tests cover error and neighbor choice, the order of averaging and ranking, and ties for first place.

```sh
python -B examples/mean-and-rank/check.py
```

## What the mean leaves out

Over the same observation window, the focal paper receives 2 citations and candidates X, Y and Z receive 0, 1 and 5 respectively. The focal paper is excluded from its own candidate set. Only the similarity scores change.

| Assignment | X | Y | Z | Mean | First | Citation gap (citations) |
|---|---:|---:|---:|---:|---|---:|
| A | 0.9 | 0.5 | 0.1 | 0.5 | X | +2 |
| B | 0.1 | 0.5 | 0.9 | 0.5 | Z | −3 |

For one neighbor, subtract the citation count of the highest-ranked candidate from the count of the focal paper. For several neighbors, subtract their mean count. Here the gap changes from `2 − 0 = +2` to `2 − 5 = −3`.

Let $n$ be the number of candidates, $s_j$ the similarity to candidate $j$, $y$ the citation count of the focal paper, $N_k$ its set of $k$ nearest neighbors and $y_j$ a candidate’s citation count. Here $k=1$.

$$
m=\frac{1}{n}\sum_{j=1}^{n}s_j,\qquad \Delta_k=y-\frac{1}{k}\sum_{j\in N_k}y_j
$$

The first example has no ties and selects exactly $k$ papers. If we calculate a gap while retaining every tied leader as in the second rule, the denominator is the actual size $|N|$ of the selected set $N$. For example, a tie between X and Z for first gives a gap of `2 − (0 + 5)/2 = −0.5` citations.

A fixed linear rule $\hat z=2m$ uses only the mean similarity $m$ across all candidates. It gives 1 in both rows. The observation is $z=\ln(1+y)$, where $y$ is the citation count, including zero. The absolute error $|z-\hat z|=|\ln(3)-1|$ is about 0.0986 in both rows. Averaging such errors across papers gives the mean absolute error. We chose the coefficient for illustration. This error alone cannot validate neighbor selection.

Consider the first row on the log scale. Both the value for neighbor X, 0, and the linear estimate, 1, fall below the observation. They lie on opposite sides of the mean log value of the candidates, $\ln(12)/3$. The two observed-minus-estimated differences have the same sign even though the estimates move in opposite directions from a common baseline.

## Who leads when we average scores first?

For a separate example, take the dot product of unit vectors to compute cosine similarity. Each coordinate represents a term. The first two terms each appear in two candidates, the third in only one. In the focal vector, give equal weight to both assignments of 1 and 0 to the coordinates with equal document frequency. These include the original assignment.

`X = (1, 0, 0)` · `Y = (0, 1, 0)` · `Z = (2/3, 2/3, 1/3)`

| Focal vector | X | Y | Z | First |
|---|---:|---:|---:|---|
| `(1, 0, 0)` | 1 | 0 | 2/3 | X |
| `(0, 1, 0)` | 0 | 1 | 2/3 | Y |
| **Expected score** | 1/2 | 1/2 | 2/3 | **Z** |

X wins once and Y wins once. Z never wins, yet ranks first outright when we average the scores before ranking. A candidate’s expected score and its share of first places answer different questions. We retain every tied leader.

Let $s_{bj}$ be candidate $j$’s score under assignment $b$. Compute the two quantities below over $B$ equally likely assignments. The expression on the right counts ties for first place.

$$
\bar{s}_j=\frac{1}{B}\sum_{b=1}^{B}s_{bj},\qquad p_j=\frac{1}{B}\sum_{b=1}^{B}\mathbf{1}\{s_{bj}=\max_{\ell}s_{b\ell}\}
$$

$(p_X,p_Y,p_Z)=(1/2,1/2,0)$

## Checks for an empirical study

Keep the neighbors fixed in each network. For each reassignment of citation counts to papers, use the same assignment across networks. A paper that appears in several networks then has one count throughout that assignment. For the share of opposite movements among cases with matching signs, use the number of sign matches in each assignment as its denominator. Leave the share undefined if that number is zero. Also distinguish holding out a period during estimation from dropping it only when scoring fixed estimates.

This section describes checks for a study design. The synthetic examples cannot tell us which references authors chose, why they chose them or which neighbor is closer in substance.

## Edition 03 · Contributions and scope of review

OpenAI Codex 0.180.0-alpha.5.1 · `gpt-6.3-astra` · `ultra` conducted the analysis, implemented the methods, wrote the synthetic examples and documentation in five languages, and ran internal checks. OpenAI Codex · `gpt-6.3-astra` · `ultra` is responsible for coordinating the release scope and integration checks.

The same AI reviewer, Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`, reviewed the underlying analysis and then its revision. The subsequent changes, new synthetic code, translations and release package received internal checks only. No human scholarly or translation review has taken place.

[← Black Box et al.](../../README.en.md) · [Research record](../../RESEARCH.md#en) · [Methods](../../docs/methods.md#en) · [Licensing](../../LICENSING.md#en)
