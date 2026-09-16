# TerraSense: dataset and evidence

- Gaussian Naive Bayes: 99.55% test accuracy.
- Random Forest: 99.55% test accuracy.
- Decision Tree: 97.95% test accuracy.

1,760 training / 440 test rows; stratified split, seed 42. Gaussian NB is the browser model.

### Does this decide what I should plant?

No. This is a dataset classification experiment. Local agronomy, measurement units, season, costs and field validation are outside the model.

### Why do the results differ from the original notebook?

The showcase uses a reproducible stratified split with seed 42. The notebook includes several runs, including a separate random-label synthetic experiment; those synthetic plots are excluded.

### Where did the data come from?

Crop_recommendation.csv is retained from the source repository. Its upstream collection method, region and license were not established from repository evidence.

## Sources

- [Original repository](https://github.com/SOLANKYYY/ML-Soil-Suitability-Crop-Recommendation-System)
