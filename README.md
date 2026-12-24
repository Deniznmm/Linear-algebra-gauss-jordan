# Gauss-Jordan Elimination

A small, dependency-free Python tool that performs Gauss-Jordan elimination and prints every row operation along the way.

## Features

- **Solve a linear system** `Ax = b`: reports a unique solution, infinitely many solutions (with free variables), or no solution
- **Invert a square matrix**, with singular matrices detected
- **Compute the rank** of a matrix
- Partial pivoting (the largest available pivot is chosen in each column)
- Accepts integers, decimals and fractions such as `3/4`

## Usage

Requires Python 3.6 or later.

```bash
python gauss_jordan.py
```

Pick an option from the menu; option 4 runs a built-in demo.

### As a module

```python
from gauss_jordan import solve_system, inverse, rank

solve_system([[1, 1, 1], [0, 2, 5], [2, 5, -1]], [6, -4, 27], verbose=False)
# x1 = 5, x2 = 3, x3 = -2

inverse([[2, 1], [5, 3]], verbose=False)
rank([[1, 2], [2, 4]])  # 1
```
