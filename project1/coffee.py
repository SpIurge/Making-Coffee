#receipt calculator- creating a simple receipt for coffee orders

name = input("Enter your name: ")
drink = input("Enter the drink price: ")
drink = float(drink)

tax = 0.07
total = drink + (drink * tax)

print("\nReceipt")
print("Name:", name)
print("\n*************************************\n")
print("Drink price: $", format(drink, ".2f"))
print("Tax: $", format(drink * tax, ".2f"))
print("Total: $", format(total, ".2f"))
print("\n*************************************\n")
print("Thank you for your order!\n")
