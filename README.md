# Urban Splat Quality Inspector

A research proof of concept for image-based artifact detection in urban 3D Gaussian splats using paired mesh and splat screenshots.

## Workflow

1. Collect corresponding screenshots in ArcGIS Scene Viewer.
2. Align mesh to splat using OpenCV SIFT feature matching and RANSAC similarity registration.
3. Divide each view into an 8 × 8 grid and label artifact, normal or uncertain cells. Initial pilot annotations were AI-assisted and are provisional.
4. Extract 16 color, brightness, texture and paired-difference features per cell.
5. Train a Random Forest classifier (150 trees, max depth 7, minimum leaf size 3, balanced classes, seed 42).
6. Inspect held-out views at a fixed score threshold of 0.65.
7. Report suspicious cells and rule-based recommendations for further inspection.

## Pilot results

Six training pairs and three held-out pairs from a single building. 139 training cells and 47 labeled test cells. Preliminary precision 85.19%, recall 79.31%, F1 82.14% (TP 23, TN 14, FP 4, FN 6). Scores are not calibrated probabilities. Results are based on provisional visual labels rather than independently verified ground truth. Correlated cells and views do not establish generalization to other buildings. The threshold is an exploratory decision boundary, not a physical artifact criterion.

## Repository structure

| File | Purpose |
| --- | --- |
| src/alignment.py | Register paired screenshots and create overlap masks |
| src/feature_extraction.py | Compute image features |
| src/train.py | Train and evaluate Random Forest |
| src/inspection.py | Score held-out views and recommend next checks |
| annotations/labels.json | Actual provisional pilot annotations |
| annotations/labels.example.json | Illustrative label schema |
| results/metrics.json | Recorded pilot metrics and held-out cell scores |
| demo/ | Offline inspector and annotation review (companion upload) |
| data/Rabobank/ | Original 15 paired views (companion upload) |
| models/ | Fitted Random Forest (companion upload) |
| demo/README.md | Notes on the separately distributed local HTML demo |

## Run locally

Install dependencies:

    python -m pip install -r requirements.txt

The original provisional labels and metrics are committed. Place the 15 authorized paired images in data/Rabobank/mesh and data/Rabobank/splat with matching file names. The original screenshots, fitted model and HTML demos are supplied in the companion upload package; if absent, they have not yet been uploaded. Review the labels independently before drawing research conclusions.

    python src/alignment.py data/Rabobank
    python src/train.py

Outputs are written to the ignored outputs directory. Use the supplied pinned package versions where available; the pilot used Python 3.13. Keep test annotations fixed and separate from training and tuning. The split Python pipeline is a reference implementation of the pilot; verify numerical reproducibility in your local environment.

## Research scope

This prototype detects suspicious image-space differences; it cannot establish physical reflection causes, repair 3D geometry, or distinguish all rendering and LOD effects. The current controller is deterministic, not an autonomous AI agent. A future agent could call inspection tools, request more viewpoints, select refinement approaches and verify their results.

Developed as an AI-assisted research prototype. Code and provisional annotation assistance should be distinguished from independently validated experimental findings.

## Using the demo

After the companion files are uploaded, download `demo/index.html` and open it locally in a browser. Use `demo/annotation.html` to review the existing grid labels; export any changes and retrain separately. The `models/model.joblib` artifact is for the pinned Python environment; only load trusted joblib files. The features and scores are image-space evidence, not ground-truth 3D geometry.
