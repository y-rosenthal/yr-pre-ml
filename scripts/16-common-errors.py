# Common errors and how to fix them
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/16-common-errors.html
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
# How to read an error message
# ======================================================================

# ======================================================================
# NameError: a cell that did not run
# ======================================================================

# An error on purpose: take away the "# " to see it. The program stops at the error.
# sales.head()

sales = pd.read_csv(DATA_URL + "sales.csv")
print(sales.head())

# ======================================================================
# NameError: a typo in a name
# ======================================================================

# An error on purpose: take away the "# " to see it. The program stops at the error.
# sale["units"].sum()

print(sales["units"].sum())

# ======================================================================
# ModuleNotFoundError: a misspelled package
# ======================================================================

# An error on purpose: take away the "# " to see it. The program stops at the error.
# import pandsa

import pandas as pd
print(pd.__version__)

# ======================================================================
# SyntaxError and IndentationError: code that is not Python
# ======================================================================

# ======================================================================
# TypeError: adding text and a number
# ======================================================================

revenue = 1234.5
# An error on purpose: take away the "# " to see it. The program stops at the error.
# "Revenue: $" + revenue

print("Revenue: $" + str(revenue))
print(f"Revenue: ${revenue:,.2f}")

# ======================================================================
# HTTPError: a misspelled data file
# ======================================================================

# An error on purpose: take away the "# " to see it. The program stops at the error.
# customers = pd.read_csv(DATA_URL + "customer.csv")

customers = pd.read_csv(DATA_URL + "customers.csv")
print(customers.shape)

# ======================================================================
# FileNotFoundError: a file on your computer
# ======================================================================

# ======================================================================
# KeyError: a misspelled column name
# ======================================================================

# An error on purpose: take away the "# " to see it. The program stops at the error.
# sales["Store"]

print(sales.columns)
print(sales["store"].nunique())

# ======================================================================
# AttributeError: a name after the dot that does not exist
# ======================================================================

# An error on purpose: take away the "# " to see it. The program stops at the error.
# sales.shpe

print(sales.shape)

# ======================================================================
# ValueError: arrays of different lengths
# ======================================================================

units = np.array([3, 1, 4, 2])
prices = np.array([2.50, 10.00, 4.00])
# An error on purpose: take away the "# " to see it. The program stops at the error.
# units * prices

prices = np.array([2.50, 10.00, 4.00, 7.50])
print(units.shape, prices.shape)
print(units * prices)

# ======================================================================
# IndexError: a position that does not exist
# ======================================================================

# An error on purpose: take away the "# " to see it. The program stops at the error.
# prices[4]

print(prices[3], prices[-1])

# ======================================================================
# ValueError: and instead of &
# ======================================================================

# An error on purpose: take away the "# " to see it. The program stops at the error.
# sales[sales["units"] > 10 and sales["region"] == "North"]

big_north = sales[(sales["units"] > 10) & (sales["region"] == "North")]
print(len(big_north))

# ======================================================================
# A warning: chained assignment
# ======================================================================

sales2 = sales.copy()
sales2.loc[sales2["store"] == "S1", "discount"] = 0.5
print(sales2.loc[sales2["store"] == "S1", "discount"].unique())

# ======================================================================
# ValueError from fit: text in X
# ======================================================================

X = customers[["visits_per_month", "region"]]
y = customers["annual_spend"]
model = LinearRegression()
# An error on purpose: take away the "# " to see it. The program stops at the error.
# model.fit(X, y)

X = customers[["visits_per_month", "region"]]
X = pd.get_dummies(X, columns=["region"], dtype=int)
model = LinearRegression()
model.fit(X, y)
print("fit worked")

# ======================================================================
# ValueError from fit: missing values
# ======================================================================

X = customers[["visits_per_month", "age"]]
y = customers["annual_spend"]
model = LinearRegression()
# An error on purpose: take away the "# " to see it. The program stops at the error.
# model.fit(X, y)

clean = customers.dropna(subset=["age"])
X = clean[["visits_per_month", "age"]]
y = clean["annual_spend"]
print(X.shape, y.shape)
model = LinearRegression()
model.fit(X, y)
print("fit worked")

# ======================================================================
# ValueError from fit: one column instead of a table
# ======================================================================

X = customers["visits_per_month"]
y = customers["annual_spend"]
model = LinearRegression()
# An error on purpose: take away the "# " to see it. The program stops at the error.
# model.fit(X, y)

X = customers[["visits_per_month"]]
print(X.shape, y.shape)
model = LinearRegression()
model.fit(X, y)
print("fit worked")

# ======================================================================
# ValueError from predict: other columns than in fit
# ======================================================================

X = customers[["visits_per_month", "months_as_customer"]]
model = LinearRegression()
model.fit(X, y)

new_customer = pd.DataFrame({"visits_per_month": [3.0]})
# An error on purpose: take away the "# " to see it. The program stops at the error.
# model.predict(new_customer)

new_customer = pd.DataFrame({"visits_per_month": [3.0], "months_as_customer": [10]})
print(model.predict(new_customer))

# ======================================================================
# When you are stuck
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

# ----- Question 7 (Medium) -----

# Write your answer here

# ----- Question 8 (Medium) -----

# Write your answer here

# ----- Question 9 (Hard) -----

# Write your answer here

# ----- Question 10 (Challenge) -----

# Write your answer here
