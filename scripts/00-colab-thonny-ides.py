# Colab, Thonny and other IDEs
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/00-colab-thonny-ides.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

# ======================================================================
# Two ways to run the code
# ======================================================================

# ======================================================================
# Running a chapter in Colab
# ======================================================================

price = 19.99
quantity = 3
print(price * quantity)

# ======================================================================
# The one difference: showing a value
# ======================================================================

total = price * quantity
print(total)

print(total)

# ======================================================================
# Getting Thonny ready
# ======================================================================

# ======================================================================
# Which versions do you have?
# ======================================================================

import sys
import numpy
import pandas
import sklearn
import matplotlib

print("Python:      ", sys.version.split()[0])
print("numpy:       ", numpy.__version__)
print("pandas:      ", pandas.__version__)
print("scikit-learn:", sklearn.__version__)
print("matplotlib:  ", matplotlib.__version__)

# ======================================================================
# Charts in Thonny
# ======================================================================

# ======================================================================
# Reading the book's data
# ======================================================================

import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

customers = pd.read_csv(DATA_URL + "customers.csv")
print(customers.head())

# ======================================================================
# Other editors
# ======================================================================

# ======================================================================
# When something fails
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

# ----- Question 7 (Hard) -----

# Write your answer here
