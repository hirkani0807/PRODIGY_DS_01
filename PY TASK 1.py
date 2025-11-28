# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load dataset
# (Make sure you've uploaded the file using: from google.colab import files; files.upload())
data = pd.read_csv("TASK 1 DATA.csv", skiprows=4)

# Step 3: View first few rows
print("Dataset Loaded Successfully!")
print(data.head())

# Step 4: Identify latest year column
latest_year = data.columns[-2]   # Last column might be blank, so use -2
print(f"\nLatest Year Found in Data: {latest_year}")

# Step 5: Pick top 10 countries by population
top_countries = data[['Country Name', latest_year]].sort_values(by=latest_year, ascending=False).head(10)

# Step 6: Bar Chart - Top 10 Populated Countries
plt.figure(figsize=(10,6))
sns.barplot(x='Country Name', y=latest_year, data=top_countries, palette='mako')
plt.title(f'Top 10 Populated Countries in {latest_year}', fontsize=14)
plt.xlabel("Country", fontsize=12)
plt.ylabel("Population", fontsize=12)
plt.xticks(rotation=45)
plt.show()

# Step 7: Histogram - Population Distribution
plt.figure(figsize=(8,5))
sns.histplot(data[latest_year].dropna(), bins=20, kde=True, color='skyblue')
plt.title(f'Distribution of Population in {latest_year}', fontsize=14)
plt.xlabel("Population")
plt.ylabel("Frequency")
plt.show()
