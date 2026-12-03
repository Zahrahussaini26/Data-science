import numpy as np

# Create a NumPy array
marks = np.array([72, 85, 49, 90, 67, 55, 38, 76, 81, 60, 45, 88])

# 1. Display array properties
print("Array:", marks)
print("Number of dimensions:", marks.ndim)
print("Shape:", marks.shape)
print("Data type:", marks.dtype)

# 2. Calculate statistical values
print("Mean:", np.mean(marks))
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))
print("Standard deviation:", np.std(marks))

# 3. Find marks greater than or equal to 60
passed_marks = marks[marks >= 60]
print("Marks >= 60:", passed_marks)

# 4. Count marks below 50
count_below_50 = np.sum(marks < 50)
print("Number of marks below 50:", count_below_50)

# 5. Reshape the array into 3 rows and 4 columns
reshaped_marks = marks.reshape(3, 4)
print("Reshaped array:")
print(reshaped_marks)

# 6. Calculate the sum of each row
row_sums = np.sum(reshaped_marks, axis=1)
print("Sum of each row:", row_sums)