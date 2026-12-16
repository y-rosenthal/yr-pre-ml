# What does a model learn?
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/02-what-a-model-learns.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

customers = pd.read_csv(DATA_URL + "customers.csv")
print(customers[["visits_per_month", "annual_spend"]].head())

# ======================================================================
# A model is a rule with numbers in it
# ======================================================================

# ======================================================================
# A first guess
# ======================================================================

guess = 0 + 700 * customers["visits_per_month"]
print(guess.head())

errors = customers["annual_spend"] - guess
print(errors.head())

# ======================================================================
# One number for how good a rule is
# ======================================================================

print((errors ** 2).mean())

def average_squared_error(a, b):
    prediction = a + b * customers["visits_per_month"]
    errors = customers["annual_spend"] - prediction
    return (errors ** 2).mean()


print(average_squared_error(0, 700))

# ======================================================================
# Searching for better numbers
# ======================================================================

for b in [500, 600, 700, 800, 900]:
    print(b, round(average_squared_error(0, b)))

# ======================================================================
# What fit does
# ======================================================================

X = customers[["visits_per_month"]]
y = customers["annual_spend"]

model = LinearRegression()
model.fit(X, y)

print("a =", model.intercept_)
print("b =", model.coef_[0])

print(average_squared_error(model.intercept_, model.coef_[0]))

# ======================================================================
# A picture of the rule
# ======================================================================

line_x = pd.Series([0, 12])
line_y = model.intercept_ + model.coef_[0] * line_x

plt.scatter(customers["visits_per_month"], customers["annual_spend"], s=10)
plt.plot(line_x, line_y, color="red")
plt.xlabel("visits per month")
plt.ylabel("annual spend ($)")
plt.title("A straight-line model of spending")
plt.show()

# ======================================================================
# Other models learn other numbers
# ======================================================================

# ======================================================================
# The point, again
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

# ----- Question 3 (Medium) -----

# Write your answer here

# ----- Question 4 (Medium) -----

# Write your answer here

# ----- Question 5 (Medium) -----

# Write your answer here

# ----- Question 6 (Hard) -----

# Write your answer here

# ----- Question 7 (Challenge) -----

# Write your answer here
