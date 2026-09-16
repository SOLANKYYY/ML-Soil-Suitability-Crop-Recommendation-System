# GitHub repository details

Display name: **TerraSense — Crop Suitability Lab**

Suggested repository name: `terrasense-crop-lab`

Description (paste in About):

An interactive crop-classification lab with soil and climate inputs, browser inference, and reproducible comparisons of three machine-learning models.

Topics (enter separately):

`machine-learning agriculture crop-classification scikit-learn naive-bayes random-forest data-visualization javascript`

Website: paste your actual Vercel deployment URL after deploying. A suggested slug is not a reserved or deployed domain.

In About, keep Deployments enabled. Show Releases or Packages only if you use those features.

## Rename after pushing

In the existing GitHub repository, open Settings → General → Repository name. Enter `terrasense-crop-lab` and choose Rename. Then, inside your local Git clone:

```powershell
git remote set-url origin https://github.com/SOLANKYYY/terrasense-crop-lab.git
python scripts/update_repo_links.py terrasense-crop-lab
python scripts/build_standalone.py
git add .
git commit -m "Update repository links after rename"
git push
```

Update the connected repository in Vercel if necessary and check the live Source link. This package has not changed your remote repository.
