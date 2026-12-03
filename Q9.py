import pandas as pd

# 1. Create a dictionary containing student data
data = {
    "Name": ["Amina", "Maya", "Lina", "Nora", "Sara"],
    "Quiz": [18, 12, 16, 9, 15],
    "Midterm": [25, 19, 28, 15, 22],
    "Final": [45, 31, 40, 25, 38]
}

# 2. Create a DataFrame
df = pd.DataFrame(data)

# 3. Calculate total marks
df["Total"] = df["Quiz"] + df["Midterm"] + df["Final"]

# 4. Calculate average marks
df["Average"] = df["Total"] / 3

# 5. Create Pass/Fail status
df["Status"] = df["Total"].apply(
    lambda x: "Pass" if x >= 50 else "Fail"
)

# 6. Display the complete DataFrame
print("Complete Student Data:")
print(df)

# 7. Display students who passed
passed_students = df[df["Status"] == "Pass"]

print("\nStudents Who Passed:")
print(passed_students)

# 8. Sort students by Total in descending order
sorted_students = df.sort_values(
    by="Total",
    ascending=False
)

print("\nStudents Sorted by Total Marks:")
print(sorted_students)

# 9. Export DataFrame to Excel
df.to_excel("student_results.xlsx", index=False)

print("\nExcel file exported successfully!")