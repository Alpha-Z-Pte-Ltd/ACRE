<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/acre-wordmark-dark.svg">
    <img src="docs/assets/acre-wordmark-light.svg" alt="ACRE: Algorithm Construction, Reuse and Evolution" width="400">
  </picture>
</p>

<h3 align="center">Large language models construct and evolve reusable optimization algorithms</h3>

<p align="center">
  This repository accompanies the paper of the same title. It lets readers
  <b>see, rerun and extend the results reported in the paper</b>.
</p>

<p align="center">
  <a href="#1-supplementary-information-page-see-the-results"><img src="https://img.shields.io/badge/supplementary-information-2f6699?style=flat-square" alt="Supplementary information"></a>
  <a href="https://colab.research.google.com/github/Alpha-Z-Pte-Ltd/ACRE/blob/main/notebooks/reproduce.ipynb"><img src="https://img.shields.io/badge/Colab-rerun%20the%20results-a77c40?style=flat-square&logo=googlecolab&logoColor=white" alt="Open in Colab"></a>
  <a href="https://github.com/Alpha-Z-Pte-Ltd/ACRE/releases/latest"><img src="https://img.shields.io/badge/release-v1.0-9b6a92?style=flat-square" alt="Release v1.0"></a>
  <a href="https://github.com/Alpha-Z-Pte-Ltd/ACRE/releases/latest/download/ACRE_tutorial.mp4"><img src="https://img.shields.io/badge/tutorial-3%20min-3b4048?style=flat-square" alt="Tutorial video, 3 minutes"></a>
  <img src="https://img.shields.io/badge/platform-macOS-6b6f76?style=flat-square&logo=apple&logoColor=white" alt="macOS">
  <img src="https://img.shields.io/badge/python-3.10%2B-6b6f76?style=flat-square&logo=python&logoColor=white" alt="Python 3.10 or later">
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/acre-loop-dark.svg">
    <img src="docs/assets/acre-loop-light.svg" alt="ACRE constructs a formulation, evaluation materials and algorithms from a plain-language description, stores them as a reusable record, retrieves the record for new descriptions, and lets newer LLMs continue evolving it; a candidate is kept only if it does better." width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/acre-stats-dark.svg">
    <img src="docs/assets/acre-stats-light.svg" alt="84% of the 169 comparable FrontierOR tasks match or beat Gurobi, with 60 s per instance against Gurobi's one hour; FrontierOR solution quality 0.84 against 0.72 for the best compared method; CO-Bench average score 0.970, the highest of six methods; 567 problems in the record library; 37 of 56 benchmark problems improved by continued evolution." width="100%">
  </picture>
</p>

<p align="center">
  <a href="#1-supplementary-information-page-see-the-results"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/acre-card-1-dark.svg">
    <img src="docs/assets/acre-card-1-light.svg" alt="1. See the results: the supplementary information page" width="32%">
  </picture></a>
  <a href="#2-colab-notebook-rerun-the-results"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/acre-card-2-dark.svg">
    <img src="docs/assets/acre-card-2-light.svg" alt="2. Rerun the results: the Colab notebook" width="32%">
  </picture></a>
  <a href="#3-acre-system-run-the-method-yourself"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/acre-card-3-dark.svg">
    <img src="docs/assets/acre-card-3-light.svg" alt="3. Run the method: ACRE.zip and a 3-minute tutorial" width="32%">
  </picture></a>
</p>

## The paper in brief

Large language models (LLMs) can design optimization algorithms, but existing
methods assume that a mathematical formulation, a feasibility check and
evaluation instances are already available. Real-world problems rarely come
with these. ACRE (Algorithm Construction, Reuse and Evolution) has three
connected components:

1. **Construction.** From a natural-language description alone, ACRE builds
   the mathematical formulation, the feasibility check, the objective and
   evaluation instances, then evolves a complementary portfolio of algorithms.

   <picture>
     <source media="(prefers-color-scheme: dark)" srcset="docs/assets/fig1a-dark.svg">
     <img src="docs/assets/fig1a-light.svg" alt="Fig. 1a: Module 1 builds the formulation and evaluation, Module 2 constructs and checks evaluation instances, and Module 3 generates, evaluates and selects algorithms." width="100%">
   </picture>
   <picture>
     <source media="(prefers-color-scheme: dark)" srcset="docs/assets/fig1b-dark.svg">
     <img src="docs/assets/fig1b-light.svg" alt="Fig. 1b: in each generation, every operator proposes one candidate and complementary selection keeps k algorithms." width="100%">
   </picture>
   <picture>
     <source media="(prefers-color-scheme: dark)" srcset="docs/assets/fig1c-dark.svg">
     <img src="docs/assets/fig1c-light.svg" alt="Fig. 1c: the pattern of failed runs directs review to Module 1, Module 2 or Module 3, or evolution continues." width="100%">
   </picture>

