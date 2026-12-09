# Independent project: advertising and sales
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/15-independent-project.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd
import matplotlib.pyplot as plt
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
# The data
# ======================================================================

marketing = pd.read_csv(DATA_URL + "marketing.csv")
print(marketing.head())

# ======================================================================
# How to work
# ======================================================================

# ======================================================================
# Step 1: inspect the data
# ======================================================================

# Write your code here

# ======================================================================
# Step 2: explore the data
# ======================================================================

# Write your code here

# ======================================================================
# Step 3: clean the data
# ======================================================================

# Write your code here

# ======================================================================
# Step 4: turn text into numbers
# ======================================================================

# Write your code here

# ======================================================================
# Step 5: choose X and y
# ======================================================================

# Write your code here

# ======================================================================
# Step 6: split the data
# ======================================================================

# Write your code here

# ======================================================================
# Step 7: train three models
# ======================================================================

# Write your code here

# ======================================================================
# Step 8: measure and compare
# ======================================================================

# Write your code here

# ======================================================================
# Step 9: which advertising matters?
# ======================================================================

# Write your code here

# ======================================================================
# Step 10: write the interpretation
# ======================================================================

# ======================================================================
# Summary
# ======================================================================

# ======================================================================
# Reflection questions
# ======================================================================

# ----- Question 1 (Easy) -----

# Write your answer here

# ----- Question 2 (Medium) -----

# Write your answer here

# ----- Question 3 (Hard) -----

# Write your answer here

# ======================================================================
# A model solution
# ======================================================================
