from sqlalchemy import true
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Understanding dataset")

file_name = "sales_data.csv"

if not os.path.exists(file_name):
    print(f"Error: {file_name} is not found")
    exit()

df = pd.read_csv(file_name)

print("Successfully loaded")
print(df.head())
print(df.tail())
print(df.describe())

# Fill missing values
median_age = df["Age"].median()
df["Age"] = df["Age"].fillna(median_age)

print("Median Age:", median_age)

mean_spending = df["Spending"].mean()
df["Spending"] = df["Spending"].fillna(mean_spending)

print("Mean Spending:", mean_spending)

plt.figure(figsize=(7,4))
df["Spending"].hist(bins=10, color="skyblue", edgecolor="black")
plt.title("Distribution of Spending")
plt.xlabel("Spending Amount")
plt.ylabel("Number of Customers")

plt.savefig("spending_distribution.png")
plt.show()

#Correlation Matrix

correlation = df.corr(numeric_only=true)
print(correlation)

print("Plotting Correlation Heatmap")
plt.figure(figsize=(7,4))
sns.heatmap(correlation,annot=True,cmap='coolwarm',fmt=".2f")
plt.title("correlation Heatmap")
plt.show()