2. **Reuse.** Each result is stored with the problem it was built for, so that
   a new description can be matched to it and the stored algorithms returned
   without rebuilding them.

   <picture>
     <source media="(prefers-color-scheme: dark)" srcset="docs/assets/fig2ab-dark.svg">
     <img src="docs/assets/fig2ab-light.svg" alt="Fig. 2a,b: a reusable optimization record and its search card; a new description is matched to stored records by retrieval-augmented generation and the stored algorithms are reused." width="100%">
   </picture>

3. **Continued evolution.** Newer LLMs continue from stored algorithms; a
   candidate is kept only if it beats its predecessors under the same
   evaluation.

   <picture>
     <source media="(prefers-color-scheme: dark)" srcset="docs/assets/fig2c-dark.svg">
     <img src="docs/assets/fig2c-light.svg" alt="Fig. 2c: uninformative instances are renewed, a newer LLM proposes candidates, and the leading algorithms are kept for the next review." width="100%">
   </picture>

The paper evaluates ACRE on two benchmarks. On 20 hard FrontierOR tasks, ACRE
returned feasible solutions for all 100 instances and reached a
solution-quality score of 0.84, against 0.72 for the best compared method.
Across all 179 FrontierOR tasks, its algorithms, given 60 s per instance,
matched or beat the one-hour solutions of the commercial solver Gurobi on 142
of the 169 comparable tasks (84%).
On 36 CO-Bench problems, it achieved the highest average score (0.970), valid
rate and survival rate among six methods. ACRE's record library holds 567
problems, and a newer LLM continuing from the stored records of the 56
benchmark problems improved 37 of them without rebuilding them.

## Where to check each part of the paper

| Paper | Check it with |
|---|---|
| Results 1, Fig. 1: construction from a description | **1** (tab *Models & algorithms*) and the `frontieror/`, `cobench/` directories: the formulation, checker, objective, instances and algorithms ACRE built for each problem |
| Results 2, Fig. 2: reuse and continued evolution | **3**: the system, with retrieval and continued evolution |
| Results 3, Fig. 3: FrontierOR | **1** (tab *FrontierOR*) for the per-instance results of the 20 tasks (Fig. 3a–d) and of all 179 tasks against Gurobi (Fig. 3e), also in `results/data/`; **2** to rerun the 20 tasks |
| Results 4, Fig. 4: CO-Bench | **1** (tab *CO-Bench*) for the per-instance results; **2** to rerun them |
| Results 5, Fig. 5: reuse and continued evolution of stored records | **1** (tab *Results overview*) and `figures/data/fig5_cost.json` for the cost of construction and retrieval; the updated portfolios in `frontieror/` and `cobench/` for continued evolution (per-problem results in Supplementary Note 5) |
| Methods: prompts of the three modules and six operators | **1** (tab *Prompts*) and `prompts/operators/` |

## 1. Supplementary information page: see the results

**File:** [`ACRE_supplementary_information.html`](ACRE_supplementary_information.html).
Download it and open it in a web browser. It is a single self-contained page
with five tabs:

| Tab | Contents |
|---|---|
| Results overview | The paper's five figures |
| Prompts | The core prompt of each of the three modules and the prompts of the six evolution operators |
| FrontierOR | Per-task and per-instance results, in two views: the 20 tasks of Fig. 3a–d and all 179 tasks of Fig. 3e; ACRE's objective, the Gurobi reference and the gap |
| CO-Bench | Per-problem and per-instance scores for the 36 problems, with the reference values |
| Models & algorithms | For every problem, what ACRE built from its description: mathematical model, feasibility check, objective, evaluation instances and algorithms |

Formula rendering and code highlighting load from cdnjs when online. Offline,
the page still works and shows formulas and code as plain text.

## 2. Colab notebook: rerun the results

