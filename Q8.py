import numpy as np

# Create a 2D sales array
sales = np.array([
    [120, 150, 135, 170],
    [80, 95, 110, 105],
    [200, 180, 220, 240]
])

# 1. Calculate total sales for each product
product_totals = np.sum(sales, axis=1)
print("Total sales for each product:", product_totals)

# 2. Calculate total sales for each month
month_totals = np.sum(sales, axis=0)
print("Total sales for each month:", month_totals)

# 3. Find the product with the highest total sales
highest_product = np.argmax(product_totals)
print("Product with highest sales: Product", highest_product + 1)

# 4. Find the month with the lowest total sales
lowest_month = np.argmin(month_totals)
print("Month with lowest sales: Month", lowest_month + 1)

# 5. Create a copy of the original array
modified_sales = sales.copy()

# 6. Replace values below 100 with 0
modified_sales[modified_sales < 100] = 0

# 7. Display original and modified arrays
print("\nOriginal Sales Array:")
print(sales)

print("\nModified Sales Array:")
print(modified_sales)