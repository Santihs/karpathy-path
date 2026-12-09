---
tags: [course, hubia-ml-2026, neural-networks, loss, cross-entropy]
date: 2026-12-08
---
# Cross-entropy: where the sum comes from and why the error matters

**Question:** Binary vs multiclass error formulas are sums — where do they come from, and why is the error important?

## Why the error matters
- It is the **only signal** the network learns from: one number saying how wrong it is.
- Backprop differentiates **this** function; gradient descent minimizes **this** function. Whatever $E$ rewards is what the model learns.
- Wrong choice → slow/broken learning (e.g. sigmoid + MSE: gradient $\propto \hat y(1-\hat y)$ → ~0 when confidently wrong).

## Where the formula comes from: maximum likelihood
1. Model outputs a probability: $\hat y_n = P(y_n = 1 \mid x_n)$.
2. Probability the model assigns to the **true** label of one example (Bernoulli):
   $P(y_n \mid x_n) = \hat y_n^{\,y_n}(1-\hat y_n)^{1-y_n}$ → equals $\hat y_n$ if $y_n=1$, $1-\hat y_n$ if $y_n=0$.
3. Examples independent → probability of the whole dataset = **product**: $L = \prod_n \hat y_n^{\,y_n}(1-\hat y_n)^{1-y_n}$. Want it **max**.
4. Take $\ln$: product → **sum** (that is where $\sum$ comes from; also avoids numerical underflow): $\ln L = \sum_n [y_n\ln\hat y_n + (1-y_n)\ln(1-\hat y_n)]$.
5. Maximize $\ln L$ ⇔ minimize $-\ln L$. Divide by $N$ → average, independent of dataset size:
   $$E = -\frac1N\sum_{n=1}^N [y_n\ln\hat y_n + (1-y_n)\ln(1-\hat y_n)]$$

## Multiclass
- Categorical distribution, one-hot $y_{nk}$: $P(y_n\mid x_n) = \prod_k \hat y_{nk}^{\,y_{nk}}$. Same steps → double sum:
  $$E = -\frac1N\sum_n\sum_k y_{nk}\ln\hat y_{nk}$$
- Inner sum over $k$ just picks the true class (one-hot) → $-\ln \hat y_{n,\text{true}}$. Binary is the special case $K=2$.

## Numeric intuition (true class y=1)
| $\hat y$ | $-\ln \hat y$ |
|---|---|
| 0.99 | 0.01 |
| 0.5 | 0.69 |
| 0.1 | 2.30 |
| 0.01 | 4.61 |
Confidently wrong is punished hard. Paired with sigmoid/softmax: $\frac{\partial E}{\partial z} = \hat y - y$.

## Sources
- [Goodfellow et al., Deep Learning, Ch 5.5 (Maximum Likelihood) & 6.2.2 (Output units)](https://www.deeplearningbook.org/contents/mlp.html)
- [Bishop, Pattern Recognition and ML, §4.3.2 — Logistic regression](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/)
