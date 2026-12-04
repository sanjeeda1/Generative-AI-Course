# Assignment 15: Core Algorithms, Metrics & Model Behavior
All eight tasks are in assignment15.py. Reuses Assignment 14 Iris CSV (public scikit-learn copy; also available at https://www.kaggle.com/datasets/uciml/iris, not directly downloaded from Kaggle). Duplicates removed. Regression predicts petal length from the other three numeric measurements; classification predicts species. Fixed seed 42, 80/20 split, stratified for classification. KNN compares 1, 3, 5 on a validation subset of training data, ties select the first k. Final test set is held out from selection. Scaling is fitted only on training data. Macro classification metrics. Extreme KNN settings illustrate model behavior; a single split does not establish variance. Task 8 answers are in code comments.

Run from this folder:

```powershell
python -m pip install -r requirements.txt
python assignment15.py
```
Four PNG charts and classification_metrics.csv are generated.
