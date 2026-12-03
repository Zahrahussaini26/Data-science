products = {
    "rice": 75,
    "milk": 90,
    "bread": 55,
    "egg": 15,
    "apple": 180,
    "oil": 190,
    "sugar": 130,
    "salt": 45,
    "soap": 60,
    "tea": 220
}

# Display available products
print("Available Products:")

for product, price in products.items():
    print(product, ":", price)

# Create an empty dictionary for orders
orders = {}

# Take product and quantity from the user
while True:
    product = input("\nEnter product name (or done): ").lower()

    if product == "done":
        break

    if product not in products:
        print("Product not available")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Invalid quantity")
        continue

    orders[product] = orders.get(product, 0) + quantity

# Generate the bill
print("\n========== GROCERY BILL ==========")

grand_total = 0

for product, quantity in orders.items():
    price = products[product]
    total = price * quantity
    grand_total += total

    print("Product:", product)
    print("Unit Price:", price)
    print("Quantity:", quantity)
    print("Item Total:", total)
    print("------------------------")

print("Grand Total:", grand_total)