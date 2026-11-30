
import pandas as pd
from pathlib import Path

# File paths
folder = Path(__file__).parent
input_file = folder.parent / "work" / "india-air-quality" / "city_day.csv"
output_file = folder / "india_air_quality_cleaned.csv"

# Read dataset
df = pd.read_csv(input_file)

print("Original rows:", len(df))

# Remove duplicates
df = df.drop_duplicates()

# Clean city names
df["City"] = df["City"].str.strip()

# Convert date
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Pollutant columns
pollutants = [
    "PM2.5", "PM10", "NO", "NO2", "NOx", "NH3",
    "CO", "SO2", "O3", "Benzene", "Toluene", "Xylene",
    "AQI"
]

# Convert values into numbers and remove negatives
for col in pollutants:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df.loc[df[col] < 0, col] = None

# Remove rows with missing city, date or AQI
df = df.dropna(subset=["City", "Date", "AQI"])

# Categorize AQI
def get_category(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderate"
    elif aqi <= 300:
        return "Poor"
    elif aqi <= 400:
        return "Very Poor"
    else:
        return "Severe"

df["AQI_Category"] = df["AQI"].apply(get_category)

# Extract date information
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month_name()
df["Month_Number"] = df["Date"].dt.month
df["Quarter"] = "Q" + df["Date"].dt.quarter.astype(str)

# Add season
def get_season(month):
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Summer"
    elif month in [6, 7, 8, 9]:
        return "Monsoon"
    else:
        return "Post-Monsoon"

df["Season"] = df["Month_Number"].apply(get_season)

# Sort data
df = df.sort_values(["City", "Date"])

# Save cleaned dataset
df.to_csv(output_file, index=False)

# Display results
print("Cleaned rows:", len(df))
print("Total cities:", df["City"].nunique())
print("Average AQI:", round(df["AQI"].mean(), 2))
print("File saved:", output_file.name)
