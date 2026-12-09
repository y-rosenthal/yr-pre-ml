# A first machine-learning example
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/01-first-ml-example.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

# ======================================================================
# The business question
# ======================================================================

# ======================================================================
# Step 1: read the data
# ======================================================================

customers = pd.read_csv(DATA_URL + "customers.csv")
print(customers.head())

print(customers.shape)

# ======================================================================
# Step 2: choose the target and the predictors
# ======================================================================

X = customers.drop(columns="annual_spend")
y = customers["annual_spend"]
print(X.shape)

# ======================================================================
# A first try fails
# ======================================================================

model = LinearRegression()
# An error on purpose: take away the "# " to see it. The program stops at the error.
# model.fit(X, y)

print(customers.isna().sum())

# ======================================================================
# Step 3: prepare the data
# ======================================================================

clean = customers.dropna()
clean = pd.get_dummies(clean, columns=["region"])
print(clean.shape)

print(clean[["annual_spend", "region_East", "region_North", "region_South", "region_West"]].head())

X = clean.drop(columns="annual_spend")
y = clean["annual_spend"]

# ======================================================================
# Step 4: split the data into training and test sets
# ======================================================================

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
print(X_train.shape, X_test.shape)

# ======================================================================
# Step 5: train three models
# ======================================================================

linear = LinearRegression()
linear.fit(X_train, y_train)

tree = DecisionTreeRegressor(max_depth=5, random_state=42)
tree.fit(X_train, y_train)

forest = RandomForestRegressor(n_estimators=200, random_state=42)
forest.fit(X_train, y_train)

print("The three models are trained.")

# ======================================================================
# Step 6: predict, and measure the error
# ======================================================================

forest_predictions = forest.predict(X_test)
print(forest_predictions[:5])

print(y_test.head())

for name, model in [("linear regression", linear), ("decision tree", tree), ("random forest", forest)]:
    predictions = model.predict(X_test)
    error = mean_absolute_error(y_test, predictions)
    print(f"{name:18} MAE: ${error:,.0f}")

# ======================================================================
# The important point
# ======================================================================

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

# ----- Question 6 (Hard) -----

# Write your answer here

# ----- Question 7 (Challenge) -----

# Write your answer here
