import pandas as pd

# 1. Read the Excel file
df = pd.read_excel("employee_data.xlsx")

# 2. Display the first 5 rows
print("First 5 rows:")
print(df.head())

# 3. Count missing values in each column
print("\nMissing values:")
print(df.isnull().sum())

# 4. Fill missing Department values
df["Department"] = df["Department"].fillna("Unknown")

# 5. Fill missing numerical values with their column means
df["Age"] = df["Age"].fillna(df["Age"].mean())

df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

df["Experience"] = df["Experience"].fillna(
    df["Experience"].mean()
)

# 6. Create Salary_Level column
def salary_level(salary):
    if salary >= 60000:
        return "High"
    elif salary >= 40000:
        return "Medium"
    else:
        return "Low"

df["Salary_Level"] = df["Salary"].apply(salary_level)

# 7. Remove duplicate rows
df = df.drop_duplicates()

# 8. Display cleaned data
print("\nCleaned Employee Data:")
print(df)

# 9. Export cleaned data to Excel
df.to_excel("cleaned_employee_data.xlsx", index=False)

print("\nCleaned file exported successfully!")