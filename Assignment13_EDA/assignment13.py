import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import requests
import sqlite3

# Task 1
raw = pd.read_csv('iris.csv')
print(raw.shape, raw.columns.tolist(), raw.head(), sep='\n')
print(raw.describe())
# Task 2
print(pd.read_json('products.json'))
# Task 3
with sqlite3.connect('sample.db') as conn:
    conn.execute('CREATE TABLE IF NOT EXISTS employees (id INTEGER PRIMARY KEY, name TEXT, department TEXT, salary REAL)')
    conn.executemany('INSERT OR REPLACE INTO employees VALUES (?, ?, ?, ?)', [(1,'Amit','IT',50000),(2,'Neha','HR',40000),(3,'Rahul','IT',55000),(4,'Sneha','Sales',45000),(5,'Pooja','Finance',48000)])
    print(pd.read_sql_query('SELECT * FROM employees', conn))
# Task 4
key = input('TMDB API key (Enter to skip): ').strip()
if key:
    for endpoint, filename in [('popular','tmdb_movies.csv'),('top_rated','tmdb_top_rated.csv')]:
        try:
            response = requests.get('https://api.themoviedb.org/3/movie/'+endpoint, params={'api_key':key,'language':'en-US','page':1}, timeout=30)
            response.raise_for_status()
            movies = pd.DataFrame(response.json()['results'])
            movies[['title','release_date','vote_average','popularity','vote_count']].to_csv(filename,index=False)
            print('Saved', filename)
        except (requests.RequestException, ValueError, KeyError):
            print('TMDB request failed; check credentials and connection.')
else:
    print('TMDB skipped: no key supplied.')
# Task 5
print(raw.shape, raw.dtypes, raw.isna().sum(), raw.duplicated().sum(), sep='\n')
raw.info()
print('Numerical:',raw.select_dtypes(include='number').columns.tolist())
print('Categorical:',raw.select_dtypes(exclude='number').columns.tolist())
# Task 6
df = raw.copy()
df.columns = df.columns.str.strip().str.lower().str.replace(' ','_',regex=False)
for col in ['sepal_length','sepal_width','petal_length','petal_width']:
    df[col] = pd.to_numeric(df[col],errors='coerce')
    df[col] = df[col].fillna(df[col].median())
df['species'] = df['species'].astype('string').fillna('Unknown')
df = df.drop_duplicates().reset_index(drop=True)
df.to_csv('cleaned_iris.csv',index=False)
# Task 7
X = pd.get_dummies(df.drop(columns='species'),dtype=int)
y, labels = pd.factorize(df['species'],sort=True)
print(X.head(), y, labels)
# Task 8
def save(name):
    plt.tight_layout(); plt.savefig(name+'.png',dpi=120); plt.close()
for col in X.columns:
    sns.histplot(data=df,x=col,kde=True,color='C0'); save('hist_'+col)
    sns.boxplot(data=df,x=col); save('box_'+col)
    sns.kdeplot(data=df,x=col,color='C0'); save('kde_'+col)
    sns.rugplot(data=df,x=col,color='C0'); save('rug_'+col)
    q1,q3=df[col].quantile([.25,.75]); iqr=q3-q1
    print(col,'IQR outliers:',df[(df[col]<q1-1.5*iqr)|(df[col]>q3+1.5*iqr)].shape[0])
sns.countplot(data=df,x='species',color='C0'); save('species_count')
plt.pie(df.species.value_counts(),labels=df.species.value_counts().index,autopct='%1.1f%%'); save('species_share')
# Task 9
x,ycol='petal_length','petal_width'
sns.scatterplot(data=df,x=x,y=ycol,hue='species'); save('scatter')
sns.heatmap(X.corr(),annot=True); save('correlation')
sns.barplot(data=df,x='species',y=x,color='C0'); save('bar')
sns.boxplot(data=df,x='species',y=x); save('category_box')
sns.violinplot(data=df,x='species',y=x,color='C0'); save('violin')
sns.regplot(data=df,x=x,y=ycol,color='C0'); save('regression')
sns.lineplot(data=df,x=x,y=ycol,hue='species'); save('line')
sns.histplot(data=df,x=x,y=ycol,color='C0'); save('bivariate_hist')
sns.kdeplot(data=df,x=x,y=ycol,color='C0'); save('bivariate_kde')
sns.pairplot(df,hue='species',diag_kind='hist'); save('pairplot')
sns.lmplot(data=df,x=x,y=ycol,hue='species'); save('lmplot')
sns.relplot(data=df,x=x,y=ycol,col='species'); save('facet')
# Task 10
# Petal length and width have a strong positive association.
# Setosa has the shortest petals on average.
# Virginica has the longest petals on average.
# Species counts are nearly balanced.
# Duplicate measurements are present in the original dataset; missing values are checked.
print('Petal correlation:',X[x].corr(X[ycol]))
print('Mean petal length:',df.groupby('species')[x].mean())
print('Species counts:',df.species.value_counts())
print('Original missing:',raw.isna().sum().sum(),'Duplicates:',raw.duplicated().sum())
print('No model training performed.')
