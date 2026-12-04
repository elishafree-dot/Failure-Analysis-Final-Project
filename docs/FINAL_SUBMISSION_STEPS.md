# Final submission instructions

Your private repository: https://github.com/elishafree-dot/Failure-Problems

## Already in GitHub
- README and reproducible Python source
- Three published/digitized source tables under `data/raw`
- Required Python dependencies and five automated tests
- Colab entry notebook for analyses
- Markdown final report organized by the 5S framework
- Final 5S PDF automatically generated and committed by GitHub Actions
- User guide, data dictionary, verification notes, changelog and checklist

## Original submitted presentations — uploaded

All three original PowerPoint presentations are already committed to the private GitHub repository, with original filenames and unchanged slide contents:

- `slides/MECH509_PhaseI_Elisha_Falope (1)(1).pptx`
- `slides/MECH509_PhaseII (1).pptx`
- `slides/MECH509_PhaseIII.pptx`

You do **not** need to upload them again. The repository includes the runnable Colab entry notebook and a finalized 5S PDF.

## Verify
Open the README and Markdown report, verify that CSV files and `src/fcg_analysis.py` are visible. From a local copy, run:

```shell
pip install -r requirements.txt
python -m src.fcg_analysis
python -m unittest discover -s tests -v
```

Expected: five tests passing, with model figures and metrics regenerated locally.

## Access and course submission
This repository is private; invite Dr. Hafezi as a GitHub collaborator through **Settings → Collaborators**, or follow his precise visibility requirement. A private repository link by itself does not grant viewing permission. Submit the actual URL above and your final PDF in the course's submission portal, using any required separate video/slide submission instructions.

Scientific caveat: the titanium model uses a residual-stress **condition indicator**, not verified local stress magnitudes. Do not overclaim material-level validation.
