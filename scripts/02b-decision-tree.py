# Inside a decision tree
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/02b-decision-tree.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor, plot_tree, export_text
from sklearn.metrics import mean_absolute_error

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

customers = pd.read_csv(DATA_URL + "customers.csv")
visits = customers["visits_per_month"]
spend = customers["annual_spend"]
print(spend.mean())

# ======================================================================
# One question
# ======================================================================

yes = visits <= 4
print("yes:", yes.sum(), "customers, average spending", round(spend[yes].mean(), 2))
print("no: ", (~yes).sum(), "customers, average spending", round(spend[~yes].mean(), 2))

# ======================================================================
# How good is a question?
# ======================================================================

def error_of_question(cut):
    yes = visits <= cut
    errors_yes = spend[yes] - spend[yes].mean()
    errors_no = spend[~yes] - spend[~yes].mean()
    return ((errors_yes ** 2).sum() + (errors_no ** 2).sum()) / len(spend)


print(error_of_question(4))

for cut in [2, 3, 4, 5, 6]:
    print(cut, round(error_of_question(cut)))

# ======================================================================
# What fit does for a tree
# ======================================================================

X = customers[["visits_per_month"]]
y = customers["annual_spend"]

small_tree = DecisionTreeRegressor(max_depth=1, random_state=42)
small_tree.fit(X, y)

plt.figure(figsize=(7, 3.5))
plot_tree(small_tree, feature_names=X.columns, impurity=False, precision=2, filled=True)
plt.show()

print(error_of_question(4.35))

# ======================================================================
# More questions: a deeper tree
# ======================================================================

tree = DecisionTreeRegressor(max_depth=2, random_state=42)
tree.fit(X, y)

plt.figure(figsize=(10, 4.5))
plot_tree(tree, feature_names=X.columns, impurity=False, precision=2, filled=True)
plt.show()

new_customers = pd.DataFrame({"visits_per_month": [6, 2, 9]})
print(tree.predict(new_customers))

# ======================================================================
# A picture of the rule
# ======================================================================

grid = pd.DataFrame({"visits_per_month": [i / 10 for i in range(5, 121)]})

plt.scatter(visits, spend, s=10)
plt.plot(grid["visits_per_month"], tree.predict(grid), color="red")
plt.xlabel("visits per month")
plt.ylabel("annual spend ($)")
plt.title("A decision tree predicts in steps")
plt.show()

# ======================================================================
# Questions about several predictors
# ======================================================================

complete = customers.dropna()
X2 = complete[["visits_per_month", "avg_basket"]]
y2 = complete["annual_spend"]

tree2 = DecisionTreeRegressor(max_depth=3, random_state=42)
tree2.fit(X2, y2)
print(export_text(tree2, feature_names=X2.columns))

two_customers = pd.DataFrame({"visits_per_month": [6, 6], "avg_basket": [30, 70]})
print(tree2.predict(two_customers))

# ======================================================================
# How deep should a tree be?
# ======================================================================

X_train, X_test, y_train, y_test = train_test_split(X2, y2, test_size=0.25, random_state=42)

for depth in [1, 2, 3, 5, 8, 12, 20]:
    deep_tree = DecisionTreeRegressor(max_depth=depth, random_state=42)
    deep_tree.fit(X_train, y_train)
    leaves = deep_tree.get_n_leaves()
    train_error = mean_absolute_error(y_train, deep_tree.predict(X_train))
    test_error = mean_absolute_error(y_test, deep_tree.predict(X_test))
    print(f"depth {depth:2}  leaves {leaves:3}  training ${train_error:3.0f}  test ${test_error:3.0f}")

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
