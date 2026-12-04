# User guide — MECH 509/698 fatigue modeling project

## Purpose
This repository reproduces Ordinary Least Squares regression for fatigue crack growth using published experimental tables and digitized observations. No external cloud credentials are required to execute the Python code.

## Installation
Python 3.10+ recommended. Clone this private repository using an authenticated GitHub account, then from its root:

```bash
python -m venv .venv
# On macOS/Linux: source .venv/bin/activate
# On Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.fcg_analysis
python -m unittest discover -s tests -v
```

Outputs are generated in `outputs/figures/` (PNG plots) and `outputs/metrics/` (CSV and JSON). The script uses a noninteractive Matplotlib backend so it works without a graphical environment.

## Three analyses
1. **Virkler:** Eight digitized 2024-T3 aluminum specimens, 80 a-versus-N points. Derived da/dN and ΔK from numeric differentiation and assumed plate geometry; train by six specimens, test on two. This is *derived-data* validation.
2. **Amjad:** Fourteen 2024-T351 aluminum experimental specimens. Regression target is observed propagation interval `N_failure - N_first_observed_crack` in cycles, *not* da/dN. Compares cold expansion and an overload-history feature using leave-one-specimen-out tests.
3. **Zangeneh:** Six published Ti-6Al-4V crack-growth rate rows at three ΔK values for each of two conditions (with/without induced residual stress). Leave each ΔK level out in turn. The residual-stress field is an indicator, *not* numerical residual stress in MPa.

## Interpret metrics
MAE and RMSE are expressed in **the target's units**. The Amjad result is cycles; the other two are mm/cycle. R² does not represent percent accuracy. Comparing magnitudes across different physical targets is invalid.

## Troubleshooting
- Module import error: rerun `pip install -r requirements.txt`.
- CSV not found: run at repository root and preserve `data/raw/` filenames.
- Private clone denied: authenticate using GitHub's documented options; never put an access token in source files.
- Notebook cannot find local code: run it inside a full checked-out copy of this repository.
- Scientific validation is limited: inspect `report/Final_Project_Report_5S.md` and `docs/RESULTS_VERIFICATION.md` before making any material-level prediction claim.
