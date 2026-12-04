import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.ensemble import BaggingClassifier, AdaBoostClassifier, RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

df = pd.read_csv('iris.csv').drop_duplicates()
df.columns = df.columns.str.lower().str.replace(' ', '_')
X, y = df.drop(columns='species'), df['species']
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.2, random_state=42, stratify=y)
results = []
def evaluate(name, model):
    model.fit(Xtr, ytr)
    row = [name, model.score(Xtr, ytr), model.score(Xte, yte)]
    results.append(row)
    print(row)
    return model

# Task 1: SVM kernels
for kernel in ['linear', 'rbf']:
    evaluate('SVM '+kernel, make_pipeline(StandardScaler(), SVC(kernel=kernel)))
# Task 2: Decision trees
small = evaluate('Tree depth 1', DecisionTreeClassifier(max_depth=1, random_state=42))
tree = evaluate('Full tree', DecisionTreeClassifier(random_state=42))
plt.figure(figsize=(13,6))
plot_tree(tree, max_depth=3, feature_names=list(X.columns), class_names=list(tree.classes_), filled=True)
plt.tight_layout(); plt.savefig('decision_tree.png'); plt.close()
# Task 3: Train/validation/test, tune depth using validation only
Xa, Xv, ya, yv = train_test_split(Xtr, ytr, test_size=.25, random_state=42, stratify=ytr)
scores = {}
for depth in [1, 3, 5]:
    m = DecisionTreeClassifier(max_depth=depth, random_state=42).fit(Xa, ya)
    scores[depth] = m.score(Xv, yv)
best = max(scores, key=scores.get)
print('Split sizes:', len(Xa), len(Xv), len(Xte), 'Validation:', scores, 'Selected depth:', best)
evaluate('Selected tree', DecisionTreeClassifier(max_depth=best, random_state=42))
# Task 4: Five-fold CV on training data, fixed model
svm = make_pipeline(StandardScaler(), SVC(kernel='rbf'))
cv = cross_val_score(svm, Xtr, ytr, cv=StratifiedKFold(5, shuffle=True, random_state=42))
print('CV scores:', cv, 'Mean:', cv.mean(), 'Single test:', results[1][2])
# Task 5: Bagging fits independent bootstrap models and combines votes.
# Boosting fits learners sequentially, emphasizing earlier errors.
evaluate('Bagging', BaggingClassifier(random_state=42))
evaluate('AdaBoost', AdaBoostClassifier(random_state=42))
# Task 6: Random forest adds random feature selection to bagged trees.
forest = evaluate('Random Forest', RandomForestClassifier(random_state=42))
importance = pd.Series(forest.feature_importances_, index=X.columns).sort_values()
print('Feature importance:', importance)
importance.plot.barh(); plt.xlabel('Impurity-based importance'); plt.tight_layout(); plt.savefig('feature_importance.png'); plt.close()
metrics = pd.DataFrame(results, columns=['Model','Train accuracy','Test accuracy'])
metrics.to_csv('metrics.csv', index=False)
metrics.set_index('Model').plot.bar(); plt.ylabel('Accuracy'); plt.ylim(0,1.05); plt.tight_layout(); plt.savefig('model_comparison.png'); plt.close()
print('Depth 1 limits complexity; full trees may memorize. A train-test gap alone does not establish overfitting.')
# Optional extension: title mentions unsupervised learning but no task is visible.
scaled = StandardScaler().fit_transform(X)
clusters = KMeans(n_clusters=3, n_init=10, random_state=42).fit_predict(scaled)
print('Optional KMeans silhouette:', silhouette_score(scaled, clusters))
plt.scatter(X['petal_length'], X['petal_width'], c=clusters); plt.xlabel('Petal length'); plt.ylabel('Petal width'); plt.title('KMeans clusters (all four features)'); plt.tight_layout(); plt.savefig('clusters.png'); plt.close()
