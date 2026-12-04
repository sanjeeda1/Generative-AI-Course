import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (mean_absolute_error, mean_squared_error, accuracy_score,
    precision_score, recall_score, f1_score, classification_report, confusion_matrix,
    ConfusionMatrixDisplay)

df = pd.read_csv('iris.csv').drop_duplicates().reset_index(drop=True)
df.columns = df.columns.str.lower().str.replace(' ', '_')
# Task 1: Linear regression predicts petal length from other measurements.
X = df[['sepal_length', 'sepal_width', 'petal_width']]
y = df['petal_length']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42)
reg = LinearRegression().fit(X_train, y_train)
pred = reg.predict(X_test)
plt.figure()
plt.scatter(y_test, pred)
limits = [min(y_test.min(), pred.min()), max(y_test.max(), pred.max())]
plt.plot(limits, limits, linestyle='--')
plt.xlabel('Actual petal length (cm)')
plt.ylabel('Predicted petal length (cm)')
plt.title('Actual vs Predicted')
plt.tight_layout(); plt.savefig('actual_vs_predicted.png'); plt.close()
# Task 2: Regression metrics
mae = mean_absolute_error(y_test, pred)
mse = mean_squared_error(y_test, pred)
print(f'MAE: {mae:.4f} cm; average absolute error')
print(f'MSE: {mse:.4f} cm squared; penalizes large errors')
print(f'RMSE: {np.sqrt(mse):.4f} cm; root mean squared error')
# Tasks 3 and 4: Classification on identical splits
X = df.drop(columns='species'); y = df['species']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42, stratify=y)
models = {'Logistic Regression': make_pipeline(StandardScaler(), LogisticRegression()), 'Gaussian Naive Bayes': GaussianNB()}
for name, model in models.items():
    model.fit(X_train, y_train)
    print(name, 'test accuracy:', accuracy_score(y_test, model.predict(X_test)))
# Task 5: Select k using validation data, not the final test set.
Xa, Xv, ya, yv = train_test_split(X_train, y_train, test_size=.25, random_state=42, stratify=y_train)
scores = {}
for k in [1, 3, 5]:
    knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))
    knn.fit(Xa, ya)
    scores[k] = knn.score(Xv, yv)
print('KNN validation accuracy:', scores)
best_k = max(scores, key=scores.get)
print('Selected k:', best_k)
models['KNN'] = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=best_k)).fit(X_train, y_train)
# Task 6: Multiclass metrics (macro average gives each class equal weight)
results = []
for name, model in models.items():
    pred = model.predict(X_test)
    results.append([name, accuracy_score(y_test,pred), precision_score(y_test,pred,average='macro',zero_division=0), recall_score(y_test,pred,average='macro',zero_division=0), f1_score(y_test,pred,average='macro',zero_division=0)])
    print(name, '\n', classification_report(y_test,pred,zero_division=0))
    print(confusion_matrix(y_test,pred,labels=model.classes_))
    ConfusionMatrixDisplay.from_predictions(y_test,pred,labels=model.classes_)
    plt.title(name); plt.tight_layout(); plt.savefig(name.lower().replace(' ','_')+'_confusion.png'); plt.close()
metrics = pd.DataFrame(results,columns=['Model','Accuracy','Precision','Recall','F1'])
print(metrics.to_string(index=False)); metrics.to_csv('classification_metrics.csv',index=False)
# Task 7: Fixed extreme KNN configurations, not a tuning search.
behavior = []
for label,k in [('Very simple',len(X_train)),('Very complex',1)]:
    model = make_pipeline(StandardScaler(),KNeighborsClassifier(n_neighbors=k)).fit(X_train,y_train)
    train_score=model.score(X_train,y_train); test_score=model.score(X_test,y_test)
    behavior.append([label,k,train_score,test_score])
    print(label,k,'train:',train_score,'test:',test_score)
print('Very large k predicts the majority class and underfits. k=1 memorizes training examples; a lower test score indicates a generalization gap, not proof of high variance by itself.')
# Task 8: Conceptual answers
# Bias is systematic error due to overly restrictive assumptions.
# Variance is sensitivity to changes in the training sample.
# High bias often causes underfitting; high variance can cause overfitting.
# Reduce overfitting with more representative data, simpler models,
# regularization and validation-based model selection.
