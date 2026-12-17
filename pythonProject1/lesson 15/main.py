
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------
# READ CSV FILE
# ---------------------------------

df = pd.read_csv("data1.csv", skipinitialspace=True)

df.columns = df.columns.str.strip()

# ---------------------------------
# CLEAN TEMPERATURE DATA
# ---------------------------------

df["temperature"] = (
    df["temperature"]
    .astype(str)
    .str.strip()
    .str.replace(r"^\((.*)\)$", r"-\1", regex=True)
    .astype(float)
)

# ---------------------------------
# CREATE DATE
# ---------------------------------

df["date"] = pd.to_datetime(
    df["year"].astype(str) + "/" + df["day"].astype(str),
    format="%Y/%m/%d"
)

df = df.sort_values("date")

# ---------------------------------
# 1. OVERALL AVERAGE
# ---------------------------------

average = df["temperature"].mean()

print("Average temperature:", round(average, 2))

# ---------------------------------
# 2. MONTHLY AVERAGES
# ---------------------------------

monthly = df.groupby(
    df["date"].dt.month
)["temperature"].mean()

print("\nMonthly Average Temperature:")
print(monthly.round(2))

monthly.plot(
    kind="bar",
    xlabel="Month",
    ylabel="Average Temperature (°C)",
    title="Monthly Average Temperature"
)

plt.tight_layout()
plt.show()

# ---------------------------------
# 3. HOTTEST AND COLDEST DAYS
# ---------------------------------

hottest = df.loc[df["temperature"].idxmax()]

coldest = df.loc[df["temperature"].idxmin()]

print("\nHottest Day:")
print(hottest)

print("\nColdest Day:")
print(coldest)

# ---------------------------------
# 4. LINE GRAPH
# ---------------------------------

df.plot(
    x="date",
    y="temperature",
    kind="line",
    legend=False,
    title="Temperature Over Time",
    ylabel="Temperature (°C)"
)

plt.tight_layout()
plt.show()

# ---------------------------------
# 5. SEASONAL AVERAGES
# ---------------------------------

def season(month):

    if month in (12, 1, 2):
        return "Winter"

    elif month in (3, 4, 5):
        return "Spring"

    elif month in (6, 7, 8):
        return "Summer"

    else:
        return "Autumn"


df["season"] = df["date"].dt.month.map(season)

seasonal = df.groupby("season")["temperature"].mean()

print("\nSeasonal Average Temperature:")
print(seasonal.round(2))

# ---------------------------------
# END
# ---------------------------------

print("\nData Analysis Completed Successfully!")
