# From lists to NumPy arrays
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/03-lists-and-arrays.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import numpy as np

# ======================================================================
# Adding tax to a list of prices
# ======================================================================

prices_list = [20.00, 8.50, 12.25, 42.00, 4.50]

taxed_list = []
for price in prices_list:
    taxed_list.append(price * 1.08)
print(taxed_list)

print([price * 1.08 for price in prices_list])

# An error on purpose: take away the "# " to see it. The program stops at the error.
# prices_list * 1.08

# ======================================================================
# The same prices in a NumPy array
# ======================================================================

prices = np.array([20.00, 8.50, 12.25, 42.00, 4.50])
print(prices)

print(prices * 1.08)

# ======================================================================
# One object with many values
# ======================================================================

print(type(prices))

print(len(prices), prices.size)

# ======================================================================
# The type of the values: dtype
# ======================================================================

print(prices.dtype)

units = np.array([3, 10, 1, 2, 25])
print(units.dtype)

mixed = np.array([3, 1.5, 4])
print(mixed)

regions = np.array(["North", "South", "East"])
print(regions)

# ======================================================================
# Lists and arrays behave differently
# ======================================================================

week1 = [30, 12, 25]
week2 = [28, 15, 20]
print(week1 + week2)

print(np.array(week1) + np.array(week2))

print(week1 * 2)

print(np.array(week1) * 2)

# ======================================================================
# Evenly spaced numbers: np.arange
# ======================================================================

print(np.arange(5))

months = np.arange(1, 13)
print(months)

print(np.arange(10, 60, 10))

# ======================================================================
# From an array back to a list: tolist()
# ======================================================================

taxed = prices * 1.08
print(taxed.tolist())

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
