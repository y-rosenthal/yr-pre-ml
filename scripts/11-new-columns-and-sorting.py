# New columns and sorting
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/11-new-columns-and-sorting.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

sales = pd.read_csv(DATA_URL + "sales.csv")
print(sales.head())

# ======================================================================
# A new column from other columns
# ======================================================================

sales["revenue"] = sales["units"] * sales["price"] * (1 - sales["discount"])
print(sales[["units", "price", "discount", "revenue"]].head())

# ======================================================================
# Rounding a column
# ======================================================================

sales["revenue"] = sales["revenue"].round(2)
print(sales[["units", "price", "discount", "revenue"]].head())

# ======================================================================
# A column from text: .str
# ======================================================================

sales["month"] = sales["date"].str[:7]
print(sales[["date", "month"]].head())

# ======================================================================
# A column from a condition
# ======================================================================

sales["size"] = "small"
sales.loc[sales["units"] >= 8, "size"] = "large"
print(sales[["units", "size"]].head())

# ======================================================================
# Renaming columns
# ======================================================================

sales = sales.rename(columns={"size": "order_size"})
print(list(sales.columns))

# ======================================================================
# Dropping columns
# ======================================================================

report = sales.drop(columns=["date", "region", "price", "discount"])
print(report.head())

# ======================================================================
# Sorting the rows
# ======================================================================

print(report.sort_values("revenue").head())

# ======================================================================
# The top 5
# ======================================================================

print(report.sort_values("revenue", ascending=False).head())

# ======================================================================
# Sorting by two columns
# ======================================================================

print(report.sort_values(["store", "revenue"], ascending=[True, False]).head())

# ======================================================================
# A fresh index: reset_index
# ======================================================================

top5 = report.sort_values("revenue", ascending=False).head()
top5 = top5.reset_index(drop=True)
print(top5)

# ======================================================================
# A shortcut: nlargest
# ======================================================================

print(report.nlargest(5, "revenue"))

# ======================================================================
# Summary
# ======================================================================

# ======================================================================
# Practice questions
# ======================================================================

# ----- Question 1 (Easy) -----

# Write your answer here

# ----- Question 2 (Easy) -----

# Write your answer here

# ----- Question 3 (Easy) -----

# Write your answer here

# ----- Question 4 (Medium) -----

# Write your answer here

# ----- Question 5 (Medium) -----

# Write your answer here

# ----- Question 6 (Hard) -----

# Write your answer here

# ----- Question 7 (Hard) -----

# Write your answer here

# ----- Question 8 (Challenge) -----

# Write your answer here
