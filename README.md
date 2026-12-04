# Fatigue Crack-Growth Regression and Residual-Stress Conditions

**MECH 509/698 Failure Analysis — final project, phases I–III**  
**Author:** Elisha Falope  
**Final report format:** 5S (Seiri, Seiton, Seiso, Seiketsu, Shitsuke)

## Project question

Can ordinary least-squares (OLS) regression describe fatigue crack-growth rates as a function of stress-intensity range, and how does model prediction change when residual-stress treatment or previous overload history is considered?

## Results in one minute

| Experiment and prediction target | Validation | Main measured result |
|---|---|---|
| Virkler 2024-T3 aluminum, **derived** `da/dN` | Six specimen curves trained, two held out | R² = 0.9877; MAE = 5.39e-6 mm/cycle |
| Amjad 2024-T351 aluminum, **crack-propagation interval** (`N_failure - N_first_observed`) | Leave-one-specimen-out (14 specimens) | MAE 43,565 cycles, falling to 22,005 cycles with recorded prior-overload magnitude |
| Zangeneh Ti-6Al-4V titanium, **published** `da/dN` | Three leave-one-ΔK-level-out folds, both treatments held out at each level | Interaction-model MAE 2.014e-5 vs. Paris-only 2.278e-5 mm/cycle; **RMSE worsened** |

**Critical scientific limitations:** The Virkler points are digitized and their rates and ΔK are derived. The Amjad response is **cycles**, not `da/dN`. The six Zangeneh rows are published aggregate experimental rate values, *not six independently tested specimens*. Residual-stress **condition** is encoded as 0/1; exact local residual stress (MPa) is not paired with each row. There is **no demonstrated cross-material or unseen-treatment validation**. Results are exploratory, not deployment-ready.

## Installation (Python 3.10+)

```bash
# From the repository root:
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate
pip install -r requirements.txt
```

## Reproduce all analyses and plots

```bash
python -m src.fcg_analysis
python -m unittest discover -s tests -v
```

Offline execution is supported: the three small CSVs included under `data/raw/` are sufficient. Script generates `outputs/metrics/all_model_metrics.json`, detailed prediction CSVs and six PNG figures.

## Project structure

```text
.
├── README.md                 # install and quick start
├── requirements.txt          # dependency constraints
├── src/fcg_analysis.py       # executable deterministic analysis
├── tests/test_analysis.py    # regression and integrity tests
├── data/raw/                 # source-derived CSVs with provenance
├── notebooks/                # runnable Colab reproduction notebook
├── outputs/figures/          # generated result charts
├── outputs/metrics/          # generated predictions and metrics
├── report/                   # consolidated final 5S report (.md, .pdf)
├── slides/                   # historical phases I, II, III presentations
└── docs/                     # user guide, data dictionary, quality checks, sustainability
```

## All phases in sequence

**Phase I — Sort and Set in Order.** Research question, UniGrow literature context, selection of linearized Paris law and specimen-grouped testing plan. Phase I's UniGrow material is **literature background**, not the experimental dataset used for Phase II testing.

**Phase II — Shine.** Git repository exploration, experimental Virkler dataset excerpt, data preparation, OLS regression and two held-out specimen predictions. The official AWS example repository was cloned and a regression example located, but execution of that exact provided notebook is **not documented** in the surviving work.

**Phase III — Standardize and Sustain.** Build reproducible workflow and analyze new experimental residual-stress/loading conditions. Includes an Amjad propagation-interval case study and a Zangeneh direct `da/dN` exploratory validation, both with stated limitations.

## Data and methods

