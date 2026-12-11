i am building a 1d wire heat solver for cryogenic system without any library 
and a 100k parameters ai in [numpy] and a 10k neurons custom architecture ai in [pytorch] 
and comparing it against ansys as a benchmark and bind it in a complete end to end workflow 

# Cryo Heat Solver

1D heat solver for a cryogenic copper wire, built three ways: my own
finite-difference solver, an AI surrogate, and Ansys. (Status: Week 1)

## What works now
Constant-k rod: analytic T(x) plot and heat flow Q.

![T(x)](analytic.png)

## How to run
python plot_analytic.py     (jo bhi tera file path ho)

## Concepts (my words)
- T(x): temperature at each point of the rod
- Q = k·A·(T_hot − T_cold)/L: heat flow rate in W
- Steady state, constant k: T(x) is a straight line

## Roadmap
Own solver, then AI surrogate, then Ansys, then benchmark all three.

## What's in this repo
Numerical methods and scientific computing experiments in Python:

- `thomas_algorithm_optimized.py` — Thomas algorithm for tridiagonal systems, O(N) time, O(N) space, with residual error check (`|Ax − b|`)
- `thomas_algorithm_my_style_on2.py` — earlier O(N) variant with zero-pivot checks
- `linear_equation_solver_optimized.py` — Gaussian elimination solver for general linear systems
- `analytic.py`, `graph.py`, `plot_analytics.py`, `plot.py` — 1D steady-state heat conduction: analytic solution and plots
- `material_database.py` — material property data for the heat solver
- `numpy- linear equation solver.py`, `import numpy as np.py`, `riemann summation.py`, `riemann summation optimized.py`, `summation function.py` — smaller NumPy/math experiments
- `data.npz`, `*.png` — saved simulation data and figures

## Progress log
Daily work journal (wins and wasted days both): [log.md](log.md)
