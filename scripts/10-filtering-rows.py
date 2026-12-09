# Filtering rows
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/10-filtering-rows.html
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
# A comparison gives a mask
# ======================================================================

many_units = sales["units"] > 10
print(many_units.head())

# ======================================================================
# Keeping the rows that match
# ======================================================================

big_sales = sales[sales["units"] > 10]
print(big_sales.head())

# ======================================================================
# Counting the rows that match
# ======================================================================

print(many_units.sum())
print(len(big_sales))

# ======================================================================
# Conditions on text
# ======================================================================

s1_sales = sales[sales["store"] == "S1"]
print(len(s1_sales))

# ======================================================================
# Two conditions at once: &
# ======================================================================

electronics_discount = (sales["category"] == "Electronics") & (sales["discount"] > 0)
print(electronics_discount.sum())

# ======================================================================
# Or, and not: | and ~
# ======================================================================

s1_or_s2 = (sales["store"] == "S1") | (sales["store"] == "S2")
not_grocery = ~(sales["category"] == "Grocery")
print(s1_or_s2.sum())
print(not_grocery.sum())

# ======================================================================
# Several values: isin
# ======================================================================

three_stores = sales["store"].isin(["S1", "S2", "S5"])
print(three_stores.sum())

# ======================================================================
# Rows and columns at once with loc
# ======================================================================

print(sales.loc[sales["units"] > 10, ["date", "store", "units"]].head())

# ======================================================================
# Changing the matching rows
# ======================================================================

sales2 = sales.copy()
sales2.loc[sales2["store"] == "S1", "discount"] = 0.5
print(sales2.head())

print((sales2["discount"] == 0.5).sum())
print((sales["discount"] == 0.5).sum())

# ======================================================================
# The chained-assignment trap
# ======================================================================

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

# ----- Question 6 (Medium) -----

# Write your answer here

# ----- Question 7 (Hard) -----

# Write your answer here

# ----- Question 8 (Hard) -----

# Write your answer here

# ----- Question 9 (Challenge) -----

# Write your answer here
