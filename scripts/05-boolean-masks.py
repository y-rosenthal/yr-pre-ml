# Comparisons and Boolean masks
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/05-boolean-masks.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import numpy as np
import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

# ======================================================================
# A comparison gives True or False for each value
# ======================================================================

prices = np.array([12.5, 48.0, 75.0, 19.99, 120.0, 55.5, 8.75, 64.0])
units = np.array([30, 12, 5, 41, 2, 9, 60, 15])
print(prices > 50)

expensive = prices > 50
print(expensive.dtype)

# ======================================================================
# Filtering: keeping the values where the mask is True
# ======================================================================

print(prices[expensive])

print(units[prices > 50])

# ======================================================================
# Combining conditions with &, | and ~
# ======================================================================

print(prices[(prices > 20) & (prices < 70)])

print(prices[(prices < 10) | (prices > 100)])
print(prices[~expensive])

# ======================================================================
# Why not and? Why the parentheses?
# ======================================================================

# An error on purpose: take away the "# " to see it. The program stops at the error.
# prices[(prices > 20) and (prices < 70)]

# ======================================================================
# Summaries: one number from many values
# ======================================================================

print("total:  ", units.sum())
print("average:", units.mean())
print("lowest: ", units.min())
print("highest:", units.max())
print("median: ", np.median(units))

# ======================================================================
# Where is the largest value? argmax
# ======================================================================

print(prices.argmax())

products = ["mug", "backpack", "desk lamp", "notebooks", "headphones", "keyboard", "pens", "stand"]
top = prices.argmax()
print(products[top], "cost", prices[top], "dollars and sold", units[top], "units")

# ======================================================================
# Counting with a mask
# ======================================================================

print("count:", expensive.sum())
print("share:", expensive.mean())

# ======================================================================
# 500 real customers
# ======================================================================

customers = pd.read_csv(DATA_URL + "customers.csv")
visits = customers["visits_per_month"].to_numpy()
print(visits[:10])

print("customers:", visits.size)
print("average:  ", np.round(visits.mean(), 2))
print("median:   ", np.median(visits))
print("lowest:   ", visits.min())
print("highest:  ", visits.max())

# ======================================================================
# Counting and comparing groups of customers
# ======================================================================

frequent = visits > 6
print("frequent visitors:", frequent.sum())
print("share:", frequent.mean())

spend = customers["annual_spend"].to_numpy()
print("frequent visitors:", np.round(spend[frequent].mean(), 2))
print("other customers:  ", np.round(spend[~frequent].mean(), 2))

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
