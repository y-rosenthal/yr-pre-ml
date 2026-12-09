# Grouping and summarizing
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/12-grouping-and-summarizing.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd
import matplotlib.pyplot as plt

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

# ======================================================================
# The data
# ======================================================================

sales = pd.read_csv(DATA_URL + "sales.csv")
sales["revenue"] = (sales["units"] * sales["price"] * (1 - sales["discount"])).round(2)
sales["month"] = sales["date"].str[:7]
print(sales.head())

# ======================================================================
# Counting values with value_counts()
# ======================================================================

print(sales["store"].value_counts())

print(sales["category"].value_counts(normalize=True))

# ======================================================================
# Grouping: one number for each group
# ======================================================================

small = pd.DataFrame({
    "store": ["S1", "S2", "S1", "S2", "S1"],
    "revenue": [100, 40, 50, 60, 30],
})
print(small.groupby("store")["revenue"].sum())

print(sales.groupby("store")["revenue"].sum())

# ======================================================================
# Other summaries: mean, count and size
# ======================================================================

print(sales.groupby("store")["revenue"].mean().round(2))

print(sales.groupby("store").size())

# ======================================================================
# Choose the number columns first
# ======================================================================

# An error on purpose: take away the "# " to see it. The program stops at the error.
# sales.groupby("store").mean()

print(sales.groupby("store")[["units", "revenue"]].sum())

# ======================================================================
# Sorting a grouped result
# ======================================================================

store_revenue = sales.groupby("store")["revenue"].sum()
print(store_revenue.sort_values(ascending=False))

# ======================================================================
# Grouping by two columns
# ======================================================================

print(sales.groupby(["region", "category"])["revenue"].sum())

# ======================================================================
# Several summaries at once with agg()
# ======================================================================

print(sales.groupby("category")["revenue"].agg(["sum", "mean", "count"]).round(2))

# ======================================================================
# Back to a DataFrame with reset_index()
# ======================================================================

by_store = sales.groupby("store")["revenue"].sum().reset_index()
print(by_store[by_store["revenue"] > 40000])

# ======================================================================
# A bar chart
# ======================================================================

store_revenue.sort_values(ascending=False).plot(kind="bar")
plt.title("Revenue by store")
plt.xlabel("Store")
plt.ylabel("Revenue ($)")
plt.show()

# ======================================================================
# A line chart
# ======================================================================

monthly = sales.groupby("month")["revenue"].sum()
monthly.plot(kind="line", marker="o")
plt.title("Revenue by month")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.show()

# ======================================================================
# Summary
# ======================================================================

# ======================================================================
# Further reading
# ======================================================================

# ======================================================================
# Practice questions
# ======================================================================

# ----- Question 1 (Easy) -----

# Write your answer here

# ----- Question 2 (Easy) -----

# Write your answer here

# ----- Question 3 (Medium) -----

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
