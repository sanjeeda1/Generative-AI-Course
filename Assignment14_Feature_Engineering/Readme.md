# Assignment 14: Feature Engineering, Encoding, Scaling & Pipelines

Nine tasks in assignment14.py. Reuses Assignment 13 Iris CSV (scikit-learn public Iris data, also available at https://www.kaggle.com/datasets/uciml/iris; not directly downloaded from Kaggle). Species is the classification target. A categorical predictor is engineered from sepal width using a fixed 3 cm threshold because the original predictors are all numerical. Petal and sepal area are length-times-width proxies, not measured areas. Date and free-text features are absent. Duplicate rows are removed. Scalers and encoders are fitted on training data only. StandardScaler yields mean approximately zero and population standard deviation one; MinMaxScaler maps training values to 0–1 (unseen values may fall outside). LogisticRegression uses default settings without tuning. Task 9 answers are in code comments.

Run from this folder:

```powershell
python -m pip install -r requirements.txt
python assignment14.py
```
