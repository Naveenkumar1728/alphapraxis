# Alphapraxis: consciousness as a self earned through action

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25638112.svg)](https://doi.org/10.5281/zenodo.25638112)

Naveen kumar Palani · Preprint, version 1, December 2026 · not peer reviewed

**[Paper page](https://naveenkumar1728.github.io/alphapraxis/paper/)** · **[Read the paper (PDF)](paper/Alphapraxis-paper.pdf)** · [Zenodo record](https://doi.org/10.5281/zenodo.25638112) · [Demo video (2:53)](demo/S5-demo-video.mp4) · **[Open the interactive demo](https://naveenkumar1728.github.io/alphapraxis/demo/interactive-demo-v8.html)**

[![Clips from the demo video: a glowing thread of past moments, with patterns, rings of control and recall wiring](demo/demo-preview.gif)](demo/S5-demo-video.mp4)

*Clips from the demo video. It is a visual model of the hypothesis, not data. [Open the interactive demo](https://naveenkumar1728.github.io/alphapraxis/demo/interactive-demo-v8.html) in your browser, or download [the HTML file](demo/interactive-demo-v8.html) to use it offline.*

Alphapraxis is a hypothesis about consciousness. It pictures a system's life as a thread: single observations joined by memory, with recurring stretches stored as patterns that carry an action and an emotion. Consciousness is the zero point, the present moment of that thread. Four conditions must be met together: learned storage, whole-system emotion, a self-loop that re-adapts when it is changed, and rich recall wiring.

![The thread, its rings of control and the self band](paper/figures/fig1-thread.png)

### A whole life as one thread

[![One invented life from birth to 80, shown as a thread inside its rings of control, and the same life cut in half](demo/whole-life.png)](https://naveenkumar1728.github.io/alphapraxis/demo/interactive-demo-v8.html)

*New in the demo (29 December 2026): one invented human life, from birth to age 80. Top: the whole thread among its triggers. Bottom: the same life cut in half. The gold sleeve is the self band. Where the thread is inside it there is control, and where it slips out there is chaos. In the demo, choose "Dive into a whole life". The life is made up to illustrate the theory. It is not data.*

This repository lets you check every score, change one and see what happens, and re-run the rules and the simulation.

## What is here

| Folder | Contents |
| --- | --- |
| `data/` | `alphapraxis-scoring-matrix-v4d.xlsx`: 66 systems with their scores, the evidence behind them, 20 machines and the hold-out test. `alphapraxis-machine-list-v4.xlsx`: the machine list on its own |
| `scoring/` | The rules as code (`score.py`), the scores (`systems.py`, `machines.py`, `holdout*.py`), the evidence (`evidence.py`), and the list of undecided systems |
| `scoring/rules-v4-frozen/` | The rules as frozen before the machine list and the hold-out test, with SHA-256 hashes |
| `scoring/holdout/` | The 24-system test: accepted statuses written and hashed before scoring, and the results |
| `simulation/` | The simulation (Figure 6), the diagrams (Figures 1 to 5 and 7) and the printed checks |
| `paper/` | LaTeX source and PDF |
| `demo/` | Latest interactive demo, with the whole-life view, plus the demo and video published with version 1 |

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

## How to cite

> Palani, N. k. (2026). *Alphapraxis: consciousness as a self earned through action* (Version 1.0). Zenodo. https://doi.org/10.5281/zenodo.25638112

```bibtex
@misc{palani2026alphapraxis,
  author    = {Palani, Naveen kumar},
  title     = {Alphapraxis: consciousness as a self earned through action},
  year      = {2026},
  publisher = {Zenodo},
  version   = {1.0},
  doi       = {10.5281/zenodo.25638112}
}
```

Independent scoring, criticism and tests of the predictions are welcome: open an issue here, or write to the address in the paper.

## Licence

Code: MIT (`LICENSE`). Data, text and figures: CC BY 4.0 (`LICENSE-CC-BY-4.0.txt`).
