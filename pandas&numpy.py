import pandas as pd

# Enter your Excel file path
file_path = r"D:\Data Science PYthon\Assignment.xlsx"

# Read Excel file
df = pd.read_excel(file_path)

# Display the complete dataset
print(df)

# Display the first 5 rows
print(df.head())

# Display dataset information
print(df.info())