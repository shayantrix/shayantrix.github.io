---
title: "Example post: gradient descent"
date: 2027-01-01
tags: [example, optimization]
abstract: "A sample post showing the layout. Gradient descent minimises f(x) = x² by repeatedly stepping against the gradient."
figures:
  - /assets/img/example/descent.svg
math: true
---

## Description

Each step moves against the gradient with learning rate $$\eta$$:

$$x_{t+1} = x_t - \eta \nabla f(x_t)$$

## Code

```python
x, lr = 4.0, 0.2
for step in range(10):
    x -= lr * 2 * x  # gradient of x**2
print(x)
```

## Figure

![Points moving down a parabola towards the minimum]({{ '/assets/img/example/descent.svg' | relative_url }})
