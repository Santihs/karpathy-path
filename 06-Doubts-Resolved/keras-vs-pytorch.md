---
tags: [course, hubia-ml-2026, tooling, pytorch, keras]
date: 2026-12-08
---
# Keras or PyTorch to learn?

**Decision: PyTorch as main tool; Keras only for HubIA assignments.**
- Roadmap (Karpathy: micrograd, makemore, nanoGPT) is all PyTorch; its API mirrors micrograd (`loss.backward()`, `optimizer.step()`).
- PyTorch dominates research papers and open-source LLM work (Hugging Face transformers defaults to it).
- PyTorch forces the explicit training loop (forward → loss → backward → step) = the concepts from this class stay visible. Keras `fit()` hides them.
- Keras 3 is multi-backend (JAX/TF/PyTorch) and good for quick prototypes — concepts transfer 1:1 (Dense = nn.Linear, softmax+sparse CE = nn.CrossEntropyLoss on logits).

Sources: [PyTorch](https://pytorch.org/), [Keras 3](https://keras.io/keras_3/), [Papers with Code trends](https://paperswithcode.com/trends)
