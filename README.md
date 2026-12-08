# AIPI 530 Case Study: Oklahoma Mothers' Milk Bank Collection Routing

One-week milk collection plan for the 36 OMMB depots: which depots ship directly, which receive a truck pickup, and the ordered stops on each daily route (at most 5 routes, 720 driving minutes each).

| Plan | Method | Weekly cost | Routes | Status |
| --- | --- | --- | --- | --- |
| Solution 1 (Part A) | Greedy nearest-neighbor heuristic | \$846.37 | 5 | Feasible |
| Solution 2 (Part B) | Pyomo MILP solved with HiGHS | \$655.31 | 4 | Proven optimal |
| Part B comparison | Same MILP solved with GLPK (20 min) | \$688.04 | 4 | Feasible, 15.5% gap |

## Repository layout

| Path | Contents |
| --- | --- |
| `Data/` | Input workbooks: depot list and driving distance/time for every ordered pair |
| `basic_algorithm/` | Part A heuristic (`basic_collection.py`) and its write-up (`basic_collection.md`) |
| `optimization_model/` | Part B Pyomo notebook (`optimized_collection.ipynb`), saved plans (`solution2_*.csv`) and the GLPK log |
| `Deliverables/` | Customer, algorithm and formulation documents (PDF, plus editable `.md` for Part B) |

## Setup

1. Python 3.10 or later, then from the repository root:
   ```bash
   pip install -r requirements.txt
   ```
2. Install the GLPK solver (pip does not provide it):
   ```bash
   brew install glpk                      # macOS
   conda install -c conda-forge glpk      # or, with Anaconda
   ```
   Check with `glpsol --version`. HiGHS is installed by `pip` (`highspy`).

## Running

**Part A.** From the repository root (the script reads `Data/` with relative paths):
```bash
python basic_algorithm/basic_collection.py
```

**Part B.** Open `optimization_model/optimized_collection.ipynb` and run all cells. GLPK and HiGHS each have a 20-minute time limit, so a full run takes up to 40 minutes. To re-run only the HiGHS comparison, see the note at the top of the *Compare with HiGHS* section. The notebook prints the routes, checks every operating rule, and writes the plans to `optimization_model/solution2_*.csv`.

## Editing the Part B documents

The Part B documents in `Deliverables/` have editable markdown sources. After editing a `.md` file, rebuild the PDFs (requires `pandoc` and a LaTeX install with `xelatex`):
```bash
bash Deliverables/build_pdfs.sh
```
