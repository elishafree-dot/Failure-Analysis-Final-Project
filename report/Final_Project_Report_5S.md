---
title: "Fatigue Crack-Growth Prediction and Residual-Stress Conditions"
subtitle: "Final Project Report — 5S Framework | MECH 509/698 Failure Analysis"
author: "Elisha Falope"
date: "December 3, 2026"
---

**Course:** MECH 509/698 — Failure Analysis  
**Instructor:** Dr. Hadi Hafezi  
**Author:** Elisha Falope  
**Submission type:** Consolidated final report for Phases I, II, and III  
**Project repository:** [https://github.com/elishafree-dot/Failure-Analysis-Final-Project](https://github.com/elishafree-dot/Failure-Analysis-Final-Project)  
**Research method:** Ordinary Least Squares (OLS) regression applied to published fatigue experiments

> **Executive summary.** This project investigated whether a transparent least-squares workflow can explain and predict fatigue crack-growth behavior and whether residual-stress treatments or load history matter when conditions change. In Phase I, the project was scoped around Paris' Law and a literature study of UniGrow. Phase II implemented a log-linear OLS crack-growth-rate model on eight digitized trajectories from the classic Virkler aluminum experiment, separating specimens between training and testing (held-out R² = 0.9877; MAE = 5.39 × 10⁻⁶ mm/cycle). Phase III introduced independent published experiments on residual stresses: a 14-specimen Amjad aluminum *propagation-interval* dataset and six published Zangeneh titanium *da/dN* rate entries. In the interval study, including recorded prior overload reduced cross-validated MAE from 43,565 to 22,005 cycles; in the measured-rate study, a residual-stress-condition interaction reduced MAE from 2.278 × 10⁻⁵ to 2.014 × 10⁻⁵ mm/cycle but **increased RMSE**. Thus, model performance is context-sensitive, and the limited published data do not establish a transferable quantitative effect of local residual stress in MPa. The final product is a published, versionable GitHub research repository with reproducible Python code, data, tests, figures, presentations and this 5S report.

# 1. Seiri (Sort) — Define the essentials

## 1.1 Project title and description

**Fatigue Crack-Growth Prediction and the Effect of Residual-Stress Conditions Using Ordinary Least Squares.** The final study follows a single research question across three phases: What does a Paris-law regression learn from observed fatigue-crack histories, and what happens to its predictive performance when mechanical conditions differ from those represented during fitting?

The engineering motivation is that cyclic loading can drive cracks through a component over many load cycles. Crack growth affects inspection intervals, failure prevention, and maintenance decisions. Residual stresses, although they remain when the externally applied load is removed, may shift crack opening/closure behavior and influence the measured growth rate. A reliable engineering prediction should acknowledge these effects without treating a good fit to one test as universal material behavior.

## 1.2 Problem statement

A simple regression can fit a measured relationship between crack growth rate, `da/dN`, and stress intensity range, `ΔK`. But a model calibrated on nominally identical specimens may not generalize to a changed material, overload history, stress state or residual-stress treatment. Additionally, available academic datasets contain different types of outcomes: crack length-versus-cycle histories, observed crack-propagation intervals, and directly tabulated crack-growth rates. Combining these without preserving their physical meaning would create misleading validation results.

## 1.3 Project objectives

1. Establish an interpretable fracture-mechanics regression baseline based on Paris' Law.
2. Use externally published experimental evidence, rather than using a UniGrow simulation output as a Phase II experimental source.
3. Develop clean and repeatable procedures for data loading, unit handling, engineering feature creation, specimen/group-level validation, and reporting.
4. Test how predictions behave when evaluated on unfamiliar experimental specimens, loading histories or stress-intensity conditions.
5. Distinguish a **measured residual-stress magnitude** from a treatment or overload **proxy** and avoid claiming a causal or transferable physical parameter that the source data cannot support.
6. Package readable source code, reproducible figures, documentation and a sustainable GitHub repository layout.

## 1.4 Requirements analysis and mapping to the three course phases

| Project stage | Evidence of work | Final-report 5S responsibility |
|---|---|---|
| Phase I — concept | Literature context, Paris-law model selection, planned data needs, train/test strategy | Seiri and Seiton |
| Phase II — implementation | Git cloning in Colab, digitized Virkler data, fitted OLS, two held-out specimens, plots and metrics | Seiso |
| Phase III — new-condition investigation | Amjad intervals and overload feature; Zangeneh measured rate table; model comparisons and guarded validation claims | Seiketsu and Shitsuke |
| Final integration | Executable CLI, README, unit/integrity tests, data dictionary, Markdown/PDF report, archived slide evidence | All five S sections |

These activities also map to the instructor's eight-stage machine-learning pipeline: data understanding; feature engineering; model development; model-specification choice; validation and testing; performance evaluation; interpretation; and limitations/future work.

## 1.5 Scope and explicitly excluded features

**Included:** standard OLS models; log transformations for Paris-type growth laws; three published or digitized experimental evidence sets; training/test splitting by specimen or ΔK group; MAE, RMSE, R² and residual/condition interpretation; charts and documentation.

**Excluded from the demonstrated system:** direct finite-element reconstruction of specimen-specific residual-stress fields; specimen fabrication and laboratory measurements by the project author; automatic 3D crack-path simulation; sensor streaming or remote monitoring; confirmed deployment to AWS SageMaker; a residual-stress-in-MPa regression fitted from verified point-level stress/rate pairs; and proof of accuracy on an entirely new material or entirely unseen residual-stress treatment. These exclusions are scientific boundaries, not invisible project promises.

# 2. Phase-by-phase development narrative

## 2.1 Phase I — research design

Phase I began with fatigue-crack mechanics and the UniGrow literature (Hafezi et al., 2012). This theory informed the physical interpretation of crack advance under cyclic loading. For an explainable statistical baseline, the project selected the Paris-type power law:

`da/dN = C (ΔK)^m`

Taking natural logarithms yields a linear regression equation:

`ln(da/dN) = ln(C) + m ln(ΔK)`

In that equation, `m` is the slope of the log-log curve and `ln(C)` the intercept; therefore `C = exp(intercept)`. Phase I established the method and evaluation plan but did not substantiate a trained-model result. The UniGrow study is prior theory/background, not a disguised experimental dataset.

## 2.2 Phase II — actual model implementation

Phase II used an 80-point third-party digitized excerpt of the Virkler, Hillberry and Goel experimental crack-length-versus-cycle work. Eight curves each provided ten digitized points. The processing converted cycle indices into load cycles, estimated crack growth rates from the local derivative of crack half-length, approximated `ΔK` using stated geometry and loading assumptions, and excluded end positions from the least-squares fit. This produced 64 usable observations. A specimen-grouped random split placed six whole trajectories into the training set and two whole trajectories into the test set.

Phase II also identified candidate experimental source records covering S355 steel in air and seawater, broader high-strength steels, 4330 steel, additively manufactured Inconel, and cold-sprayed metal. These records served as a literature and database survey; they should not be represented as seven fully analyzed independent experiments because some compilations overlap and not all raw datasets were processed.

The official `aws/amazon-sagemaker-examples` repository was successfully cloned in Google Colab and an XGBoost regression example located. This **does not** demonstrate that the official example notebook was executed or that AWS infrastructure was used. The independent project OLS notebook executed and produced actual numerical outputs and figures. This distinction is preserved in the final archive.

## 2.3 Phase III — effects of residual-stress treatment and load history

Phase III pivoted to residual-stress-related experimental comparisons, in particular cold expansion, induced tensile stresses and prior overloads. Because the available sources report distinct outcomes, the project uses two separate studies:

- **Amjad et al. (2017):** cold-expanded-hole aluminum specimens with 14 published specimen records. The modeled outcome is an *observed propagation interval in cycles*, calculated as failure cycle minus first-observed-crack cycle. This is **not** `da/dN`. The comparison asks whether the previous overload magnitude predicts interval variation beyond the cold-expansion indicator.
- **Zangeneh et al. (2022):** Ti-6Al-4V titanium single-edge-notched bending specimens with directly tabulated `da/dN` at three `ΔK` levels for specimens with and without induced tensile residual stresses. The comparison asks whether adding a **binary treatment indicator** and its slope interaction changes held-out growth-rate prediction. These six published table entries are grouped observations from the original experiment, not six independent specimens.

Kim et al. (2019) provides additional explanatory literature on tensile residual stress and small-crack behavior. Its figures are not silently treated as extra measured rows in this project's fitted dataset.

# 3. Seiton (Set in Order) — Architecture and resources

## 3.1 System architecture

This is a **batch research-analysis workflow**, not a deployed physical device. Its components form a simple pipeline:

`Published source → Audited input CSV → Scientific preprocessing/feature engineering → OLS models → Group-aware evaluation → Metrics and plots → Report/presentation`

Three datasets are intentionally processed in separate branches. Only after each target is evaluated in its own units are the engineering implications compared. A single `python -m src.fcg_analysis` command regenerates all data-derived outputs without network requests.

## 3.2 Repository structure

```text
MECH509_Fatigue_Crack_Growth_5S_Final/
  README.md
  requirements.txt
  .gitignore
  src/
    __init__.py
    fcg_analysis.py
  data/raw/
    virkler_digitized_80_points.csv
    amjad_2017_14_specimens.csv
    zangeneh_2022_table2_six_rate_rows.csv
  tests/
    test_analysis.py
  outputs/
    metrics/                 (generated CSV and JSON)
    figures/                 (six generated PNG charts)
  notebooks/
    Executed_Colab_Model_Phases_II_III.ipynb
  report/
    Final_Project_Report_5S.md
    Final_Project_Report_5S.pdf
  slides/
    Phase_I_Proposal.pptx
    Phase_II_Implementation.pptx
    Phase_III_Recorded_Presentation.pptx
  docs/
    USER_GUIDE.md
    DATA_DICTIONARY.md
    RESULTS_VERIFICATION.md
    CHANGELOG.md
    PROJECT_CHECKLIST.md
```

## 3.3 Technologies and frameworks

| Resource | Usage |
|---|---|
| Python 3.10+ | Main implementation language |
| pandas | CSV loading, sorting, transformations and group summaries |
| NumPy | Log transforms, `numpy.gradient`, stress-intensity calculations |
| scikit-learn | `LinearRegression`, `GroupShuffleSplit`, `LeaveOneOut`, metrics |
| Matplotlib | Reproducible scientific plots |
| Jupyter/Google Colab | Original iterative implementation and recorded execution evidence |
| Git/GitHub | Version control and public submission repository: [https://github.com/elishafree-dot/Failure-Analysis-Final-Project](https://github.com/elishafree-dot/Failure-Analysis-Final-Project) |
| PowerPoint + Word/Markdown/PDF | Presentation evidence and report dissemination |

## 3.4 Development workflow

Work began as an individual literature and methods proposal. The Phase II notebook then established actual data handling and first regression. Phase III separated experimental response types, tested an unfamiliar overload condition, added an overload-history feature, and examined direct measured-rate results across held-out stress-intensity values. Final integration extracted the core code into a standalone script, added dependency constraints, created integrity tests and documented every input file and unit.

The workflow is intentionally local and reproducible. Although the upstream Amazon SageMaker examples repository was explored, no AWS account or cloud deployment is required to repeat this repository's models; the historical official-example execution requirement remains unverified.

# 4. Seiso (Shine) — Test, refine and evaluate

## 4.1 Test design and quality controls

The implemented checks are: (i) all required input files exist and have expected row counts; (ii) specimens stay disjoint between Phase II training and test groups; (iii) model results reproduce previously recorded values; (iv) Amjad's interval outcome is correctly computed and **not** labeled a rate; (v) Zangeneh's published rates are strictly positive; and (vi) each held-out `ΔK` fold excludes both treatment rows at that value. An executable five-test `unittest` suite covers the key properties and reported metrics. The script is deterministic and saves outputs rather than relying on a live notebook session.

## 4.2 Phase II: observed functionality and numerical fit

After preprocessing the Virkler trajectories, the fitted parameters were `m = 2.83518` and `C ≈ 1.1045 × 10⁻⁷` in the specified units. The tested specimens were IDs 2 and 6, with 16 interior observations held out. The test metrics were:

| Phase II held-out metric | Value |
|---|---:|
| MAE | 5.386 × 10⁻⁶ mm/cycle |
| RMSE | 7.520 × 10⁻⁶ mm/cycle |
| R² | 0.9877 |

![Digitized Virkler trajectories and fitted Paris law](../outputs/figures/01_virkler_paris_fit.png)

*Figure 1.* Phase II OLS fit. The plotted rates and stress-intensity ranges were **derived** from a digitized experimental crack history, so the resulting coefficients should not be interpreted as independently validated physical constants.

![Held-out Virkler predictions](../outputs/figures/02_virkler_test_predictions.png)

*Figure 2.* Two-specimen holdout. The test provides evidence of a reproducible model on the selected experiment; high R² does not establish cross-material transfer.

## 4.3 Phase III: strict new-overload test — important failure

Amjad et al. reported six unexpanded specimens, six cold-expanded specimens and two cold-expanded specimens subjected to prior compressive overload. The target was the number of cycles from first observed crack to failure. The first test trained an OLS model using a cold-expansion indicator on the 12 specimens with no prior overload, then withheld **both** overload specimens C10 and C11.

The baseline predicted approximately **222,433 cycles** for each holdout, compared with observed intervals of **103,300** and **56,100 cycles**. Its held-out MAE was **142,733 cycles**. This substantial failure under unfamiliar loading history showed that treatment-only statistics were insufficient. It did not, by itself, prove residual-stress causality.

![Strict novel-overload interval holdout](../outputs/figures/03_amjad_unseen_overload.png)

*Figure 3.* Unfamiliar overload cases. Outcome is **propagation interval in cycles**, not the Paris-law growth rate.

## 4.4 Phase III: refinement with recorded overload magnitude

To explore a more informative feature set, a second Amjad model included the **reported prior overload stress**, which is an applied loading-history variable, **not the residual stress remaining near the crack tip**. The two model specifications were:

`Interval = α0 + α1 × I(cold-expanded)`

`Interval = α0 + α1 × I(cold-expanded) + α2 × PriorAppliedOverload_MPa`

Leave-one-specimen-out cross-validation, using each of the 14 records once as a holdout, yielded:

| Interval model | MAE (cycles) | RMSE (cycles) | R² |
|---|---:|---:|---:|
| Treatment only | 43,565 | 60,979 | 0.631 |
| Treatment + prior applied overload | **22,005** | **28,906** | **0.917** |

The MAE reduction was approximately **49.5%**. However, only two records have prior overload; each overloaded specimen's LOOCV training fold includes the other overloaded specimen. Consequently, this is an exploratory within-study result **not** proof of generalization to an entirely new overload condition. Moreover, the unexpanded and cold-expanded treatments have different nominal maximum cyclic stresses (150 versus 170 MPa), limiting causal interpretation.

![LOOCV of Amjad propagation intervals](../outputs/figures/04_amjad_LOOCV.png)

*Figure 4.* Predicted versus observed propagation intervals. The identity line represents perfect prediction; the measured treatment/history pattern is based on small, heterogeneous groups.

## 4.5 Phase III: direct residual-stress-condition crack-growth-rate validation

The most relevant completed extension uses **published `da/dN` measurements**, rather than an interval outcome. Zangeneh et al. published a table for Ti-6Al-4V specimens with and without deliberately induced tensile residual stresses, with `ΔK` values of **51, 71 and 99 MPa√m**. There are **six table rows**, two conditions at each level. They are *not* six independent specimen trials. The three compared OLS specifications were:

- **M0 — Paris-only:** `ln(rate) = β0 + β1 ln(ΔK)`
- **M1 — additive treatment indicator:** `M0 + β2 I_residual_stress_present`
- **M2 — treatment-dependent slope:** `M1 + β3 I_residual_stress_present × [ln(ΔK) − ln(71)]`

The response is logged for fitting and exponentiated for evaluation in mm/cycle. Three validation folds each **withhold both rows from one complete `ΔK` value**. All models are compared on identical held-out observations.

| Model | MAE (mm/cycle) | RMSE (mm/cycle) | R² |
|---|---:|---:|---:|
| M0: Paris-only | 2.278 × 10⁻⁵ | **2.917 × 10⁻⁵** | **0.9065** |
| M1: + residual-stress condition | 2.343 × 10⁻⁵ | 3.887 × 10⁻⁵ | 0.8340 |
| M2: + condition interaction | **2.014 × 10⁻⁵** | 3.504 × 10⁻⁵ | 0.8651 |

M2 lowers MAE by approximately **11.6%** relative to M0 but increases RMSE; the data do **not** justify a blanket claim of improvement. An even more important caveat is that M2 fits four coefficients (including intercept) with four training rows in each fold, so predictions can be unstable. All folds still contain both treatment groups; therefore, no complete treatment class was held out. There is no numerical local `σres` input in MPa in these regressions.

![Published direct fatigue crack-growth rates by residual-stress condition](../outputs/figures/05_zangeneh_published_rates.png)

*Figure 5.* The six published table entries for the measured `da/dN` target. At lower `ΔK`, the experimentally reported tensile-stress condition has a larger crack-growth rate, and the reported trend converges at higher `ΔK`.

![Held-out rate predictions](../outputs/figures/06_zangeneh_rate_predictions.png)

*Figure 6.* Three held-out-`ΔK` validation folds; six grouped table rows total. Agreement varies across model specifications.

## 4.6 Bug fixes, improvements and performance interpretation

The final integration resolved conceptual and software-quality risks: it keeps `Nprop` and `da/dN` separate; uses unit-suffixed column names; verifies that training/test specimens do not overlap; holds out entire `ΔK` levels instead of individual correlated table rows; uses a fixed split seed for the Virkler baseline; and explicitly checks that the data are physically positive before taking logarithms. It also removes a live-network requirement from analysis execution and exports a machine-readable JSON summary and prediction CSVs.

A key scientific correction is that a *residual-stress treatment indicator* is not a *residual-stress magnitude*. `σres` in MPa cannot be numerically added to `ΔK` in MPa√m. In an elastic superposition approach, a stationary residual `K_res(a)` can shift `Kmax` and `Kmin` while canceling from their nominal difference at fixed crack length; its influence through effective R-ratio and closure mechanisms must be modeled with suitable data. The present data do not support solving that full problem.

# 5. Seiketsu (Standardize) — Documentation and consistency

## 5.1 Coding and naming standards

The repository uses Python functions that keep each study isolated, `snake_case` identifiers, small unit-bearing variable names, descriptive source CSV filenames, and shared metric calculation functions. A source file stays unchanged under `data/raw/`; generated values go to `outputs/`. Graphs and metrics retain the dataset name so an aluminum interval result cannot accidentally be reported as a titanium rate result. Tests verify benchmark output values.

## 5.2 Installation and configuration

Use Python 3.10 or newer. From the repository root:

```bash
python -m venv .venv
# Activate .venv using your operating system instructions
pip install -r requirements.txt
python -m src.fcg_analysis
python -m unittest discover -s tests -v
```

The complete data needed for local reproduction are included, so no login, API key, GitHub token or AWS account is required to run the project. The user guide provides equivalent instructions for Windows, macOS and Linux. Configuration is limited to the documented dependency environment and a reproducible seed for the historical specimen split.

## 5.3 Documentation and user guide

`README.md` explains the engineering question, key results, setup, directory tree and GitHub submission procedure. `docs/DATA_DICTIONARY.md` specifies physical units, treatment labels, data provenance and exclusion rules; `docs/RESULTS_VERIFICATION.md` records every evaluated split and metric; `docs/USER_GUIDE.md` explains execution and troubleshooting; and `docs/PROJECT_CHECKLIST.md` maps exact course requirements to files. Figures are captured in the report as well as the generated output folder.

## 5.4 Configuration, code quality and repeatability

Tests are run with the standard-library `unittest` framework. Every analysis produces numeric outputs on demand and saves them under a predictable path. The repository includes a `.gitignore` for virtual-environment/cache files, plus a versioned `requirements.txt`. Historical notebooks are preserved as evidence of exploration but the clean CLI is the preferred maintenance path. Any changes to experimental data should require a documented publication source and corresponding test update.

# 6. Shitsuke (Sustain) — Maintenance and future growth

## 6.1 Lessons learned

The project demonstrated that a very high held-out R² for one specimen population is not equivalent to success on a changed mechanical condition. It also revealed the difference between *being able to predict a related engineering outcome* and *predicting the professor's requested outcome*: the Amjad model predicts a propagation interval in cycles, whereas the Zangeneh model predicts direct `da/dN` in mm/cycle. The most valuable engineering lesson is that data provenance, measured physical quantities and validation strategy are inseparable from model reliability.

## 6.2 Main challenges and responses

**Sparse published stress/rate pairs.** Few accessible publications present local `σres`, `ΔK`, crack-growth rate and specimen ID together. The project therefore used an explicitly labeled treatment indicator, never fabricated local stress values.

**Heterogeneous experimental data.** Virkler, Amjad and Zangeneh used different alloys, geometries and targets. The solution was independent models and cautious side-by-side interpretation instead of an unjustified pooled regression.

**Small samples and overfitting.** Only two Amjad specimens carry the overload feature, and the Zangeneh treatment-interaction model approaches interpolation on four-row training folds. The report therefore includes strict holdout failure, mixed error metrics, and limitations alongside positive-looking numbers.

**Workflow complexity.** Earlier work was spread across different notebooks and presentations. Consolidation produced one documented project tree, tests, repeatable script and final 5S report.

## 6.3 Future enhancements

1. Obtain a larger, specimen-resolved dataset with paired `σres(a)` in MPa, `ΔK`, `da/dN`, crack length, material, temperature, applied load ratio and treatment history.
2. Compare physically sound effective stress-intensity / crack-closure models to purely empirical treatment indicators. Check `K_res(a)` geometry and dimensional consistency.
3. Hold out **entire residual-stress treatments and independent publications** with enough replication to quantify out-of-domain generalization.
4. Investigate regularization and residual diagnostics when a larger dataset justifies more variables; compare errors using held-out physical units rather than relying solely on training R².
5. Add uncertainty intervals, sensitivity to crack-growth numerical derivatives, data-version hashes, automated tests on new CSV schema, and experiment-specific data licensing notes.

## 6.4 Maintenance and continuous-improvement plan

**Each data release:** retain source DOI/version; verify units, treatment coding and specimen IDs; archive the unchanged raw file; document transformations in the data dictionary.

**Each model change:** run the complete test suite, regenerate all plots and JSON results, explain new features in the README, update the report's numerical tables, and record the change in `CHANGELOG.md`.

**Each external validation study:** predeclare the holdout dimension (specimen, treatment, material, `ΔK` or entire publication), prevent leakage, report MAE/RMSE/R² plus sample sizes, and state whether the new evidence strengthens or weakens the claim.

A future researcher should be able to reproduce the current work on a normal computer without hidden notebook state or an external compute subscription.

# 7. Consolidated conclusion

## 7.1 Achievements

Across Phases I–III, the project progressed from a fracture-mechanics research plan to an independently executable and documented OLS analysis workflow. It generated an interpretable Paris-law fit for digitized aluminum crack histories; demonstrated a failure of a simple interval model under a previously unseen overload condition; tested the value of prior loading history in exploratory specimen-level cross-validation; and, importantly, executed a **direct** published crack-growth-rate comparison across residual-stress treatment conditions in titanium.

## 7.2 Key findings

1. A Paris-law OLS fit predicted derived growth rates for same-study Virkler holdout specimens with R² about 0.9877; that does not validate cross-material or cross-condition behavior.
2. An Amjad treatment-only interval model overpredicted unfamiliar overload specimens, illustrating a generalization gap; adding prior overload improved within-study LOOCV interval predictions but is not a measured residual-stress model.
3. In Zangeneh's published rate table, the residual-stress-condition interaction reduced MAE but increased RMSE. Evidence of benefit is **mixed**, small-sample and treatment-specific.
4. Good scientific communication requires respecting material differences, unit consistency, the distinction between proxy features and physical measurements, and exactly what was withheld during testing.

## 7.3 Overall conclusion and future direction

**The principal result is not that residual stress has been completely solved by OLS.** Rather, the experiments and model comparisons demonstrate that residual-stress-related conditions and prior loading history matter to fatigue crack behavior and that a baseline model can fail when important physical context changes. The next scientifically necessary step is a larger, independently validated, specimen-resolved experimental dataset of actual residual-stress magnitudes and crack-growth rates, followed by physics-informed validation of crack closure and `K_res(a)` effects.

The final deliverable is a maintainable source repository and consolidated 5S report. The public project repository is available at [https://github.com/elishafree-dot/Failure-Analysis-Final-Project](https://github.com/elishafree-dot/Failure-Analysis-Final-Project). The report and submitted code establish evidence of what has and has not been completed; they do not imply a deployment-ready life-prediction system.

# 8. References

1. Virkler, D. A., Hillberry, B. M., and Goel, P. K. (1979). "The Statistical Nature of Fatigue Crack Propagation." *Journal of Engineering Materials and Technology*, 101(2), 148–153. DOI: [10.1115/1.3443666](https://doi.org/10.1115/1.3443666). Note: the project uses a separately supplied third-party digitized excerpt.
2. Amjad, K., Asquith, D., Patterson, E. A., Sebastian, C. M., and Wang, W.-C. (2017). "The interaction of fatigue cracks with a residual stress field using thermoelastic stress analysis and synchrotron X-ray diffraction experiments." *Royal Society Open Science*, 4, 171100. [DOI](https://doi.org/10.1098/rsos.171100); [Data archive](https://doi.org/10.5061/dryad.51256).
3. Zangeneh, A., Sattarifar, I., and Noghabi, M. (2022). "The study on the influences of residual stresses on fatigue crack propagation in titanium alloy specimens." *Journal of Mechanical Engineering and Sciences*, 16(4), 9187–9196. [DOI](https://doi.org/10.15282/jmes.16.4.2022.04.0728).
4. Kim, J., Kang, J. W., Lee, D.-E., and Kim, D. Y. (2019). "Methodology for Evaluation of Residual Stress Effect on Small Corner-Crack Initiation and Growth." *Materials*, 12(18), 2904. [DOI](https://doi.org/10.3390/ma12182904).
5. Hafezi, H., et al. (2012). "An assessment of a strain-life approach for fatigue crack growth." *International Journal of Structural Integrity*. Historical UniGrow theory discussion in Phase I; not used as experimental training data here.

# Appendix A. Final grading-rubric and submission audit

| Required item | File or evidence | Status |
|---|---|---|
| Project definition / Seiri | Sections 1–2 | Documented |
| Architecture and resources / Seiton | Section 3 and `README.md` | Documented |
| Testing, improvements and screenshots / Seiso | Section 4, six saved plots, `tests/` | Executed |
| Standards and instructions / Seiketsu | Section 5, README, docs | Documented |
| Sustain and future work / Shitsuke | Section 6, change log | Documented |
| Final consolidated report | This report in Markdown and PDF | Prepared |
| Complete source code | `src/fcg_analysis.py` | Prepared |
| README.md | Repository root | Prepared |
| Original presentation slides | `slides/MECH509_PhaseI_Elisha_Falope (1)(1).pptx`, `slides/MECH509_PhaseII (1).pptx`, `slides/MECH509_PhaseIII.pptx` | Published, unchanged |
| **Real GitHub repository URL** | [https://github.com/elishafree-dot/Failure-Analysis-Final-Project](https://github.com/elishafree-dot/Failure-Analysis-Final-Project) | **Published, public** |
| Phase III video | Separate Phase III announcement requires 30-minute recorded presentation | Submit independently as directed; 5S final GitHub rubric calls demo video optional |

**Grading scheme transcribed from the course's final report instructions:** Phase I 30%, Phase II 25%, Phase III 25%, final report/GitHub 20%. The total project represents 40% of the course grade, so the last component can contribute up to 8 overall course percentage points. The formula is `ProjectScore = 0.30 P1 + 0.25 P2 + 0.25 P3 + 0.20 FinalReport`, and its course contribution is `0.40 × ProjectScore`.