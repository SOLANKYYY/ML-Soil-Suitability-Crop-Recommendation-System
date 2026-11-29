# TerraSense — Crop Suitability Lab

TerraSense uses seven soil and climate measurements to classify a crop. Start with a dataset example, change the measurements, and compare the browser model with two other classifiers evaluated on the same split.

**By Solanki Om Narendra · [SOLANKYYY](https://github.com/SOLANKYYY)**

**[Open TerraSense and explore the crop classifier](https://terrasense-crop-lab.vercel.app/)** · [Dataset notes](DATASET.md) · [Validation](VALIDATION.md) · [Source history](research/SOURCE.md)

## Try the experiment

1. Load an example crop profile and inspect its seven measurements.
2. Adjust an input and see how the Gaussian Naive Bayes prediction changes.
3. Compare the three models on their shared 440-row test partition.

## Run locally

Open `OPEN-TerraSense.html` for a self-contained version. To browse the full site, run the following command from the repository root and open [the local website](http://localhost:8000/docs/).

```sh
python -m http.server 8000
```

## Evidence and evaluation

- Gaussian Naive Bayes: 99.55% test accuracy.
- Random Forest: 99.55% test accuracy.
- Decision Tree: 97.95% test accuracy.

1,760 training / 440 test rows; stratified split, seed 42. Gaussian NB is the browser model.

The [saved evaluation](research/evaluation.json) records the scikit-learn run used for these results.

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
| `docs/data.js` | Gaussian Naive Bayes parameters and example crop profiles |
| `scripts/` | Reproduction and standalone-page builder |
| `research/original/` | Original code/data snapshots |
| `research/` | Provenance and evaluation notes |
| `tests/` | Numeric parity and interaction checks |
| `OPEN-TerraSense.html` | Self-contained main-page preview |

The [dataset](Crop_recommendation.csv) and [export script](scripts/export_model.py) connect the browser predictions to the Python experiment. The [research archive](research/original/) contains the historical source.

## Interpretation and limitations

### Does this decide what I should plant?

No. This is a dataset classification experiment. Local agronomy, measurement units, season, costs and field validation are outside the model.

### Why do the results differ from the original notebook?

The showcase uses a reproducible stratified split with seed 42. The notebook includes several runs, including a separate random-label synthetic experiment; those synthetic plots are excluded.

### Where did the data come from?

Crop_recommendation.csv is retained from the source repository. Its upstream collection method, region and license were not established from repository evidence.

## Hosting

The hosted site serves the static files in [docs](docs/). The [deployment guide](DEPLOYMENT.md) explains how to publish your own copy.

## Attribution and licensing

Original project: SOLANKYYY. Existing code and dataset licenses, where present, continue to apply. This kit does not assign a new license to third-party data or imply that undocumented data is unrestricted. Review upstream provenance before redistributing data independently.
