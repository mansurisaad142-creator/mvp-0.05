i am building a 1d wire heat solver for cryogenic system without any library 
and a 100k parameters ai in [numpy] and a 10k neurons custom architecture ai in [pytorch] 
and comparing it against ansys as a benchmark and bind it in a complete end to end workflow 

# Cryo Heat Solver

[![pytest](https://github.com/mansurisaad142-creator/mvp-0.05/actions/workflows/pytest.yml/badge.svg)](https://github.com/mansurisaad142-creator/mvp-0.05/actions/workflows/pytest.yml)

1D heat solver for a cryogenic copper wire, built three ways: my own
finite-difference solver, an AI surrogate, and Ansys. (Status: Week 3 Complete)

## What works now
- Constant-k rod: analytic T(x) plot and heat flow Q
- Solver benchmark: Thomas vs Gaussian elimination vs NumPy — timing, accuracy check, and plots
- **NEW:** 1D steady-state heat equation with uniform heat generation
  - Finite difference method + Thomas algorithm
  - Analytical solution comparison
  - Error ~1e-12 (verified)

![T(x)](temperature_distribution.png)
![timing](timing_GET_vs_thomas.png)
![steady state](steady_state_comparison.png)

## How to run
```bash
python plot_analytics.py                   # Week 1: analytic solution
python "timing plot of GET vs thomas.py"   # Week 2: solver benchmark
python steady_state_solver.py             # Week 3: steady-state solver
python -m pytest -v                       # tests
```

## Concepts (my words)
- T(x): temperature at each point of the rod
- Q = k·A·(T_hot − T_cold)/L: heat flow rate in W
- Steady state, constant k: T(x) is a straight line
- With heat generation: T(x) becomes parabolic (hotter in center)
- Central difference: exact for quadratic functions → error ~1e-12

## Roadmap
Own solver → AI surrogate → Ansys → benchmark all three

## What's in this repo
Numerical methods and scientific computing experiments in Python:

### Core Solvers
- `steady_state_solver.py` — **Week 3**: 1D steady-state heat equation solver (finite difference + Thomas algorithm)
- `thomas_algorithm_simple.py` — Thomas algorithm for tridiagonal systems
- `thomas_algorithm_optimized_ai_assistance.py` — Optimized Thomas algorithm with residual check
- `linear_equation_solver_optimized.py` — Gaussian elimination solver

### Benchmarks & Analysis
- `timing plot of GET vs thomas.py` — Thomas vs Gaussian vs NumPy benchmark
- `benchmark thomas vs gauss vs numpy.py` — Alternative benchmark script

### Analytics & Plotting
- `analytic.py`, `graph.py`, `plot_analytics.py`, `plot.py` — 1D heat conduction analytics
- `# steady state testing with internal heat generation.py` — Steady-state with heat generation testing

### Utilities
- `material_database.py` — Material property data
- `numpy- linear equation solver.py`, `riemann summation.py`, `summation function.py` — Smaller experiments
- `*.png`, `*.pdf` — Saved data and figures

### Tests
- `tests/test_analysis.py` — pytest suite for heat-transfer functions (`heat_rate`, `thermal_resistance`, `temperature_on_point`, `plot_temperature_distribution`) in `analytic.py`

## Progress log
Daily work journal (wins and wasted days both): [log.md](log.md)
