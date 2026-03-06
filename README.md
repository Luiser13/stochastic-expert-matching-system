# Group 31 — Adaptive Matching for Expert Systems

## Description
Discrete-event simulation of an expert matching system with uncertain task types, based on the paper *"Adaptive Matching for Expert Systems with Uncertain Task Types"* by Shah, Gulikers, Massoulié, and Vojnović (2018).

The system simulates two experts processing tasks of two unknown types, comparing the performance of a Random matching algorithm against a Backpressure matching algorithm. Performance is measured by mean sojourn time (time a task spends in the system).

## Installation
This project is built on Python 3.12.6. Install dependencies with:
```
pip install numpy scipy matplotlib
```

Clone the repository:
```
git clone https://gitlab.tue.nl/2mbs40/academic-year-2025-2026/assignment-1/Group_31.git
```

## Project Structure

| File / Folder | Description |
|---|---|
| `simulator.py` | Core discrete-event simulation engine |
| `experiment.py` | Replication management and confidence intervals |
| `experiment_config.py` | Parameter configuration |
| `system_model.py` | Success probabilities, ψ and φ functions |
| `task.py` | Task entity with belief tracking |
| `expert.py` | Expert entity |
| `expert_pool.py` | Expert pool management |
| `matching_policy.py` | Abstract matching policy |
| `random_policy.py` | Random task selection |
| `backpressure_policy.py` | Backpressure task selection |
| `cell.py` | Grid cell container |
| `cell_partition.py` | ε-grid partition for backpressure |
| `event.py` | Event types (arrival / completion) |
| `fes.py` | Future Event Set (min-heap) |
| `system_monitor.py` | Sojourn time statistics |
| `Experiments/` | Experiment scripts for tasks 4a–4e |
| `Tests/` | Unit tests |
| `Dev Testing/` | Development and integration test scripts |

See [class_diagram.mmd](class_diagram.mmd) for the full class diagram.

## Usage
Run all experiments sequentially:
```
python Experiments/run_all.py
```

Run individual experiments:
```
python Experiments/task_4a.py
python Experiments/task_4b.py
python Experiments/task_4c.py
python Experiments/task_4e.py
```

## Authors
Jose Maria Ramos Gil Dias Batista  
Luis Rodriguez Pacheco  
Jingxuan Zhang

## Project Status
This repository is maintained by the authors listed above from 04/02/2026 – 09/03/2026