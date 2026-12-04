import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("tips.csv")
x, y, category = "total_bill", "tip", "time"

def save(name):
    plt.savefig(name + ".png", bbox_inches="tight")
    plt.close()

# Task 1: Relational plots
sns.relplot(data=df, x=x, y=y, hue=category, kind="line")
save("01_relational")
sns.relplot(data=df, x=x, y=y, hue=category, kind="scatter")
save("02_scatter")

# Task 2: Line, scatter-style line and facet
sns.lineplot(data=df, x=x, y=y, hue=category)
save("03_line")
sns.lineplot(data=df, x=x, y=y, hue=category, marker="o", linestyle="None")
save("04_scatter_style")
sns.relplot(data=df, x=x, y=y, col=category, kind="line")
save("05_line_facet")

# Task 3: Distribution plots
sns.histplot(data=df, x=x)
save("06_histogram")
sns.kdeplot(data=df, x=x)
save("07_kde")
sns.rugplot(data=df, x=x)
save("08_rug")
sns.histplot(data=df, x=x, kde=True)
save("09_hist_kde")

# Task 4: Bivariate distributions
sns.histplot(data=df, x=x, y=y, cbar=True)
save("10_bivariate_hist")
sns.kdeplot(data=df, x=x, y=y)
save("11_bivariate_kde")

# Task 5: Matrix plots
sns.pairplot(df[[x, y, "size"]], diag_kind="hist")
save("12_pairplot")
sns.heatmap(df[[x, y, "size"]].corr(), annot=True)
save("13_correlation")

# Task 6: Categorical plots
sns.barplot(data=df, x=category, y=y)
save("14_bar")
sns.boxplot(data=df, x=category, y=y)
save("15_box")
sns.violinplot(data=df, x=category, y=y)
save("16_violin")
sns.countplot(data=df, x=category)
save("17_count")

# Task 7: Regression plots
sns.regplot(data=df, x=x, y=y)
save("18_regression")
sns.lmplot(data=df, x=x, y=y, hue=category)
save("19_lmplot")

# Task 8: FacetGrid and figure-level dashboard (three figures)
grid = sns.FacetGrid(df, col=category)
grid.map_dataframe(sns.scatterplot, x=x, y=y)
save("20_facetgrid")
sns.relplot(data=df, x=x, y=y, col=category)
save("21_dashboard_relplot")
sns.catplot(data=df, x="day", y=y, col=category, kind="box")
save("22_dashboard_catplot")
sns.displot(data=df, x=x, col=category, kde=True)
save("23_dashboard_displot")
print("Generated 23 plots.")
