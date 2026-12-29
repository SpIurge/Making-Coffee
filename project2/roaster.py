#receipt calculator- creating a simple receipt for coffee orders
order = True
name = input("Welcome! Please enter your name: ")
print("Our Current Selection is Coffee, Latte, Cappuccino")
print("Our Current sizes are Regular and Large")
print("Please enter your order below. When done type 'done'")
orderList = {}
total = 0
while order:
    drink = input("Enter your drink: ")
    if drink.lower() == "done":
        order = False
        break
    elif drink.lower() == "coffee":
        size = input("Enter size (Regular/Large): ")
        if size.lower() == "large":
            price = 3.50
        else:
            price = 2.50
    elif drink.lower() == "latte":
        size = input("Enter size (Regular/Large): ")
        if size.lower() == "large":
            price = 4.50
        else:
            price = 3.50
    elif drink.lower() == "cappuccino":
        size = input("Enter size (Regular/Large): ")
        if size.lower() == "large":
            price = 4.00
        else:
            price = 3.00
    else:
        print("Invalid drink selection.")
        continue
    orderList[drink] = price
    tax = .07
    total += price + (price * tax)

print("\nReceipt")
print("Name:", name)
print("\n*************************************\n")
for key,value in orderList.items():
    print("Drink: {}        ${:.2f}".format(key,value))
print("Subtotal: $", format(total / (1 + tax), ".2f"))
print("Tax: $", format(total - (total / (1 + tax)), ".2f"))
print("Total: $", format(total, ".2f"))
print("\n*************************************\n")
print("Thank you for your order!\n")
    