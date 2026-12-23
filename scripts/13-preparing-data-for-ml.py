# Preparing data for machine learning
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/13-preparing-data-for-ml.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd
from sklearn.linear_model import LinearRegression

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

# ======================================================================
# Why the first fit failed
# ======================================================================

customers = pd.read_csv(DATA_URL + "customers.csv")
print(customers.head())

# ======================================================================
# Finding missing values
# ======================================================================

members = pd.DataFrame({
    "age": [34, None, 51, 28],
    "region": ["North", "South", None, "East"],
    "visits": [4.0, 2.5, 6.1, 3.3],
})
print(members)

print(members.isna())

print(customers.isna().sum())

# ======================================================================
# Rows with a missing value
# ======================================================================

missing_rows = customers.isna().any(axis=1)
print(customers.loc[missing_rows, ["age", "region", "visits_per_month", "avg_basket"]].head())

# ======================================================================
# Dropping rows with dropna()
# ======================================================================

print(customers.shape)
print(customers.dropna().shape)
print(customers.dropna(subset=["age"]).shape)

# ======================================================================
# Filling missing numbers with fillna()
# ======================================================================

customers["age"] = customers["age"].fillna(customers["age"].median())
customers["avg_basket"] = customers["avg_basket"].fillna(customers["avg_basket"].median())
print(customers.loc[missing_rows, ["age", "region", "visits_per_month", "avg_basket"]].head())

# ======================================================================
# Filling missing text with "Unknown"
# ======================================================================

members["region"] = members["region"].fillna("Unknown")
members["age"] = members["age"].fillna(members["age"].median())
print(members)

# ======================================================================
# When to drop and when to fill
# ======================================================================

# ======================================================================
# Text to numbers with get_dummies()
# ======================================================================

print(pd.get_dummies(members, columns=["region"], dtype=int))

customers = pd.get_dummies(customers, columns=["region"], dtype=int)
print(customers.columns)

# ======================================================================
# Choosing X and y
# ======================================================================

X = customers.drop(columns="annual_spend")
y = customers["annual_spend"]
print(X.shape, y.shape)

# ======================================================================
# Checking that X is ready
# ======================================================================

print(X.isna().sum().sum() == 0)
print(X.dtypes)

# ======================================================================
# The NumPy array inside
# ======================================================================

X_array = X.to_numpy()
print(X_array[:3])

# ======================================================================
# Now the model fits
# ======================================================================

model = LinearRegression()
model.fit(X, y)
print("fit worked")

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
