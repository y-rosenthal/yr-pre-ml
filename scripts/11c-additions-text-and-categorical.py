# 12c. Additions: text methods and categorical data
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/11c-additions-text-and-categorical.html
#
# The code cells of the chapter are here in order, with two changes:
#   - the last line of a cell is inside print(), so that you see its value;
#   - code that raises an error on purpose is commented out (it starts with "# ").
# The packages numpy, pandas, scikit-learn and matplotlib must be installed (Tools > Manage packages...).
# A chart opens in a window: close the window, and the program goes on.

import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"

# ======================================================================
# The data
# ======================================================================

stocks = pd.read_csv(DATA_URL + "stocks.csv")
print(stocks.head())

# ======================================================================
# Accessors: one door for each kind of data
# ======================================================================

# ======================================================================
# The methods of each accessor
# ======================================================================

# ======================================================================
# Changing case, and cleaning text
# ======================================================================

print(stocks["exchange"].str.upper().head(3))

print(stocks["sector"].str.title().head(3))

messy = pd.Series([" nasdaq", "nyse ", "NASDAQ", None])
print(messy.str.strip().str.lower())

# ======================================================================
# Searching text
# ======================================================================

mask = stocks["ticker"].str.contains("X", regex=False)
print(stocks.loc[mask, "ticker"].unique())

print(stocks["ticker"].str.startswith("A").sum())
print(stocks["ticker"].str.endswith("U").sum())

# ======================================================================
# Replacing, splitting, measuring, and joining
# ======================================================================

print(stocks["sector"].str.replace("pharm", "pharma").value_counts())

print(stocks["date"].str.split("-").head(3))

print(stocks["date"].str.split("-").str.get(2).head(3))

print((stocks["ticker"].str.len() == 4).sum())

print(stocks["ticker"].str.cat(stocks["exchange"], sep=" on ").head(3))

# ======================================================================
# Categorical data: a fixed list of labels
# ======================================================================

exchange_cat = stocks["exchange"].astype("category")
print(exchange_cat.head(3))

print(exchange_cat.cat.categories)
print(exchange_cat.cat.codes.head())

print(exchange_cat.value_counts())

print(exchange_cat.cat.rename_categories({"nasdaq": "NASDAQ", "nyse": "NYSE"}).head(3))

print(exchange_cat.cat.add_categories(["amex"]).value_counts())

# ======================================================================
# Ordered categories
# ======================================================================

sector_cat = stocks["sector"].astype("category").cat.reorder_categories(
    ["consumer", "pharm", "energy", "tech"], ordered=True)
print(sector_cat.cat.categories)

print((sector_cat > "pharm").sum())

df = stocks[["date", "ticker", "sector"]].copy()
df["sector"] = sector_cat
print(df.sort_values(["sector", "date", "ticker"]).head(5))

# ======================================================================
# Real dates: the .dt accessor
# ======================================================================

dates = pd.to_datetime(stocks["date"])
print(dates.head(3))

print(dates.dt.year.unique())
print(dates.dt.month.unique())
print(dates.dt.day.head(3))
print(dates.dt.day_name().head(3))

# ======================================================================
# Questions
# ======================================================================

# ----- Question 1 (Easy) -----

# Write your answer here

# ----- Question 2 (Easy) -----

# Write your answer here

# ----- Question 3 (Easy) -----

# Write your answer here

# ----- Question 4 (Easy) -----

# Write your answer here

# ----- Question 5 (Easy) -----

# Write your answer here

# ----- Question 6 (Medium) -----

# Write your answer here

# ----- Question 7 (Medium) -----

# Write your answer here

# ----- Question 8 (Medium) -----

# Write your answer here

# ----- Question 9 (Medium) -----

# Write your answer here

# ----- Question 10 (Medium) -----

# Write your answer here

# ----- Question 11 (Hard) -----

# Write your answer here

# ----- Question 12 (Hard) -----

# Write your answer here

# ----- Question 13 (Hard) -----

# Write your answer here

# ----- Question 14 (Challenge) -----

# Write your answer here

# ======================================================================
# Summary
# ======================================================================
