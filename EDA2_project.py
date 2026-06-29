from sqlalchemy import true
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Understanding Dataset")

file_name = "sales_data.csv"

if not os.path.exists(file_name):
    print(f"Error: {file_name} is not found")
    exit()

# Load Dataset
df = pd.read_csv(file_name)

print("Successfully Loaded\n")

print("First 5 Records")
print(df.head())

print("\nLast 5 Records")
print(df.tail())

print("\nDataset Information")
print(df.info())

print("\nStatistical Summary")
print(df.describe())

# -------------------------------
# Handling Missing Values
# -------------------------------

# Fill missing Age with Median
median_age = df["Age"].median()
df["Age"] = df["Age"].fillna(median_age)
print("\nMedian Age:", median_age)

# Fill missing Spending with Mean
mean_spending = df["Spending"].mean()
df["Spending"] = df["Spending"].fillna(mean_spending)
print("Mean Spending:", mean_spending)

# Fill missing Visits_Per_Month with Median
median_visits = df["Visits_Per_Month"].median()
df["Visits_Per_Month"] = df["Visits_Per_Month"].fillna(median_visits)
print("Median Visits Per Month:", median_visits)

# -------------------------------
# Spending Distribution
# -------------------------------

plt.figure(figsize=(7,4))
df["Spending"].hist(bins=10, color="skyblue", edgecolor="black")

plt.title("Distribution of Spending")
plt.xlabel("Spending Amount")
plt.ylabel("Number of Customers")

plt.savefig("spending_distribution.png")
plt.show()

# -------------------------------
# Age Distribution
# -------------------------------

plt.figure(figsize=(7,4))
df["Age"].hist(bins=10, color="lightgreen", edgecolor="black")

plt.title("Distribution of Age")
plt.xlabel("Age")
plt.ylabel("Number of Customers")

plt.savefig("age_distribution.png")
plt.show()

# -------------------------------
# Correlation Matrix
# -------------------------------

correlation = df.corr(numeric_only=true)

print("\nCorrelation Matrix")
print(correlation)

print("\nPlotting Correlation Heatmap")

plt.figure(figsize=(7,4))
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")

plt.title("Correlation Heatmap")
plt.show()