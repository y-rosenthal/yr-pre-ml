# Series and DataFrames
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/07-series-and-dataframes.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd

# ======================================================================
# Numbers need labels
# ======================================================================

# ======================================================================
# A Series: values with labels
# ======================================================================

monthly_sales = pd.Series([52.3, 48.1, 61.7, 39.5, 45.0, 53.4])
print(monthly_sales)

monthly_sales = pd.Series(
    [52.3, 48.1, 61.7, 39.5, 45.0, 53.4],
    index=["S1", "S2", "S3", "S4", "S5", "S6"],
    name="sales",
)
print(monthly_sales)

# ======================================================================
# The values and the index
# ======================================================================

print(monthly_sales.to_numpy())

print(monthly_sales.index)

# ======================================================================
# Arithmetic works as with arrays
# ======================================================================

print(monthly_sales * 1.10)

# ======================================================================
# Selecting a value by its label
# ======================================================================

print(monthly_sales["S3"])

# ======================================================================
# A DataFrame: a table of columns
# ======================================================================

stores = pd.DataFrame({
    "store": ["S1", "S2", "S3", "S4", "S5", "S6"],
    "city": ["Boston", "Atlanta", "Chicago", "Denver", "Miami", "Seattle"],
    "region": ["East", "South", "North", "West", "South", "West"],
    "employees": [12, 8, 15, 6, 9, 10],
    "sales": [52.3, 48.1, 61.7, 39.5, 45.0, 53.4],
})
print(stores)

# ======================================================================
# One column is a Series
# ======================================================================

print(stores["sales"])

# ======================================================================
# Several columns: double brackets
# ======================================================================

print(stores[["city", "sales"]])

# An error on purpose: take away the "# " to see it. The program stops at the error.
# stores["city", "sales"]

# ======================================================================
# The size and the parts of a table
# ======================================================================

print(stores.shape)
print(len(stores))

print(stores.columns)
print(stores.index)

# ======================================================================
# The type of each column
# ======================================================================

print(stores.dtypes)

# ======================================================================
# Adding a column
# ======================================================================

stores["opened"] = [2012, 2018, 2009, 2021, 2016, 2019]
print(stores)

stores["sales_per_employee"] = stores["sales"] / stores["employees"]
print(stores)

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

# ----- Question 7 (Challenge) -----

# Write your answer here
