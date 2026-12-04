# Reproduction and validation claims

Run `python -m src.fcg_analysis` and then `python -m unittest discover -s tests -v`. This project intentionally reports three different prediction targets.

## Phase II: Virkler
- 80 raw digitized data points / eight aluminum specimens.
- 64 interior derived measurements; six training specimens, two held out.
- Fitted Paris-law slope m ≈ 2.835; C ≈ 1.104×10⁻⁷ (dataset-specific units).
- Held-out R² ≈ 0.9877; MAE ≈ 5.39×10⁻⁶ mm/cycle.
- The high fit reflects derived data and assumed stress intensity; not a verified cross-material fatigue life model.

## Phase III: Amjad
- Fourteen experimental specimen records, predicting observed **propagation interval** in load cycles, not rate.
- Cold-expansion-only LOOCV MAE ≈ 43,565 cycles.
- Adding reported prior-overload magnitude LOOCV MAE ≈ 22,005 cycles.
- Only two overload cases exist. Prior overload magnitude is not a measurement of local residual stress. Differences in nominal applied stress confound treatment comparisons.

## Phase III: Zangeneh direct rate data
- Six experimentally reported paired ΔK and da/dN rows, three ΔK levels under each of two treatment conditions.
- Leave-one-ΔK-level-out testing; four training rows/two held-out rows per fold.
- Interaction model MAE improved roughly 11.6% relative to Paris-only baseline, **but RMSE became worse**.
- It is not a demonstration that a model can generalize to a completely unseen residual-stress condition or continuously varying stress magnitudes.
- Never claim a measured local stress field (MPa) was supplied to these models.

## Interpretation
Residual stress changes crack-opening/closure behavior, but added information does not guarantee improvement on every metric or material. The source studies have different alloys, specimen geometries, load histories, and units; their coefficients are not interchangeable.
