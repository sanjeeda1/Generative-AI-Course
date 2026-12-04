# Assignment 11: Matplotlib (Core Plot Types & Visualization)

Seven tasks in one Python file; eight charts. Uses only matplotlib.pyplot and basic Python. No Pandas or Seaborn.

## Dataset
[Kaggle Sample Sales Data](https://www.kaggle.com/datasets/kyanyoga/sample-sales-data), retrieved via the [public CSV mirror](https://github.com/JefPratama/Sales-Dashboard/blob/main/sales_data_sample.csv). Monthly and category totals use all 2,345 transaction rows in 2003 and 2004, including all statuses. The incomplete 2005 year is excluded. Scatter and histogram use the first 40 rows of 2004 in source order. Numeric sales distribution is used for Task 6, as permitted by its instructions. Pie chart shows share of dataset sales, not real market share. Only derived totals and numeric samples are embedded, not customer details.

## Run

```powershell
python -m pip install -r requirements.txt
python assignment11.py
```

Close each plot window to proceed to the next. Eight PNGs are saved in the current working directory. For headless testing set MPLBACKEND=Agg.
