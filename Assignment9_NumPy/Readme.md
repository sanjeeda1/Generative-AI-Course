# Assignment 9: NumPy (Mathematical & Statistical Operations)

TuteDude Generative AI course. Seven independent scripts using only NumPy and basic Python, without pandas, matplotlib or explicit loops.

| File | Topic |
| --- | --- |
| task1.py | Array creation, shape and dtype |
| task2.py | Elementwise arithmetic, including optional np.add and np.subtract |
| task3.py | Square root, exponential, natural logarithm, sum and cumulative sum |
| task4.py | Row and column aggregation |
| task5.py | Statistical operations |
| task6.py | Sorting, percentiles and above-average count |
| task7.py | Weekly sales analysis |

## Setup and run

From this folder, run `python -m pip install -r requirements.txt`, then run each script using `python task1.py` through `python task7.py`.

Variance and standard deviation use NumPy's default population convention (ddof=0). Percentiles use the default linear method. Sales days are numbered 1–7 because weekday names were not specified. Integer dtype may vary by platform.
