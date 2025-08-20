
menu = ["bread", "cupcake", "sandwich", "cake"]

stock = {
    "bread": 10,
    "cupcake": 5,
    "sandwich": 8,
    "cake": 3}

price = {
    "bread": 10.5,
    "cupcake": 60,
    "sandwich": 100,
    "cake": 200}

total_stock = 0

for item in menu:
    item_value = stock[item] * price[item]
    total_stock += item_value

print("Total stock worth in the café: $", total_stock)