- `data/raw/virkler_digitized_80_points.csv`: 80-digitized-point **third-party excerpt** of a classic experimental study; **not the unmodified original laboratory measurements**. Crack-growth rates and ΔK are computed using a central-gradient rule and geometry/load assumptions.
- `data/raw/amjad_2017_14_specimens.csv`: 14 specimen records from Amjad et al. (2017), Tables 2–3; cold expansion and prior overload; target is observed crack-propagation interval, not Paris-law growth rate.
- `data/raw/zangeneh_2022_table2_six_rate_rows.csv`: the six values from Zangeneh et al. (2022), Table 2, three ΔK values × two treatment conditions; use of numeric residual-stress magnitude is *not* justified by the source table.

See [DATA_DICTIONARY](docs/DATA_DICTIONARY.md), [VALIDATION](docs/RESULTS_VERIFICATION.md), and the [Final 5S Report](report/Final_Project_Report_5S.md).

## Documentation and maintenance

- Naming: snake_case code variables; `*_mm_cycle`, `*_MPa`, `*_MPa_sqrt_m` unit suffixes; one observation per CSV row.
- Plot methods and preprocessing are deterministic. Never mix the interval target with `da/dN`.
- Preserve dataset provenance in any future extension; do not fabricate residual stress magnitudes.
- For future models, maintain specimen/group splits and compare metrics in **physical** units as well as log space.
- See `docs/USER_GUIDE.md`, `docs/CHANGELOG.md`, and `docs/PROJECT_CHECKLIST.md`.

## Citations

1. Virkler, D. A., Hillberry, B. M., & Goel, P. K. (1979). *The statistical nature of fatigue crack propagation.*
2. Amjad, K., et al. (2017). *The interaction of fatigue cracks with a residual stress field using thermoelastic stress analysis and synchrotron X-ray diffraction experiments.* *Royal Society Open Science, 4*, 171100. https://doi.org/10.1098/rsos.171100. Public archive: https://doi.org/10.5061/dryad.51256
3. Zangeneh, A., Sattarifar, I., & Noghabi, M. (2022). *The study on the influences of residual stresses on fatigue crack propagation in titanium alloy specimens.* *Journal of Mechanical Engineering and Sciences, 16*(4), 9187–9196. https://doi.org/10.15282/jmes.16.4.2022.04.0728
4. Kim, J., et al. (2019). *Methodology for Evaluation of Residual Stress Effect on Small Corner-Crack Initiation and Growth.* *Materials, 12*(18), 2904. https://doi.org/10.3390/ma12182904

## Submission instructions

The course rubric requires **your own public or authorized GitHub repository URL**. This project is published in your private repository: https://github.com/elishafree-dot/Failure-Analysis-Final-Project. Give Dr. Hafezi authorized access before submitting that link; do **not** submit the upstream `aws/amazon-sagemaker-examples` URL as if it were your own final project.

The separate Phase III recording is described by the course announcement. Any upload, academic-integrity, or remaining course-specific instructions are controlled by Brightspace.
## Current GitHub files and presentation evidence

This public repository includes the executable Python source, three source CSV datasets, tests, a runnable Colab entry notebook, 5S final report in Markdown and PDF, six generated figures, and supporting documentation. Reproduce the analyses with `python -m src.fcg_analysis`; GitHub Actions has also run the verification tests.

**Original submitted presentations** (uploaded without changing slide content; original filenames restored):

- [Phase I — MECH509_PhaseI_Elisha_Falope (1)(1).pptx](slides/MECH509_PhaseI_Elisha_Falope%20%281%29%281%29.pptx)
- [Phase II — MECH509_PhaseII (1).pptx](slides/MECH509_PhaseII%20%281%29.pptx)
- [Phase III — MECH509_PhaseIII.pptx](slides/MECH509_PhaseIII.pptx)

The PDF report is at [report/Final_Project_Report_5S.pdf](report/Final_Project_Report_5S.pdf). These historical slide files document phase submissions; the final report integrates and extends the analyses. For submission status see [Final submission steps](docs/FINAL_SUBMISSION_STEPS.md). As the repository is **public**, Dr. Hafezi can open the GitHub link without a collaborator invitation.
