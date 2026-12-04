# Assignment 8: Streamlit (Basic App Building)

TuteDude Generative AI course. Four independent beginner-friendly Streamlit apps.

| File | Purpose |
| --- | --- |
| app_basic.py | Name input and greeting button |
| app_discount.py | Discount calculator (0–50%) and optional comparison table |
| app_product_form.py | Sidebar product entry and display |
| app_dashboard.py | Monthly sales metric and bar chart |

## Setup and run

Use Python 3 and open a terminal in this folder.

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app_basic.py
```

Stop the server with Ctrl+C before running another app:

```powershell
python -m streamlit run app_discount.py
python -m streamlit run app_product_form.py
python -m streamlit run app_dashboard.py
```

No authentication, explicit session state, APIs, uploads, databases or pandas code. Product details are displayed only for the current button click, not saved. The dashboard chart uses the specified list of sales values in month order.
