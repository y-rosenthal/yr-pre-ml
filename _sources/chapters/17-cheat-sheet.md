# Cheat sheet

<a href="https://y-rosenthal.github.io/yr-pre-ml/pdf/cheat-sheet.pdf" download>Download the cheat sheet as a PDF</a> (to print it, or to keep it on your computer)

The NumPy and pandas forms that this book teaches, in one place. Each table gives the forms of one chapter, with
the chapter's number and title, and what each form means in one line. In the tables, `a` stands for a NumPy array,
`s` for a pandas Series, `df` for a DataFrame, `mask` for a Boolean mask and `totals` for a grouped result, such as
`sales.groupby("store")["revenue"].sum()`. `rename`, `drop`, `dropna`, `fillna`, `reset_index`, `sort_values` and
`get_dummies` return a new table (or a new column): assign the result. The examples use the book's data files (see
the appendix [*The datasets*](https://y-rosenthal.github.io/yr-pre-ml/chapters/18-datasets.html)). When something fails, see the appendix [*Common errors and how to fix them*](https://y-rosenthal.github.io/yr-pre-ml/chapters/16-common-errors.html).
For the meaning of a word, see the appendix [*Glossary*](https://y-rosenthal.github.io/yr-pre-ml/chapters/20-glossary.html).

> **In Thonny:** a notebook shows the value of the last line of a cell; a script shows only what you print. Write
> `print(df.head())` where Colab needs only `df.head()`. In Thonny's Shell, after `>>>`, you do not need `print()`.
> An array looks different with `print()`: `[1 2 3]`, not `array([1, 2, 3])`. This is the same in Colab. The
> chapter [*Colab, Thonny and other IDEs*](https://y-rosenthal.github.io/yr-pre-ml/chapters/00-colab-thonny-ides.html) explains why a script and the Shell differ.

## NumPy: creating arrays

Chapter 4, [*From lists to NumPy arrays*](https://y-rosenthal.github.io/yr-pre-ml/chapters/03-lists-and-arrays.html).

| Form | Meaning |
|---|---|
| `import numpy as np` | Load NumPy, with the short name `np` |
| `np.array([19.99, 5.49, 3.00])` | An array from a list; it holds values of one type |
| `np.arange(5)`, `np.arange(1, 13)` | The whole numbers from the start up to the stop, **without** the stop |
| `type(a)`, `len(a)`, `a.size` | The type of the object; the number of values |
| `a.dtype` | The type of the values: `int64`, `float64`, `bool`, ... |
| `a.tolist()` | The values as a Python list |
| `prices * 1.08` | Each value times 1.08 (no loop) |
| `a + b`, `a * 2` | Add element by element; double each value (for lists: join; repeat) |

## NumPy: indexing, slicing and arithmetic

Chapter 5, [*Indexing, slicing and arithmetic*](https://y-rosenthal.github.io/yr-pre-ml/chapters/04-indexing-and-arithmetic.html).

| Form | Meaning |
|---|---|
| `a[0]`, `a[-1]` | The first value; the last value |
| `a[1:4]`, `a[:3]`, `a[::2]` | Positions 1 to 3 (the end is not included); the first 3; every second value |
| `a[0] = 25` | Change a value (a float put into an int array is cut) |
| `part = a[1:4].copy()` | A slice is a view of the original; `.copy()` makes it separate |
| `units * prices` | Element by element, for two arrays of the same length |
| `np.round(a, 2)`, `np.sqrt(a)`, `np.abs(a)` | Round to 2 decimals; square root; absolute value, for each value |

## NumPy: masks and summaries

Chapter 6, [*Comparisons and Boolean masks*](https://y-rosenthal.github.io/yr-pre-ml/chapters/05-boolean-masks.html).

| Form | Meaning |
|---|---|
| `prices > 50` | A mask: an array of `True`/`False` (dtype `bool`) |
| `prices[prices > 50]` | The values where the mask is `True` |
| `(a > 1) & (a < 5)`, `(a < 1) \| (a > 5)`, `~mask` | And, or, not; the parentheses are needed (not `and`, `or`, `not`) |
| `a.sum()`, `a.mean()`, `a.min()`, `a.max()`, `np.median(a)` | The total, average, smallest, largest and middle value |
| `a.argmax()` | The position of the largest value |
| `mask.sum()`, `mask.mean()` | How many values are `True`; the share that is `True` |

## NumPy: two-dimensional arrays

Chapter 7, [*Two-dimensional arrays*](https://y-rosenthal.github.io/yr-pre-ml/chapters/06-two-dimensional-arrays.html).

| Form | Meaning |
|---|---|
| `np.array([[5, 7, 6], [3, 4, 8]])` | A table of numbers: a list of rows |
| `a.shape`, `a.ndim` | (rows, columns); the number of dimensions |
| `a[1, 2]` | The value in row 1, column 2 |
| `a[1]` or `a[1, :]`; `a[:, 2]` | A whole row; a whole column |
| `a[0:2, 1:4]` | Rows 0 and 1, columns 1 to 3 |
| `a.sum(axis=0)` | One result for each column ("down the rows") |
| `a.sum(axis=1)` | One result for each row; `mean` and `max` take `axis` too |
| `df.to_numpy()` | The NumPy array inside a DataFrame or Series |

## pandas: Series and DataFrames

Chapter 8, [*Series and DataFrames*](https://y-rosenthal.github.io/yr-pre-ml/chapters/07-series-and-dataframes.html).

| Form | Meaning |
|---|---|
| `import pandas as pd` | Load pandas, with the short name `pd` |
| `pd.Series([120, 95], index=["S1", "S2"], name="sales")` | One column of values with labels (the index) |
| `s.to_numpy()` (`s.values` in older code), `s.index` | The values as an array; the labels |
| `s["S2"]` | The value with the label `S2` |
| `pd.DataFrame({"city": [...], "sales": [...]})` | A table from a dictionary of lists, one list for each column |
| `df["sales"]` | One column, as a Series |
| `df[["city", "sales"]]` | Several columns, as a DataFrame (double brackets) |
| `df.columns`, `df.index`, `df.shape`, `len(df)` | The column names; the row labels; (rows, columns); the number of rows |
| `df.dtypes` | The type of each column (text is `object`, or `str` in pandas 3) |

## pandas: reading and describing data

Chapter 9, [*Reading and describing data*](https://y-rosenthal.github.io/yr-pre-ml/chapters/08-reading-and-describing-data.html).

| Form | Meaning |
|---|---|
| `DATA_URL = "https://raw.githubusercontent.com/y-rosenthal/yr-pre-ml/main/data/"` | The address of the book's data folder (it opens nothing by itself: add a file name) |
| `sales = pd.read_csv(DATA_URL + "sales.csv")` | Read a CSV file into a DataFrame |
| `df.to_csv("cleaned.csv", index=False)` | Write a DataFrame to a CSV file; `index=False` leaves the row labels out |
| `df.head()`, `df.head(10)`, `df.tail()` | The first 5 rows; the first 10; the last 5 |
| `df.info()` | Rows, columns, non-null counts and dtypes (it prints itself) |
| `df.describe()` | Count, mean, std, min, quartiles and max of the number columns |
| `df["region"].unique()`, `df["region"].nunique()` | The different values of a column; how many there are |

## pandas: missing values

Chapter 9b, [*Additions: missing values — NaN, NaT, and friends*](https://y-rosenthal.github.io/yr-pre-ml/chapters/08b-additions-missing-values.html).

| Form | Meaning |
|---|---|
| `s.isna()`, `s.notna()` | `True` where a value is missing; `True` where a value is present. They find every kind of missing value |
| `df.isna().sum()`, `df.notna().sum()` | The number of missing values in each column; the number of present values |
| `s == np.nan` | Never finds a missing value: the answer is always `False`. Use `s.isna()` |
| `np.nan`, `None`, `pd.NaT`, `pd.NA` | The missing value of a number column (`NaN`); Python's "nothing"; of a date column (`NaT`); of the nullable dtypes (`<NA>`) |
| `s.astype("Int64")` | Whole numbers that can have missing values (capital `I`); without it, the column is `float64` |
| `pd.Series([True, None], dtype="boolean")` | `True`/`False` values that can have missing values |
| `df.convert_dtypes()` | Change columns to the nullable dtypes that fit them; missing values then print as `<NA>` (dates keep `NaT`, categorical columns keep `NaN`) |
| `s.mean()`, `s.sum()` | They skip the missing values (but `s + 1` keeps them missing) |
| `""`, `"NA"` (typed in the code), `np.inf` | **Not** missing: empty text, ordinary text, infinity. `read_csv` reads `NA` and an empty field in a file as missing |

## pandas: selecting with loc and iloc

Chapter 10, [*Selecting with loc and iloc*](https://y-rosenthal.github.io/yr-pre-ml/chapters/09-loc-and-iloc.html).

| Form | Meaning |
|---|---|
| `df = df.set_index("store")` | Use a column as the row labels |
| `df.loc["S3", "employees"] = 25` | Change one value |

The forms that select rows and columns, side by side. All the forms on one line give the same result, for the table
`stores` of the chapter (the columns are `city`, `region`, `employees` and `sales`, and the rows are `S1` to `S5`):

| What you want | By label: `.loc` | By position: `.iloc` | Plain `df[...]` |
|---|---|---|---|
| One row | `df.loc["S3"]` | `df.iloc[2]` | — |
| Several rows | `df.loc[["S1", "S3"]]` | `df.iloc[[0, 2]]` | — |
| A range of rows | `df.loc["S1":"S3"]` | `df.iloc[0:3]` | `df[0:3]` (by position) |
| The rows that match a condition | `df.loc[df["sales"] > 50000]` | `df.iloc[(df["sales"] > 50000).to_numpy()]` | `df[df["sales"] > 50000]` |
| One column | `df.loc[:, "city"]` | `df.iloc[:, 0]` | `df["city"]` |
| Several columns | `df.loc[:, ["city", "employees"]]` | `df.iloc[:, [0, 2]]` | `df[["city", "employees"]]` |
| A range of columns | `df.loc[:, "city":"employees"]` | `df.iloc[:, 0:3]` | — |
| One value | `df.loc["S3", "employees"]` | `df.iloc[2, 2]` | — |
| Some rows **and** some columns | `df.loc[["S1", "S3"], ["city", "employees"]]` | `df.iloc[[0, 2], [0, 2]]` | — |

- `:` alone means **all** the rows or all the columns. A dash means that there is no such form.
- `.loc["S1":"S3"]` **includes** `S3`. `.iloc[0:3]` stops **before** position 3.
- `df["city"]` is a Series; `df[["city"]]` is a DataFrame with one column. `df.loc["S3"]` is a Series;
  `df.loc[["S3"]]` is a DataFrame with one row.
- `df.at["S3", "employees"]` and `df.iat[2, 2]` also select one value, by label and by position.

## pandas: filtering rows

Chapter 11, [*Filtering rows*](https://y-rosenthal.github.io/yr-pre-ml/chapters/10-filtering-rows.html).

| Form | Meaning |
|---|---|
| `sales["units"] > 10` | A Boolean Series: a mask with one `True`/`False` for each row |
| `sales[sales["units"] > 10]` | The rows where the mask is `True` |
| `mask.sum()`, `len(sales[mask])` | How many rows match |
| `(sales["units"] > 10) & (sales["region"] == "North")` | Both conditions; `\|` for either, `~` for not |
| `sales["store"].isin(["S1", "S2"])` | `True` where the value is one of the list |
| `sales.loc[mask, ["date", "store", "units"]]` | The matching rows, and only these columns |
| `sales2 = sales.copy()` | A separate copy to change |
| `sales2.loc[mask, "discount"] = 0.5` | Change a column in the matching rows (never `sales2[mask]["discount"] = 0.5`) |

## pandas: new columns and sorting

Chapter 12, [*New columns and sorting*](https://y-rosenthal.github.io/yr-pre-ml/chapters/11-new-columns-and-sorting.html).

| Form | Meaning |
|---|---|
| `sales["revenue"] = sales["units"] * sales["price"] * (1 - sales["discount"])` | A new column from other columns |
| `sales["revenue"] = sales["revenue"].round(2)` | Round each value to 2 decimals |
| `sales["month"] = sales["date"].str[:7]` | The first 7 characters of each text value |
| `sales["size"] = "small"`, then `sales.loc[sales["units"] >= 8, "size"] = "large"` | A column from a condition |
| `df = df.rename(columns={"units": "quantity"})` | Rename columns |
| `df = df.drop(columns=["discount"])` | Remove columns |
| `sales.sort_values("revenue", ascending=False)` | Sort the rows, the largest first |
| `sales.sort_values(["store", "revenue"])` | Sort by store, then by revenue within each store |
| `sales.sort_values("revenue", ascending=False).head()` | The top 5 |
| `df = df.reset_index(drop=True)` | Number the rows 0, 1, 2, ... again |
| `sales.nlargest(5, "revenue")` | The 5 rows with the largest revenue |

## pandas: text, categories and dates

Chapter 12c, [*Additions: text methods and categorical data*](https://y-rosenthal.github.io/yr-pre-ml/chapters/11c-additions-text-and-categorical.html). The chapter has a table with an example of each form.

| Form | Meaning |
|---|---|
| `s.str[:7]` | A slice of each text value |
| `s.str.upper()`, `s.str.lower()`, `s.str.title()` | Capitals; lower case; a capital at the start of each word |
| `s.str.strip()` | Remove the spaces at both ends |
| `s.str.contains("X", regex=False)` | A mask: is this text anywhere in the value? Always write `regex=False` |
| `s.str.startswith("A")`, `s.str.endswith("U")` | A mask: does the value start, or end, with this text? |
| `s.str.replace("-", "/")` | Put one piece of text in place of another |
| `s.str.split("-")`, `s.str.split("-").str.get(0)` | Cut each value into a list of pieces; the first piece of each list |
| `s.str.len()`, `s.str.cat(other, sep=" ")` | The number of characters; join two text columns, row by row |
| `s = s.astype("category")` | Make a categorical column: a fixed list of labels |
| `s.cat.categories`, `s.cat.codes` | The list of labels; the position of each row's label in the list (no parentheses) |
| `s.cat.rename_categories({"nyse": "NYSE"})`, `s.cat.add_categories(["amex"])` | Change the spelling of labels; add labels to the list |
| `s.cat.reorder_categories([...], ordered=True)` | Put the labels in an order, for `<`, `>` and sorting |
| `dates = pd.to_datetime(s)` | Turn date text into real dates |
| `dates.dt.year`, `dates.dt.month`, `dates.dt.day` | The parts of each date, as numbers (no parentheses) |
| `dates.dt.day_name()`, `dates.dt.month_name()` | The name of the weekday; the name of the month |

## pandas: grouping and charts

Chapter 13, [*Grouping and summarizing*](https://y-rosenthal.github.io/yr-pre-ml/chapters/12-grouping-and-summarizing.html).

| Form | Meaning |
|---|---|
| `sales["store"].value_counts()` | How many rows have each value |
| `sales["store"].value_counts(normalize=True)` | The share of rows with each value |
| `sales.groupby("store")["revenue"].sum()` | The total revenue of each store; also `.mean()`, `.count()` |
| `sales.groupby("store").size()` | The number of rows in each group |
| `totals.sort_values(ascending=False)` | Sort a grouped result |
| `sales.groupby(["region", "category"])["revenue"].sum()` | One result for each pair of values |
| `sales.groupby("store")["revenue"].agg(["sum", "mean", "count"])` | Several summaries at once |
| `totals.reset_index()` | A grouped result back as a DataFrame |
| `import matplotlib.pyplot as plt` | Load matplotlib, for charts |
| `totals.plot(kind="bar")` | A bar chart of a Series |
| `monthly.plot(kind="line", marker="o")` | A line chart, with a dot for each value (`monthly` is the revenue of each month) |
| `plt.title("...")`, `plt.xlabel("...")`, `plt.ylabel("...")`, `plt.show()` | A title and axis labels; show the chart (always last) |

## pandas: preparing data for machine learning

Chapter 14, [*Preparing data for machine learning*](https://y-rosenthal.github.io/yr-pre-ml/chapters/13-preparing-data-for-ml.html).

| Form | Meaning |
|---|---|
| `df.isna().sum()` | The number of missing values in each column |
| `df[df.isna().any(axis=1)]` | The rows with at least one missing value |
| `df = df.dropna()`, `df = df.dropna(subset=["age"])` | Drop the rows with a missing value (anywhere; in `age`) |
| `df["age"] = df["age"].fillna(df["age"].median())` | Fill the missing numbers with the median |
| `df["city"] = df["city"].fillna("Unknown")` | Fill the missing text with `"Unknown"` |
| `df = pd.get_dummies(df, columns=["region"], dtype=int)` | One 0/1 column for each value of a text column |
| `X = df.drop(columns="annual_spend")` | The predictors: every column but the target |
| `y = df["annual_spend"]` | The target: one column |
| `X.isna().sum().sum() == 0` | `True` when `X` has no missing value |
| `X.dtypes`, `X.shape`, `y.shape` | All number columns? The same number of rows in `X` and `y`? |
| `X.to_numpy()` | The 2-D NumPy array inside `X` (as in chapter 7) |

## The model code

Chapter 1, [*A first machine-learning example*](https://y-rosenthal.github.io/yr-pre-ml/chapters/01-first-ml-example.html), and the projects of chapters 15 and 16. `X` and `y` must be ready:
numbers only, no missing values.

```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

models = [("linear regression", LinearRegression()),
          ("decision tree", DecisionTreeRegressor(max_depth=5, random_state=42)),
          ("random forest", RandomForestRegressor(n_estimators=200, random_state=42))]
for name, model in models:
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(name, mean_absolute_error(y_test, predictions))
```

| Form | Meaning |
|---|---|
| `train_test_split(X, y, test_size=0.25, random_state=42)` | 75% of the rows to learn from, 25% to test on, the same split each time |
| `model.fit(X_train, y_train)` | The model learns from the training set |
| `model.predict(X_test)` | One prediction for each test row |
| `mean_absolute_error(y_test, predictions)` | The MAE: the average size of the errors, in the units of the target |
| `DecisionTreeRegressor(max_depth=5, random_state=42)` | A decision tree with at most 5 levels of questions (chapter 3, [*Inside a decision tree*](https://y-rosenthal.github.io/yr-pre-ml/chapters/02b-decision-tree.html)) |
| `plot_tree(tree, feature_names=X.columns)`, then `plt.show()` | Draw a tree: yes goes left, and each leaf shows its prediction (`from sklearn.tree import plot_tree`) |
| `print(export_text(tree, feature_names=X.columns))` | The same tree as text (`from sklearn.tree import export_text`) |
| `model.intercept_`, `model.coef_` | The `a` and the `b` values that `LinearRegression` learned (chapter 2, [*What does a model learn?*](https://y-rosenthal.github.io/yr-pre-ml/chapters/02-what-a-model-learns.html)) |

<!-- Meta Muse -->
