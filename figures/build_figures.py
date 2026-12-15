"""Draw the five figures of the paper into figures/output/ (SVG, PNG and PDF).

Usage (from the repository root):  python figures/build_figures.py

Figures 1 and 2 are schematic drawings generated from code; Figures 3-5 are drawn
from the data in figures/data/. The scripts share one process and run in this
order, so matplotlib settings made by one script carry over to the next exactly
as when the published figures were drawn.
"""
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
(HERE / 'output').mkdir(exist_ok=True)

SCRIPTS = [
    'draw_construction.py',  # Fig. 1  automated construction (schematic)
    'draw_reuse.py',         # Fig. 2  reuse and continued evolution (schematic)
    'draw_frontieror.py',    # Fig. 3  FrontierOR
    'draw_cobench.py',       # Fig. 4  CO-Bench
    'draw_cost.py',          # Fig. 5  computational cost
]

if __name__ == '__main__':
    for script in SCRIPTS:
        runpy.run_path(str(HERE / script), run_name='__main__')
    print('Wrote fig1-fig5 (.svg, .png, .pdf) to figures/output/')
