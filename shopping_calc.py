# Task: Shopping Bill Calculator
# Objective

# Write a program that calculates the total cost of items purchased and the average cost per item.

# Requirements
# Ask the user for:
# Customer's name
# Name of Item 1
# Price of Item 1
# Name of Item 2
# Price of Item 2
# Name of Item 3
# Price of Item 3
# Convert the prices to the appropriate data type.

# Calculate:
# Total bill
# Average price per item

# Display a neat receipt showing:
# Customer's name
# The three items and their prices
# Total bill
# Average item price (rounded to 2 decimal places)


Customer_name = input("Enter customer name: ")
Item1 = input("Enter item1: ")
price1 = float(input(f"Enter price for {Item1}: "))

Item2 = input("Enter item2: ")
price2 = float(input(f"Enter price for {Item2}: "))

Item3 = input("Enter item3: ")
price3 = float(input(f"Enter price for {Item3}: "))

total_bill = price1 + price2 + price3
average_price = total_bill/3

print("")
print("**************** RECEIPT *********************")
print("")
print(f"Customer: {Customer_name}")
print("")
print(f"{Item1}: ${price1:.2f}")
print(f"{Item2}: ${price2:.2f}")
print(f"{Item3}: ${price3:.2f}")
print("")
print(f"Average price: ${average_price:.2f}")
print(f"Total bill: ${total_bill:.2f}")