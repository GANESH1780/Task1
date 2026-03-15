# Task 1 - Data Immersion & Wrangling

import pandas as pd

# Step 1: Load Dataset
data = pd.read_csv("dataset.csv")

# Step 2: Data Familiarization
print("First 5 rows of dataset:")
print(data.head())

print("\nDataset Information:")
print(data.info())

print("\nStatistical Summary:")
print(data.describe())

# Step 3: Check Missing Values
print("\nMissing Values:")
print(data.isnull().sum())

# Step 4: Remove Duplicate Records
data = data.drop_duplicates()

# Step 5: Fill Missing Values
data = data.fillna(method='ffill')

# Step 6: Standardize Column Names
data.columns = data.columns.str.strip().str.lower().str.replace(" ", "_")

# Step 7: Example Transformation (if Date_of_Birth column exists)
if 'date_of_birth' in data.columns:
    data['date_of_birth'] = pd.to_datetime(data['date_of_birth'])
    data['customer_age'] = 2026 - data['date_of_birth'].dt.year

# Step 8: Detect Outliers (Example using IQR)
numeric_cols = data.select_dtypes(include=['int64','float64']).columns

for col in numeric_cols:
    Q1 = data[col].quantile(0.25)
    Q3 = data[col].quantile(0.75)
    IQR = Q3 - Q1
    data = data[(data[col] >= (Q1 - 1.5 * IQR)) & (data[col] <= (Q3 + 1.5 * IQR))]

# Step 9: Save Cleaned Dataset
data.to_csv("cleaned_dataset.csv", index=False)

print("\nData cleaning completed!")
print("Cleaned dataset saved as cleaned_dataset.csv")