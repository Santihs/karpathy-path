---
tags: [course, hubia-ml-2026, neural-networks, relu]
date: 2026-12-08
---
# TensorFlow Playground: ReLU, neurons, and how the network classifies

**Question:** How does playground.tensorflow.org work, what is ReLU, and do neurons classify based on what they receive?

## Setup (circle dataset, network 8-5-2, ReLU)
- Inputs: only $x_1, x_2$ (point coordinates). Blue = class +1, orange = class -1.
- Each neuron computes $a = \text{ReLU}(w \cdot x + b)$, with $\text{ReLU}(z) = \max(0, z)$.
- Line thickness = |weight|, color = sign (blue +, orange -).
- Each small square = that neuron's output over the whole $(x_1, x_2)$ plane.

## Key idea
- **Layer 1 neuron = one straight line.** $w_1x_1 + w_2x_2 + b = 0$ cuts the plane; one side outputs 0, other side ramps up linearly. Hence the "half-plane" squares.
- **Layer 2 neuron = mix of those lines** -> convex-ish patches (polygons). Layer 3 mixes again.
- **Output** = weighted sum of the last layer passed through tanh/sigmoid -> sign gives class. The circle is approximated by a **polygon** of ReLU pieces (visible straight edges in the output).
- Neurons don't "vote" on the class individually: each detects a **feature** (a region); only the output layer turns those into a decision. Training (backprop + SGD) moves weights so the regions add up to the circle.
- Without a nonlinearity (linear activation) everything collapses into one line -> circle impossible. With features $x_1^2, x_2^2$ a single neuron could solve it (radius is linear in those).

## Controls
- Learning rate: step size of SGD. Batch size 1: weight update per point (noisy loss curve).
- Noise, train/test ratio: data. Test loss vs training loss: generalization check.

## Sources
- [Google ML Crash Course — NN interactive exercises](https://developers.google.com/machine-learning/crash-course/neural-networks/interactive-exercises)
- [DeepLearning.AI — Intuition decision boundaries](https://community.deeplearning.ai/t/intuition-decision-boundaries/791)
- [UMBC notes — NN playground](https://courses.cs.umbc.edu/471/spring21/02/notes/14_neural_networks/14_nn_02_playground.pdf)

## Follow-up: are more neurons always better?
No. More neurons = more **capacity** (more ReLU lines -> smoother polygon).
- **Too few** (e.g. 2 neurons in layer 1): cannot close a circle -> underfitting (high train AND test loss). Minimum to enclose a region in 2D: 3 lines (triangle).
- **Enough** (circle: ~3-4 neurons in 1 hidden layer): solves it.
- **Too many** with little/noisy data: fits the noise -> overfitting (train loss down, test loss up). Also slower training, more dead ReLUs.
- Fixes when big: more data, regularization (L2), early stopping. Better features (x1^2, x2^2) beat brute-force neurons.
- Rule: pick capacity by watching **test loss**, not training loss.
- Source: [Goodfellow et al., Deep Learning, Ch 5.2 — Capacity, Overfitting and Underfitting](https://www.deeplearningbook.org/contents/ml.html)
