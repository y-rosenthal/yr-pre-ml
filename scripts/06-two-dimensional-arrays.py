# Two-dimensional arrays
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/06-two-dimensional-arrays.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

# ======================================================================
# A table of numbers
# ======================================================================

units = np.array([
    [150, 160, 140, 175, 155, 120],
    [80, 90, 85, 95, 90, 100],
    [140, 150, 175, 170, 190, 195],
    [60, 65, 70, 60, 75, 90],
])
print(units)

# ======================================================================
# The shape: rows and columns
# ======================================================================

print("shape:", units.shape)
print("ndim: ", units.ndim)
print("size: ", units.size)

# ======================================================================
# One value: a[row, col]
# ======================================================================

print(units[1, 2])

# ======================================================================
# A whole row or a whole column
# ======================================================================

print(units[1])

print(units[:, 2])

# ======================================================================
# Slicing rows and columns
# ======================================================================

print(units[0:2, 0:3])

# ======================================================================
# Summaries along an axis
# ======================================================================

print(units.sum())

print(units.sum(axis=0))

print(units.sum(axis=1))

print(units.mean(axis=1))
print(units.max(axis=0))

# ======================================================================
# Arithmetic with a number
# ======================================================================

revenue = units * 25
print(revenue)

# ======================================================================
# The bridge to machine learning: X and y
# ======================================================================

customers = pd.read_csv(DATA_URL + "customers.csv")
X = customers[["months_as_customer", "visits_per_month"]].to_numpy()
y = customers["annual_spend"].to_numpy()
print(X.shape, y.shape)

print(X[:3])
print(y[:3])

model = LinearRegression()
# An error on purpose: take away the "# " to see it. The program stops at the error.
# model.fit(X, y[:400])

model = LinearRegression()
model.fit(X, y)
print(np.round(model.coef_, 2))

# ======================================================================
# Back to the first machine-learning example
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

# ----- Question 6 (Hard) -----

# Write your answer here

# ----- Question 7 (Hard) -----

# Write your answer here

# ----- Question 8 (Challenge) -----

# Write your answer here
