# Guided project: delivery times
#
# The code of this chapter of the book "What is Machine Learning?", for Thonny or another Python editor.
# The chapter: https://y-rosenthal.github.io/yr-pre-ml/chapters/14-guided-project.html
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
# Step 1: read and inspect the data
# ======================================================================

deliveries = pd.read_csv(DATA_URL + "deliveries.csv")
print(deliveries.head())

print(deliveries.shape)

deliveries.info()

print(deliveries.describe())

# ======================================================================
# Step 2: explore the data
# ======================================================================

print(deliveries["weather"].value_counts())
print(deliveries["time_of_day"].value_counts())

by_weather = deliveries.groupby("weather")["minutes"].mean().round(1)
print(by_weather)

by_time = deliveries.groupby("time_of_day")["minutes"].mean().round(1)
print(by_time.sort_values())

by_weather.plot(kind="bar")
plt.title("Average delivery time by weather")
plt.xlabel("weather")
plt.ylabel("average minutes")
plt.show()

far = deliveries["distance_km"] > 7
print("deliveries over 7 km:", far.sum())
print("over 7 km, average minutes: ", round(deliveries.loc[far, "minutes"].mean(), 1))
print("7 km or less, average minutes:", round(deliveries.loc[~far, "minutes"].mean(), 1))

# ======================================================================
# Step 3: fill the missing values
# ======================================================================

print("rows with a missing value:", deliveries.isna().any(axis=1).sum())

clean = deliveries.copy()
median_years = clean["driver_years"].median()
print("median driver_years:", median_years)
clean["driver_years"] = clean["driver_years"].fillna(median_years)
clean["weather"] = clean["weather"].fillna("Unknown")
print(clean.isna().sum())

# ======================================================================
# Step 4: turn text into numbers
# ======================================================================

clean = pd.get_dummies(clean, columns=["time_of_day", "weather"], dtype=int)
print(list(clean.columns))

print(clean[["weather_Clear", "weather_Rain", "weather_Snow", "weather_Unknown"]].head())

# ======================================================================
# Step 5: choose X and y
# ======================================================================

X = clean.drop(columns="minutes")
y = clean["minutes"]
print(X.shape, y.shape)

# ======================================================================
# Step 6: split, train and measure
# ======================================================================

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
print(X_train.shape, X_test.shape)

linear = LinearRegression()
linear.fit(X_train, y_train)

tree = DecisionTreeRegressor(max_depth=5, random_state=42)
tree.fit(X_train, y_train)

forest = RandomForestRegressor(n_estimators=200, random_state=42)
forest.fit(X_train, y_train)

print("The three models are trained.")

for name, model in [("linear regression", linear), ("decision tree", tree), ("random forest", forest)]:
    predictions = model.predict(X_test)
    error = mean_absolute_error(y_test, predictions)
    print(f"{name:18} MAE: {error:.1f} minutes")

# ======================================================================
# Step 7: what the result means for the business
# ======================================================================

predictions = linear.predict(X_test)
late = y_test > predictions
print("share late:", late.mean())

late_5 = y_test > predictions + 5
print("share late:", late_5.mean())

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

# ----- Question 8 (Challenge) -----

# Write your answer here
