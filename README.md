# perceptron-trainer

Train a binary perceptron for a fixed number of passes over labeled feature rows.

## Python API

```python
from perceptron_trainer import solve
weights, bias = solve(X, y, epochs=10, rate=1)
```

`X` contains equal-length numeric feature rows. `y` must contain labels `-1` or `1`. The return value is `(weights, bias)`; prediction can use the sign of `sum(w_i * x_i) + bias`. Rows are processed in the input order.

```python
from perceptron_trainer import solve
weights, bias = solve([[0], [1]], [-1, 1])
print(weights, bias)  # ([1.0], 0.0)
```

This is a simple online perceptron, not a probabilistic classifier. Data that is not linearly separable may not converge.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
