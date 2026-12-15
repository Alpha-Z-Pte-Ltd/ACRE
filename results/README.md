# Results

Per-instance results behind Figs. 3 and 4 of the paper *Large language models construct and evolve reusable optimization algorithms*.

- FrontierOR self-evolution subset: 20 tasks x 5 official large instances (100 instances, 750 algorithm runs).
- FrontierOR, all tasks: 179 tasks, of which 169 are compared with the Gurobi reference on their official instances (984 instances, 901 compared); Fig. 3e.
- CO-Bench: 36 problems, 6,155 instances.

The per-instance results of the other methods compared in Figs. 3 and 4 are in `frontieror_comparison.csv` and in the `lace_*`, `eoh_*`, `funsearch_*` and `one_shot_*` columns of the CO-Bench tables.

The tables are in [`data/`](data/) as CSV and JSON (same columns). Empty CSV cells (JSON `null`) mean "not applicable" or "not recorded".
The `best_algorithm_file` and `algorithm_file` columns give each algorithm's path from the repository root; for the 49 problems whose portfolio was updated by the continued evolution reported in the paper (all except FrontierOR 01 and 05 and CO-Bench 04, 07, 18, 20 and 30), they refer to the paper's algorithms. To browse the results, open [`../ACRE_supplementary_information.html`](../ACRE_supplementary_information.html).

## FrontierOR

### Metrics (Fig. 3)

All four metrics are computed for every method over the same 100 official large instances.

