# Figures

Scripts and data that draw the five figures of the paper *Large language models construct and evolve reusable optimization algorithms*.

## Usage

From the repository root:

```bash
python figures/build_figures.py
```

This writes `fig1`-`fig5` as SVG, PNG and PDF to `figures/output/`.

Requirements: the packages in the repository's `requirements.txt` (matplotlib 3.10.6, Pillow 12.0.0, CairoSVG 2.9.0, NumPy).
Figures 1 and 2 use Helvetica, Figure 5 uses Arial and Figures 3 and 4 use DejaVu Sans (bundled with matplotlib).
With these fonts available (as on macOS), the regenerated figures match the published ones. PNG files can differ in text anti-aliasing (under 0.6% of pixels) depending on the FreeType build shipped with matplotlib. SVG and PDF files differ only in embedded creation dates and internal element IDs.

## Files

| File | Figure | Content |
|---|---|---|
| `build_figures.py` | all | Entry point; runs the five scripts below in order |
| `draw_construction.py` | Fig. 1 | Automated construction: three modules, algorithm evolution across generations, failure-guided review (schematic, no data) |
| `draw_reuse.py` | Fig. 2 | Reusable records, retrieval-augmented matching and continued evolution (schematic, no data) |
| `draw_frontieror.py` | Fig. 3 | FrontierOR: execution, feasibility, solution quality and QTE for five methods (a-d); ACRE against the Gurobi reference on all tasks (e) |
| `draw_cobench.py` | Fig. 4 | CO-Bench: average score, valid rate and survival rate for six methods |
| `draw_cost.py` | Fig. 5 | Tokens and wall-clock time of construction, indexing and retrieval; tokens per call by operator and by generation |
| `data/fig3_frontieror.json` | Fig. 3 | Plotted values of a-d (panel e is drawn from `results/data/frontieror_full_*.json`) |
| `data/fig4_cobench.json` | Fig. 4 | Plotted values with the source of each comparator |
| `data/fig5_cost.json` | Fig. 5 | Cost records (see below) |

In Figs. 3 and 4, every method's values are computed from the per-instance results of its final algorithms, except the classical solver of Fig. 4, which is quoted from CO-Bench. Per-instance data behind Figs. 3 and 4 are in [`../results/`](../results/README.md).

## `data/fig5_cost.json`

| Key | Content |
|---|---|
| `constructions` | 56 builds. `total_tokens`, `wall_min`: whole build; `m3_tokens`, `m3_min`: algorithm generation (module 3); `m1_min`, `m2_min`: formulation and evaluation (module 1) and instance synthesis (module 2); `m12_tokens`: tokens of modules 1 and 2 together, split between them in proportion to `m1_min` and `m2_min` |
| `operator_calls` | 1,254 calls to the six regular operators (`O0` independent generation, `O1` refine the leader, `O2` replace the leader's framework, `O3` fuse a complementary pair, `O4` contrast strong and weak, `O5` survey all kept algorithms); `generation` 0-3 and `tokens` per call |
| `retrieval.search` | 56 retrieval requests: `tokens` and end-to-end `seconds` |
| `retrieval.index` | 11 search-card indexing measurements: `tokens` and `model_seconds` |
