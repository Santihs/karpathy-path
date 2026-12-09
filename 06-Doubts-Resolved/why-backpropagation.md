---
tags: [course, hubia-ml-2026, neural-networks, backprop]
date: 2026-12-08
---
# Why and what for: backpropagation

**Question:** I get forward pass (feed inputs, activate). Why do we do backprop, and what for?

## Short answer
- **Forward** = make a prediction with the current weights.
- **What for:** the network starts with **random** weights → predictions are bad. Learning = adjusting weights so error $E$ goes down. To know *which direction* to move each weight we need $\frac{\partial E}{\partial w}$ for **every** weight.
- **Backprop** = the efficient algorithm that computes all those derivatives at once. It doesn't change weights; gradient descent does: $w \leftarrow w - \eta \frac{\partial E}{\partial w}$.

## Why "backwards"
- Error only exists at the output (compare $\hat y$ vs $y$). Blame must be distributed to earlier weights.
- Chain rule: a weight's effect on $E$ = product of local derivatives along its path to $E$. Paths of early layers share the later factors.
- Going output → input, each layer reuses the already-computed factor ($\delta$) from the layer after it. One backward pass costs ≈ one forward pass.
- Alternative (nudge each weight, re-run forward, measure ΔE) = 1 forward per parameter → 118k forwards for the MNIST model. Backprop: 1 forward + 1 backward.

## Training loop
1. Forward: $x \to \hat y$
2. Loss: $E(\hat y, y)$
3. Backward: $\nabla E$ for all weights (backprop)
4. Update: $w \leftarrow w - \eta\nabla E$
5. Repeat over many batches/epochs. In Keras: `model.fit` does 1–4.

## Intuition
$\frac{\partial E}{\partial w}$ = "if I increase this weight a little, how much does the error change, and in which direction?" Sign → direction; magnitude → how responsible the weight is.

## Sources
- [3Blue1Brown — What is backpropagation really doing?](https://www.3blue1brown.com/lessons/backpropagation)
- [Goodfellow et al., Deep Learning, Ch 6.5 — Back-Propagation](https://www.deeplearningbook.org/contents/mlp.html)
- Karpathy — micrograd (Phase 1 of roadmap)

## Follow-up: do I need to know this to be an AI engineer/researcher? Will I ever do it by hand?
- **Never by hand in practice.** Autograd (PyTorch `loss.backward()`, Keras `fit`) computes every gradient.
- **But the analogy alone is not enough.** Karpathy: "backprop is a leaky abstraction". Real bugs come from not understanding it: vanishing/exploding gradients, dead ReLUs, saturated sigmoid + MSE, NaN losses, wrong loss/activation pairing, gradient clipping, custom layers.
- **Engineer level:** know the mechanics (chain rule, local derivatives, $\delta$ reuse), read gradient norms, debug training. Derive once by hand (micrograd), then trust autograd.
- **Researcher level:** derive gradients of new layers/losses, reason about optimization (Adam, init, normalization) mathematically.
- **Plan:** micrograd (Phase 1) + makemore "becoming a backprop ninja" = do it manually once, exactly to not need to later.
- Source: [Karpathy — Yes you should understand backprop](https://karpathy.medium.com/yes-you-should-understand-backprop-e2f06eab496b)
