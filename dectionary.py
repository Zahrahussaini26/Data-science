prices = {
    "apple": 50,
    "banana": 30,
    "milk": 80,
    "bread": 60
}

item = input("Enter the item you want to check: ")

if item in prices:
    print(f"The price of {item} is {prices[item]}")
else:
    price = int(input(f"{item} is not in the dictionary. Enter its price: "))
    prices[item] = price
    print(f"{item} has been added with a price of {price}.")
    print("Updated dictionary:")
    print(prices)