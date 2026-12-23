# 9b. Additions: missing values — NaN, NaT, and friends
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/08b-additions-missing-values.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd
import numpy as np

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

# ======================================================================
# The data
# ======================================================================

customers = pd.read_csv(DATA_URL + "customers.csv")
print(customers.head())

# ======================================================================
# Missing is not one thing
# ======================================================================

# ======================================================================
# NaN: a missing number
# ======================================================================

ages = pd.Series([29.0, 64.0, np.nan])
print(ages)

print(np.nan == np.nan)
print(ages == np.nan)

# ======================================================================
# Finding missing values: isna() and notna()
# ======================================================================

print(ages.isna())
print(ages.notna())

print(customers.isna().sum())

# ======================================================================
# What NaN does to a column of numbers
# ======================================================================

print(29.0 + np.nan)
print(ages + 1)

print(customers["age"].dtype)
print(customers["months_as_customer"].dtype)

# ======================================================================
# None: Python's nothing
# ======================================================================

regions = pd.Series(["North", None, "East"], dtype=object)
print(regions)

print(regions.isna())
print(regions.notna())

print(pd.Series([30, 41, None]))

# ======================================================================
# NaT: a missing date
# ======================================================================

signups = pd.to_datetime(pd.Series(["2025-01-02", None]))
print(signups)

print(signups.isna())
print(signups.notna())

# ======================================================================
# pd.NA: missing, with whole numbers kept
# ======================================================================

age_int = customers["age"].astype("Int64")
print(age_int.head())

print(age_int.isna().sum())
print(age_int.notna().sum())

print(pd.Series([30, None, 41], dtype="Int64"))

print(pd.Series([True, None, False], dtype="boolean"))

print(pd.Series([30, None, 17], dtype="Int64") >= 18)

# ======================================================================
# Things that look missing but are not
# ======================================================================

print(pd.Series(["North", "", "East"], dtype=object).isna())

print(pd.Series([10.0, np.inf]).isna())

print(pd.Series(["NA", "N/A", ""]).isna())

# ======================================================================
# All the kinds together
# ======================================================================

mixed = pd.Series([np.nan, None, pd.NaT, pd.NA, 0, ""], dtype=object)
print(mixed.isna())

# ======================================================================
# How missing looks in each kind of column
# ======================================================================

kinds = pd.DataFrame({
    "age_float": [29.0, np.nan, 64.0],
    "age_Int64": pd.array([29, pd.NA, 64], dtype="Int64"),
    "region": pd.Categorical(["North", None, "South"]),
    "region_text": pd.Series(["North", None, "South"], dtype=object),
})
print(kinds)

print(kinds.isna())

small = pd.DataFrame({
    "age": [29.0, np.nan],
    "score": [1.5, np.nan],
    "region": ["North", None],
    "member": [True, None],
    "joined": pd.to_datetime(["2025-01-02", None]),
})
print(small.convert_dtypes())

# ======================================================================
# What missing does to calculations
# ======================================================================

spending = pd.Series([10.0, 20.0, np.nan])
print(spending.sum())
print(spending.mean())

# ======================================================================
# Questions
# ======================================================================

# ----- Question 1 (Easy) -----

# Write your answer here

# ----- Question 2 (Easy) -----

# Write your answer here

# ----- Question 3 (Easy) -----

# Write your answer here

# ----- Question 4 (Easy) -----

# Write your answer here

# ----- Question 5 (Medium) -----

# Write your answer here

# ----- Question 6 (Medium) -----

# Write your answer here

# ----- Question 7 (Medium) -----

# Write your answer here

# ----- Question 8 (Medium) -----

# Write your answer here

# ----- Question 9 (Hard) -----

# Write your answer here

# ----- Question 10 (Hard) -----

# Write your answer here

# ----- Question 11 (Hard) -----

# Write your answer here

# ----- Question 12 (Hard) -----

# Write your answer here

# ----- Question 13 (Challenge) -----

# Write your answer here

# ======================================================================
# Summary
# ======================================================================
