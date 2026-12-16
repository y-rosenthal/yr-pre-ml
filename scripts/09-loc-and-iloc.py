# Selecting with loc and iloc
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/09-loc-and-iloc.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

# ======================================================================
# Labels and positions
# ======================================================================

stores = pd.DataFrame(
    {
        "city": ["Boston", "Albany", "Miami", "Tampa", "Denver"],
        "region": ["North", "North", "South", "South", "West"],
        "employees": [12, 8, 20, 15, 9],
        "sales": [52000, 31000, 87000, 64000, 40000],
    },
    index=["S1", "S2", "S3", "S4", "S5"],
)
print(stores)

# ======================================================================
# Making a column the index
# ======================================================================

table = pd.DataFrame({"store": ["S1", "S2", "S3"], "employees": [12, 8, 20]})
table = table.set_index("store")
print(table)

# ======================================================================
# One row by label: loc
# ======================================================================

print(stores.loc["S3"])

# ======================================================================
# One value: row, then column
# ======================================================================

print(stores.loc["S3", "employees"])

# ======================================================================
# Several rows and columns
# ======================================================================

print(stores.loc[["S1", "S4"], ["city", "sales"]])

# ======================================================================
# A label slice includes the end
# ======================================================================

print(stores.loc["S2":"S4"])

# ======================================================================
# Positions: iloc
# ======================================================================

print(stores.iloc[0])

print(stores.iloc[0, 2])

# ======================================================================
# A position slice excludes the end
# ======================================================================

print(stores.iloc[1:3])

print(stores.iloc[:, 0:2])

# ======================================================================
# All the forms in one table
# ======================================================================

# ======================================================================
# loc and iloc on a data file
# ======================================================================

sales = pd.read_csv(DATA_URL + "sales.csv")
print(sales.head())

# ======================================================================
# After sorting, labels and positions differ
# ======================================================================

by_price = sales.sort_values("price")
print(by_price.head())

print(by_price.iloc[0])

print(by_price.loc[0])

# ======================================================================
# Changing one value with loc
# ======================================================================

stores.loc["S3", "employees"] = 25
print(stores)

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
