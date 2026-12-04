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

## Upload the remaining PowerPoint files
Download and unzip the complete package in your ChatGPT conversation. In GitHub, open the repository; choose `Add file → Upload files` and drag the three PPTX files from the local package **using their correct subfolders**:
- `slides/Phase_I_Proposal.pptx`
- `slides/Phase_II_Implementation.pptx`
- `slides/Phase_III_Recorded_Presentation.pptx`

GitHub's standard web upload places files into the **folder currently open**. To preserve paths, open `report` or `slides` first, then upload there.

The original executed notebook in the ZIP is optional supporting evidence; the repository already contains the simpler reproducible Colab entry point.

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
