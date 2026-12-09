# Indexing, slicing and arithmetic
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/04-indexing-and-arithmetic.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import numpy as np

# ======================================================================
# The shop's data
# ======================================================================

prices = np.array([12.00, 4.50, 7.25, 30.00, 2.75, 15.50])
units = np.array([10, 25, 8, 2, 40, 6])
print(prices)

# ======================================================================
# One element: indexing
# ======================================================================

print(prices[0])

print(prices[3] * units[3])

print(prices[-1])

# ======================================================================
# Several elements: slicing
# ======================================================================

print(prices[1:4])

print(prices[:3])

print(prices[::2])

# ======================================================================
# Changing an element
# ======================================================================

gift_prices = np.array([25, 40, 15, 60])
gift_prices[2] = 12
print(gift_prices)

gift_prices[0] = 24.99
print(gift_prices)

# ======================================================================
# A slice is a view
# ======================================================================

first_two = gift_prices[:2]
first_two[0] = 0
print(gift_prices)

gift_prices[0] = 25
first_two = gift_prices[:2].copy()
first_two[0] = 0
print(gift_prices)

# ======================================================================
# Arithmetic between two arrays
# ======================================================================

revenue = units * prices
print(revenue)

costs = np.array([7.00, 2.00, 4.00, 18.00, 1.25, 6.50])
print(prices - costs)

print(revenue.sum())

# ======================================================================
# Arithmetic with a number
# ======================================================================

print(prices * 0.9)

# ======================================================================
# Arrays of different lengths
# ======================================================================

this_week = np.array([12, 20, 9])
# An error on purpose: take away the "# " to see it. The program stops at the error.
# this_week * prices

# ======================================================================
# NumPy functions for whole arrays
# ======================================================================

euros = prices * 0.9137
print(euros)

print(np.round(euros, 2))

forecast = np.array([12, 20, 10, 2, 35, 8])
errors = units - forecast
print(errors)

print(np.abs(errors))

squared = errors ** 2
print(np.sqrt(squared))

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
