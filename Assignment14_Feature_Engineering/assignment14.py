import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler, MinMaxScaler, FunctionTransformer
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Task 1: Feature engineering
raw = pd.read_csv('iris.csv').drop_duplicates().reset_index(drop=True)
raw.columns = raw.columns.str.lower().str.replace(' ', '_')
X = raw.drop(columns='species')
y = raw['species']

def create_features(data):
    data = data.copy()
    data['petal_area'] = data['petal_length'] * data['petal_width']
    data['sepal_area'] = data['sepal_length'] * data['sepal_width']
    data['sepal_width_group'] = pd.cut(data['sepal_width'], [-np.inf, 3, np.inf], labels=['narrow', 'wide'])
    return data

features = create_features(X)
print('Task 1:', features.head())
# Task 2: Date/text features
print('Task 2: No dates or free-text predictors. Species is the target, not a text feature.')
# Task 3: One-hot encoding
categorical = ['sepal_width_group']
numerical = features.select_dtypes(include='number').columns.tolist()
print('Task 3:', pd.get_dummies(features, columns=categorical, dtype=int).head())
# Split before fitting any learned preprocessing.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
train = create_features(X_train)
# Task 4: ColumnTransformer
encoder = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'), categorical), ('num', 'passthrough', numerical)])
print('Task 4:', encoder.fit_transform(train)[:5])
# Task 5: Standardization
standard = StandardScaler().fit_transform(train[numerical])
print('Task 5 mean:', np.round(standard.mean(axis=0), 6))
print('Task 5 std:', standard.std(axis=0))
# Task 6: Normalization
normalized = MinMaxScaler().fit_transform(train[numerical])
print('Task 6 min:', normalized.min(axis=0), 'max:', normalized.max(axis=0))
print('Standardized first row:', standard[0], '\nNormalized first row:', normalized[0])
# Task 7: Preprocessing pipeline
num_pipeline = Pipeline([('scale', StandardScaler())])
cat_pipeline = Pipeline([('encode', OneHotEncoder(handle_unknown='ignore'))])
preprocessor = ColumnTransformer([('num', num_pipeline, numerical), ('cat', cat_pipeline, categorical)])
# Task 8: Full pipeline
model = Pipeline([('features', FunctionTransformer(create_features)), ('preprocess', preprocessor), ('model', LogisticRegression())])
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print('Task 8 train/test:', len(X_train), len(X_test))
print(pd.DataFrame({'Actual': y_test.to_numpy(), 'Predicted': predictions}))
print('Accuracy:', accuracy_score(y_test, predictions))
# Task 9: Conceptual answers
# Pipelines keep transformations and modeling in one reusable workflow.
# They prevent inconsistent transformations and reduce data leakage when fitted on training data only.
# Manual preprocessing requires repeating each step; pipelines apply fitted steps automatically to new data.