**Notebook:** [`notebooks/reproduce.ipynb`](notebooks/reproduce.ipynb)
([open in Colab](https://colab.research.google.com/github/Alpha-Z-Pte-Ltd/ACRE/blob/main/notebooks/reproduce.ipynb)).
No local installation or API key is needed.

This shows that the results in Figs. 3 and 4 come from the algorithms in this
repository. Choose a FrontierOR task or a CO-Bench problem, and the notebook:

1. downloads the official benchmark instances, pinned to the version used in
   the paper;
2. runs ACRE's algorithms on them under the paper's time limits;
3. checks each solution with the official checker;
4. puts the outcome next to the paper's value for each instance.

Time-limited search is not exactly deterministic, so individual runs can
differ slightly from the recorded values.

## 3. ACRE system: run the method yourself

> **Mac only.** The ACRE system currently runs only on Apple computers
> (macOS). Windows, Linux and other systems are not supported yet. Please use a
> Mac to run and verify it. Without a Mac, you can still check the results in
> Figs. 3 and 4 with the [Colab notebook](#2-colab-notebook-rerun-the-results),
> which runs in a web browser.

**Download:** [ACRE.zip](https://github.com/Alpha-Z-Pte-Ltd/ACRE/releases/latest/download/ACRE.zip)

**Tutorial video (3 min, with narration):** [ACRE_tutorial.mp4](https://github.com/Alpha-Z-Pte-Ltd/ACRE/releases/latest/download/ACRE_tutorial.mp4)

<img src="docs/assets/acre-tutorial.gif" alt="ACRE tutorial recorded from the reviewer package: build algorithms from a description, reuse a stored record and continue evolving it." width="100%">

Sections 1 and 2 cover what ACRE produced for the two benchmarks. This package
is the system that produced it, so the method itself can be tried on a new
problem:

| Component in the paper | What you can do with the system |
|---|---|
| Construction | Enter a natural-language description; ACRE builds the formulation, feasibility check, objective, evaluation instances and algorithm portfolio |
| Reuse | Enter a new description and see it matched against the authors' record library; use a matching record directly |
| Continued evolution | Continue evolving a retrieved or newly built portfolio with a newer LLM under the same evaluation |

ACRE runs locally and is used through a browser page. Model calls use your own
Codex, Claude or OpenRouter account. Quick start (Python 3.10 or later):

```sh
unzip ACRE.zip && cd ACRE
python3 -m venv data/venv
source data/venv/bin/activate
python -m pip install -r requirements.txt
python setup_runtime.py        # checks the CBC solver used by PuLP
python portal.py               # then open http://127.0.0.1:8898
```

Choose the model service under **Settings** in the page. The package runs on
macOS, where algorithms are scored in the built-in sandbox. It connects
read-only to the authors' record library, so retrieval and reuse work on the
records built for the paper; your own runs stay on your computer. Reasoning
effort defaults to the paper's setting (very high).
The package's own `README.md` gives the full setup and maps each part of the
paper to the code.

## Repository contents

<details>
<summary>Directories, file formats and the updated portfolios</summary>

| Directory | What it holds |
|---|---|
| [`frontieror/`](frontieror/) | The 20 FrontierOR tasks, one directory per task, plus the evaluation harness |
| [`cobench/`](cobench/) | The 36 CO-Bench problems, one directory per problem, plus the evaluation harness |
| [`results/`](results/) | The per-instance results as CSV/JSON tables in `results/data/` |
| [`prompts/operators/`](prompts/operators/) | The prompts of the six evolution operators |
| [`figures/`](figures/) | Scripts and data that draw Figs. 1–5 |
| [`notebooks/`](notebooks/) | The Colab notebook of section 2 |

Each task or problem directory holds what ACRE built from the problem's
description:

- `formulation.md`: the mathematical model;
- `checker.py`: the feasibility check;
- `objective.py`: the objective;
- `instances/`: the evaluation instances;
- `algorithms/`: the algorithm portfolio; files are named by the IDs used in
  the result tables.

The portfolios of 49 of the 56 problems were updated by the continued
evolution with a newer LLM reported in the paper (Supplementary Note 5); the
stored portfolios were kept for FrontierOR tasks 01 and 05 and CO-Bench
problems 04, 07, 18, 20 and 30. Their directories hold the updated
portfolio and evaluation instances and, for the 16 problems whose problem type
was revised, the updated formulation, checker and objective; the result tables
give the paper's results and algorithm IDs.

The adapters that convert official benchmark instances into the task format
are `adapter.py` in each FrontierOR task and `cobench/harness/` for CO-Bench.

</details>

## Running the benchmarks locally

<details>
<summary>Run the checks of the Colab notebook on your own machine</summary>

These steps do what the Colab notebook does, on your own machine. The scripts
below download the official benchmark data.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python setup_runtime.py   # checks the CBC solver used by PuLP; links a native build on Apple Silicon
```

- **FrontierOR:** run `python frontieror/harness/fetch_official.py --out <dir>`.
  It downloads from Hugging Face `frontieror/FrontierOR` the revision used in
  the paper, pinned by default; later revisions changed some checkers and
  reference solutions. Then follow [`frontieror/README.md`](frontieror/README.md).
  Each algorithm runs for 60 s on a single core.
- **CO-Bench:** run `python cobench/harness/fetch_data.py <dir>`. It downloads
  the Hugging Face dataset `CO-Bench/CO-Bench`, pinned to the tested revision.
  Then follow [`cobench/README.md`](cobench/README.md). Each test instance is
  limited to 10 s.

All 20 FrontierOR tasks and all 36 CO-Bench problems have adapters. For every
adapter, a full run of its task's algorithms on the official instances was
checked against the recorded results.

To redraw the figures, run `python figures/build_figures.py`; see
[`figures/README.md`](figures/README.md) for requirements.

</details>
