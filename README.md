# Alphapraxis: scoring matrix, rules and code

Supplementary material for the paper *Alphapraxis: consciousness as a self earned through action* by Naveen kumar Palani. Preprint: https://doi.org/10.5281/zenodo.25638112

Alphapraxis is a hypothesis about consciousness. It names four conditions that a system must meet together: learned storage, whole-system emotion, a self-loop that re-adapts when it is changed, and rich recall wiring. This repository lets you check every score, change one and see what happens, and re-run the rules and the simulation.

## What is here

| Folder | Contents |
| --- | --- |
| `data/` | `alphapraxis-scoring-matrix-v4d.xlsx`: 66 systems with their scores, the evidence behind them, 20 machines and the hold-out test. `alphapraxis-machine-list-v4.xlsx`: the machine list on its own |
| `scoring/` | The rules as code (`score.py`), the scores (`systems.py`, `machines.py`, `holdout*.py`), the evidence (`evidence.py`), and the list of undecided systems |
| `scoring/rules-v4-frozen/` | The rules as frozen before the machine list and the hold-out test, with SHA-256 hashes |
| `scoring/holdout/` | The 24-system test: accepted statuses written and hashed before scoring, and the results |
| `simulation/` | The simulation (Figure 6), the diagrams (Figures 1 to 5 and 7) and the printed checks |
| `paper/` | LaTeX source and PDF |
| `demo/` | Interactive demo and video tour |

## Run it

```
pip install -r requirements.txt
cd scoring && python score.py             # verdict for every system
python build_matrix.py                    # rebuild the spreadsheet
cd ../simulation && python simulate.py    # Figure 6 and the checks
python figures.py                         # the diagrams (uses the Inter font if installed)
```

In the spreadsheet the verdicts are formulas, so changing a score updates the verdict.

## Results in brief

- 66 systems: 24 zero points, 35 patterned observers and 7 functions when untested criteria are counted low. Verdicts that depend on an untested criterion are marked provisional and name the experiment that would settle them.
- 24 held-out systems: 15 hits, 0 misses, 9 provisional.
- 20 machines: no firm zero point.

## Please read before relying on it

- The scoring was done by an AI system (Claude, Anthropic) under the author's direction. The scorer knew the theory, so none of the scoring is blind. Independent scoring would be a stronger test.
- Agreement with accepted cases shows consistency. It does not show that the conditions are consciousness.
- The Evidence tab says how each source was checked. Some were matched to their bibliographic record only, without re-reading the full text.
- Simulation parameters were chosen by hand and are not fitted to data.
- Numbers such as #65 refer to the author's internal decision log.

## Licence

Code: MIT (`LICENSE`). Data, text and figures: CC BY 4.0 (`LICENSE-CC-BY-4.0.txt`).
