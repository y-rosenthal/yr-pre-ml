# Reading and describing data
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/08-reading-and-describing-data.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

# ======================================================================
# CSV files
# ======================================================================

# ======================================================================
# Reading a CSV file
# ======================================================================

sales = pd.read_csv(DATA_URL + "sales.csv")
print(sales.head())

# ======================================================================
# The first and the last rows
# ======================================================================

print(sales.head(10))

print(sales.tail())

# ======================================================================
# The size, the columns and the dtypes
# ======================================================================

print(sales.shape)

print(sales.columns)

print(sales.dtypes)

# ======================================================================
# A report on the table: info()
# ======================================================================

sales.info()

# ======================================================================
# Summary statistics: describe()
# ======================================================================

print(sales.describe())

# ======================================================================
# Text columns: unique() and nunique()
# ======================================================================

print(sales["store"].unique())

print(sales["store"].nunique())

# ======================================================================
# Selecting columns: a recap
# ======================================================================

print(sales[["date", "store", "units"]].head())

print(sales["units"].sum())

# ======================================================================
# Missing values: a first look
# ======================================================================

customers = pd.read_csv(DATA_URL + "customers.csv")
customers.info()

print(customers[["age", "avg_basket"]].describe())

# ======================================================================
# Writing a CSV file
# ======================================================================

print(sales.head(3).to_csv())

print(sales.head(3).to_csv(index=False))

customers.to_csv("customers_copy.csv", index=False)
print("Wrote customers_copy.csv")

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

# ----- Question 8 (Challenge) -----

# Write your answer here
