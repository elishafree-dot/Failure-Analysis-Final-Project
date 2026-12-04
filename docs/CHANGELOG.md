# Project development chronology

## Phase I — research definition
Researched fatigue crack growth, Paris' law and regression possibilities; identified external experimental data requirements and candidate sources.

## Phase II — operational baseline
Cloned the instructor-supplied SageMaker examples repository, selected OLS, processed a digitized subset of Virkler's experimental aluminum crack histories, trained on six curves and tested on two. Captured model outputs and plots. The separate official AWS XGBoost notebook's execution has not been demonstrated by this repository.

## Phase III — residual-stress research and testing
Investigated published experimental evidence from cold expansion/overload and induced residual stress in aluminum/titanium. Produced a propagation-interval model comparison using Amjad records and a separate direct da/dN comparison on six published Zangeneh rate observations. Explicitly preserved differing outcomes and limitations.

## Final 5S reporting
Consolidated the phases in `report/Final_Project_Report_5S.md`, created reproducible Python/tests, named folders and documented model assumptions and user instructions.
