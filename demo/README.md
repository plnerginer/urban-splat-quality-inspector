# Interactive demonstration

The offline presentation demo (index.html) contains the fitted Random Forest and three held-out views. Download the HTML and open it in a browser; no Python or API key is required. Select a view, run inspection and adjust the decision threshold. The model uses precomputed features for these views, not arbitrary new images.

The annotation review tool (annotation.html) allows grid-based review of the original provisional annotations. Changes are exported locally and require a new Python training run to affect the model. Both self-contained HTML files are included in this directory.

The next-action controller is rule-based, not an autonomous agent.