# Data dictionary and provenance

All datasets are transcribed/digitized published observations. They are **not** newly collected laboratory measurements.

## `data/raw/virkler_digitized_80_points.csv`
- `specimen_id`: identifier of one digitized specimen curve.
- `cycle_index_thousands`: cycle count in thousands as reconstructed.
- `crack_half_length_mm`: digitized crack half-length in millimeters.
- `cycles_assumed`: converted cycle index, used to derive da/dN.
- Derived features: `rate_mm_cycle`, `deltaK`, `ln_deltaK`, `ln_rate`.
- Interpretation: **assumed geometry/load, derived rate and stress intensity**; not directly measured paired da/dN and ΔK from the original study.

## `data/raw/amjad_2017_14_specimens.csv`
- `specimen_id`: one independently tested specimen.
- `condition`: unexpanded, cold expanded, or cold expanded with prior overload.
- `cold_expanded`: binary treatment indicator.
- `max_nominal_stress_MPa`: nominal applied stress maximum.
- `prior_overload_MPa`: reported prior overload variable, **not measured local residual stress**.
- `load_ratio`, `frequency_Hz`: cyclic testing parameters.
- `failure_cycles`, `first_observed_crack_cycles`: recorded event cycles.
- `observed_propagation_cycles`: difference between these cycle counts; not a fatigue crack growth rate.
- Source: Amjad et al., Royal Society Open Science (2017), DOI 10.1098/rsos.171100.

## `data/raw/zangeneh_2022_table2_six_rate_rows.csv`
- `material`: Ti-6Al-4V.
- `condition`: without residual stress / induced tensile residual stress.
- `residual_stress_present`: binary condition indicator; exact stress magnitudes not paired with individual rate rows.
- `deltaK_MPa_sqrt_m`: reported stress intensity factor range.
- `da_dN_mm_cycle`: reported experimental crack-growth rate.
- `specimen_id`: group average where individual test ID is unavailable.
- Source: Zangeneh et al. (2022), Table 2, DOI 10.15282/jmes.16.4.2022.04.0728.

## Validation safeguards
Keep original raw files unchanged; generated predictions should be stored under `outputs/metrics`. Record exact units and group identifiers before applying regression. The six titanium data rows do not establish generalization to an entirely unseen residual-stress condition.
