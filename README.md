# TerraSense — Crop Suitability Lab

An interactive crop-classification lab with soil and climate inputs, browser inference, and reproducible comparisons of three machine-learning models.

**By Solanki Om Narendra · [SOLANKYYY](https://github.com/SOLANKYYY)**

[Original repository](https://github.com/SOLANKYYY/ML-Soil-Suitability-Crop-Recommendation-System) · [Dataset notes](DATASET.md) · [Deployment](DEPLOYMENT.md) · [Repository settings](REPOSITORY-DETAILS.md)

## Explore the website

Open `OPEN-TerraSense.html` for the self-contained main page, or serve the complete website:

```powershell
python -m http.server 8000
```

Visit http://localhost:8000/docs/ . The exported model is bundled; Python training is not needed to view the site. No npm installation, API key, database or backend is required.

## What you can do

- Run the exported Gaussian Naive Bayes model. Example profiles use rows from the dataset.
- Inspect dataset facts, evidence and limitations.
- Follow the method from input to output.
- Read the source snapshots and reproduce supported experiments.

## Evidence and evaluation

- Gaussian Naive Bayes: 99.55% test accuracy.
- Random Forest: 99.55% test accuracy.
- Decision Tree: 97.95% test accuracy.

1,760 training / 440 test rows; stratified split, seed 42. Gaussian NB is the browser model.

New evaluations use scikit-learn 1.8.0. Full metrics and model conditions, where applicable, are recorded in `research/evaluation.json`. New runs are distinct from historical notebook outputs.

## Tools and architecture

Python, pandas, NumPy, scikit-learn (GaussianNB, RandomForestClassifier, DecisionTreeClassifier).

Website: semantic HTML, responsive CSS, vanilla JavaScript and inline SVG. Inference and calculations run inside the browser. User inputs are not stored or uploaded by this code. The hosting provider may retain ordinary access logs.

## Reproduce

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-showcase.txt
.\.venv\Scripts\python scripts/export_model.py
python scripts/build_standalone.py
```

Optional verification (Node.js required):

```powershell
node tests/test.cjs .
```

After editing HTML, CSS, JavaScript or model data, regenerate the one-file preview with `python scripts/build_standalone.py`.

## Project structure

| Path | Purpose |
| --- | --- |
| `docs/` | Deployable website |
| `docs/logic.js` | Pure calculation functions |
| `docs/data.js` | Exported model/data or empty configuration |
| `scripts/` | Reproduction and standalone-page builder |
| `research/original/` | Original code/data snapshots |
| `research/` | Provenance and evaluation notes |
| `tests/` | Numeric parity and interaction checks |
| `OPEN-TerraSense.html` | Self-contained main-page preview |

Original root-level code in your GitHub repository is preserved when this kit is copied over it. The supplied source snapshots are in `research/original/`. Run historical code only with its original dependencies; the showcase requirements cover the new exporters.

## Interpretation and limitations

### Does this decide what I should plant?

No. This is a dataset classification experiment. Local agronomy, measurement units, season, costs and field validation are outside the model.

### Why do the results differ from the original notebook?

The showcase uses a reproducible stratified split with seed 42. The notebook includes several runs, including a separate random-label synthetic experiment; those synthetic plots are excluded.

### Where did the data come from?

Crop_recommendation.csv is retained from the source repository. Its upstream collection method, region and license were not established from repository evidence.

## Deploy and present

Deploy `docs` as a static site. Follow [DEPLOYMENT.md](DEPLOYMENT.md), then place the actual deployed URL in the GitHub About panel. Suggested repository name: `terrasense-crop-lab`. The name is a suggestion, not a completed rename.

## Attribution and licensing

Original project: SOLANKYYY. Existing code and dataset licenses, where present, continue to apply. This kit does not assign a new license to third-party data or imply that undocumented data is unrestricted. Review upstream provenance before redistributing data independently.
