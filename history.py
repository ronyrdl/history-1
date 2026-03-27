# Initialize control variables
valid = False
day_total = 0

print("hello welcome to the moke store")

# Ask user how many products to add (with validation)
while valid == False:
    try:
        count = int(input("how many products do you want to add?: "))
        valid = True
    except ValueError:
        print("invalid input, please enter a number")

# Loop through each product
for i in range(count):
    name = input(f"please enter name of product {i+1}: ")

    # Validate price input
    valid = False
    while valid == False:
        try:
            price = int(input("price: "))
            valid = True
        except ValueError:
            print("invalid input, please enter a number")

    # Validate amount input
    valid = False
    while valid == False:
        try:
            amount = int(input("amount: "))
            valid = True
        except ValueError:
            print("invalid input, please enter a number")

    # Calculate total for this product
    total = price * amount
    day_total += total

    # Display product summary
    print(f"Product: {name}")
    print(f"Total: {total}")
    print("-------------------")

# Show final total of the day
print(f"TOTAL OF THE DAY: {day_total}") 