| Metric | Definition |
|---|---|
| Execution | Fraction of instances on which the program runs without a runtime error |
| Feasibility | Fraction of instances on which a solution accepted by the official checker is returned within the time limit |
| Solution quality | Fraction of instances whose solution is feasible and whose signed gap to the Gurobi reference is at most 0.01. The five instances whose Gurobi reference is rejected by the official checker count as failures. |
| QTE (quality-time efficiency) | As solution quality, and the program finishes no later than Gurobi on that instance (both times capped at 3,600 s, with a tolerance of 0.01 s or 0.1% of Gurobi's time, whichever is larger). For ACRE, the time is that of the algorithm that produced the reported solution. |

Signed gap: `g = (u - b) / |b|` for minimization and `g = (b - u) / |b|` for maximization, where `u` is the method's objective and `b` the Gurobi reference. Negative values favour the method. Each ACRE algorithm was given 60 s per instance, and ACRE's result on an instance is the best feasible objective among the task's algorithms; the other methods' programs were given up to 3,600 s per instance.

The values of the other methods (GPT-6 Sol xhigh one-shot, EoH, OpenEvolve, CORAL) are computed from `frontieror_comparison.csv`, which records each method's result on every instance.

### `data/frontieror_summary.csv`

| Column | Meaning |
|---|---|
| `method` | Method name |
| `execution`, `feasibility`, `solution_quality`, `qte` | Metric values as plotted in Fig. 3 |
| `source` | Where the values come from |
| `tasks`, `instances` | Coverage |
| `execution_count`, `feasibility_count`, `quality_count`, `qte_count` | Numerator/denominator computed from `frontieror_comparison.csv` |

### `data/frontieror_comparison.csv` (500 rows)

One row per method and instance, for the five methods of Fig. 3a-d.

| Column | Meaning |
|---|---|
| `method` | `one_shot`, `eoh`, `openevolve`, `coral` or `acre` |
| `task_id`, `task`, `instance` | As in `frontieror_tasks.csv` and `frontieror_instances.csv` |
| `program` | For ACRE, the source file of the algorithm that produced the reported solution, relative to the repository root (empty for the other methods) |
| `execution`, `feasibility`, `quality`, `qte` | Whether the instance counts towards each metric of Fig. 3a-d |
| `objective`, `solve_seconds` | Objective reported for the solution and wall-clock time of the run |
| `reference_objective`, `reference_seconds`, `reference_valid` | Gurobi reference objective, its recorded solve time, and whether the official checker accepts it |
| `tiny_gate_failed` | `True` where the program was not run on this instance because it did not pass FrontierOR's check on the task's tiny instance (a feasible solution within 10% of the Gurobi reference); the instance then counts as a failure (one-shot only) |
| `quality_withdrawn` | `True` where the objective reported by the program was recomputed independently and the instance no longer counts towards solution quality and QTE (EoH and OpenEvolve on `adulyasak2015`) |

### `data/frontieror_tasks.csv` (20 rows)

| Column | Meaning |
|---|---|
| `task_id` | Directory name in `frontieror/` (e.g. `01_adulyasak2015`) |
| `task` | FrontierOR task identifier |
| `problem` | Short English problem name |
| `sense` | `min` or `max` |
| `instances` | Official large instances (always 5) |
| `feasible_instances` | Instances with at least one feasible algorithm run |
| `valid_references` | Instances whose Gurobi reference is accepted by the official checker |
| `quality_hits` | Instances counted towards solution quality |
| `better`, `ties`, `worse`, `reference_invalid` | Verdict counts (see below) |
| `algorithms` | Algorithms evaluated for the task |
| `feasible_runs`, `runs` | Feasible algorithm x instance runs, and all runs |

### `data/frontieror_instances.csv` (100 rows)

| Column | Meaning |
|---|---|
| `task_id`, `task`, `problem`, `sense` | As above |
| `instance` | Official large instance, `large_1` ... `large_5` |
| `acre_objective` | Best feasible objective among the task's algorithms |
| `best_algorithm` | Algorithm that achieved `acre_objective` (the first by name if several tie) |
| `best_algorithm_file` | Path of that algorithm's source file, relative to the repository root |
| `gurobi_reference` | Gurobi reference objective provided by FrontierOR |
| `reference_valid` | `True` if the official checker accepts the Gurobi reference |
| `signed_gap` | `g` as defined above (empty if the reference is invalid) |
| `verdict` | `better` (g < 0), `tie` (abs(g) < 5e-5, shown as 0.00%), `worse` (g > 0), `reference_invalid` |
| `quality_pass` | `True` if `g <= 0.01` (empty if the reference is invalid) |
| `feasible_algorithms`, `algorithms` | Algorithms with a feasible run on this instance, and algorithms run |

### `data/frontieror_runs.csv` (750 rows)

| Column | Meaning |
|---|---|
| `task_id`, `task`, `instance` | As above |
| `algorithm`, `algorithm_file` | Algorithm identifier and source file path |
| `status` | `feasible` (accepted by the official checker), `infeasible` (rejected by the official checker) or `no_solution` (no solution returned, e.g. timeout) |
| `objective` | Objective value of a feasible run (empty otherwise) |
| `runtime_s` | Wall-clock time of the run in seconds |

### All tasks (Fig. 3e)

Each algorithm of a task's stored portfolio was run for 60 s on a single core per official instance (the tiny instance and up to five large instances); ACRE's result on an instance is the best feasible objective among these runs. The Gurobi references are quoted from FrontierOR and were obtained with up to one hour per instance. The signed gap is defined as above; `match` means abs(g) <= 1e-6. Each task is placed in one band by its median gap: the median of its signed gaps over the instances on which ACRE returned a feasible solution, taking the lower middle value for an even number of instances. Ten tasks are not compared because errors or contradictions in their official materials invalidate the Gurobi reference.

#### `data/frontieror_full_tasks.csv` (179 rows)

| Column | Meaning |
|---|---|
| `task` | FrontierOR task identifier |
| `sense` | `min` or `max` |
| `compared` | `True` if the task is compared with the Gurobi reference |
| `instances`, `compared_instances` | Official instances, and those with a feasible ACRE solution and a valid reference |
| `better`, `match`, `behind` | Compared instances with g < -1e-6, abs(g) <= 1e-6 and g > 1e-6 |
| `median_gap` | Median signed gap as defined above |
| `band` | Band of Fig. 3e: `Better than Gurobi`, `Match`, `Behind by ≤1%`, `Behind by 1–5%`, `Behind by 5–10%` or `Behind by >10%` |
| `reason` | Why a task is not compared (empty otherwise) |

#### `data/frontieror_full_instances.csv` (984 rows)

| Column | Meaning |
|---|---|
| `task`, `sense` | As above |
| `instance` | Official instance, `tiny` or `large_1` ... `large_5` |
| `gurobi_reference` | Gurobi reference objective provided by FrontierOR |
| `acre_objective` | Best feasible objective among the task's algorithms (empty if none) |
| `signed_gap` | `g` as defined above (empty if not compared) |
| `status` | `compared`, `no_feasible_solution` (no feasible solution within 60 s) or `not_comparable` (the reference cannot be compared) |

## CO-Bench

### Metrics (Fig. 4)

| Metric | Definition |
|---|---|
| Instance score | Compares the objective `u` with the reference value `b` (the optimal or best-known value): 1 if `u` equals or improves on `b`, otherwise `min(abs(u), abs(b)) / max(abs(u), abs(b))`; 0 for an error, timeout or infeasible solution. Instances whose reference value is 0 follow the official CO-Bench scoring rule. |
| Average score | Instance scores averaged within each problem, then across the 36 problems |
| Valid rate | Fraction of problems for which a feasible solution is returned on every instance |
| Survival rate | Share of instances with a score above 0.99 (at least 0.99 for the other methods); per-problem values (`acre_survival`) averaged over the 36 problems |

For each instance, ACRE's result is the best feasible result of its algorithm portfolio, and LACE's the best of its ten programs; the other methods run one program. Every program had 10 s per instance.

The classical solver's values are quoted from Figure 3 of CO-Bench (Sun, W., Feng, S., Li, S. & Yang, Y., *CO-Bench: Benchmarking Language Model Agents in Algorithm Search for Combinatorial Optimization*, Proceedings of AAAI 40, 33126-33134, 2026, https://doi.org/10.1609/aaai.v40i39.40596). The values of the other methods (LACE, EoH, FunSearch and GPT-6 Sol xhigh one-shot) are computed from their per-instance results in `cobench_instances.csv`, scored with the official CO-Bench evaluator.

### `data/cobench_summary.csv` (6 rows)

| Column | Meaning |
|---|---|
| `method`, `group` | Method name and group (as in Fig. 4) |
| `average_score`, `valid_rate`, `survival_rate` | Values as plotted in Fig. 4 |
| `source` | Where the values come from |
| `problems`, `instances` | Coverage (instances not given for the quoted classical solver) |

### `data/cobench_problems.csv` (36 rows)

| Column | Meaning |
|---|---|
| `problem_id` | Directory name in `cobench/` (e.g. `01_aircraft_landing`) |
| `problem`, `category` | CO-Bench problem name and category |
| `instances` | Instances listed for the problem |
| `official_reference_share` | Share of instances whose reference value is taken from the official CO-Bench configuration |
| `acre_avg_score`, `acre_survival` | Mean instance score and share of instances with score > 0.99 |
| `acre_above_reference` | Instances on which ACRE's objective improves on the reference value |
| `lace_*`, `eoh_*`, `funsearch_*`, `one_shot_*` | For each other method: `avg_score` (mean instance score), `survival` (share of instances with a score of at least 0.99) and `valid` (`True` if every instance has a feasible solution) |
| `classical_solver_score` | Per-problem score of the classical solver from the CO-Bench appendix tables |

### `data/cobench_instances.csv` (6,155 rows)

| Column | Meaning |
|---|---|
| `problem_id`, `problem` | As above |
| `instance`, `case` | Instance file and case index within the file |
| `split` | `train` or `test`, as labelled in the instance source |
| `objective_direction` | Whether larger or smaller objective values are better for the values listed |
| `reference_value` | Optimal or best-known value used for scoring |
| `reference_source` | `official` (CO-Bench configuration) or `supplementary` (best-known value listed in the LACE supplementary data) |
| `acre_objective`, `acre_score` | ACRE's objective and instance score |
| `best_algorithm`, `best_algorithm_file` | Algorithm that achieved `acre_objective` (one of them if several tie) and its source file path (empty where not recorded) |
| `lace_objective`, `lace_score`, `eoh_*`, `funsearch_*`, `one_shot_*` | Each other method's objective (empty if no feasible solution was returned within the time limit) and instance score; for LACE, the best of its ten programs |
