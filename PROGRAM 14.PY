cart = {}

while True:
    item = input("Enter item name (or 'done' to finish): ")
    if item.lower() == "done":
        break
    price = float(input(f"Enter price for {item}: "))
    cart[item] = price

print("\n--- Your Bill ---")
total_bill = 0
for item, price in cart.items():
    print(f"{item}: Rs.{price}")
    total_bill += price

print(f"Total Amount: Rs.{total_bill}")
