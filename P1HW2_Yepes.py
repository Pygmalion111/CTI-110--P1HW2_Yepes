# Yepes
# 02/15/2026
# P1HW2 
# write a Python program that Ask user to enter their budget,travel destination,
# amount they will spend on gas, amount they will spend on accommodation , amount they will spend on food,
# Add expenses, Subtract expenses from budget, Display results.

# 1. Display program title.
print("This program calculates and displays travel expenses")
print()

# 2. Ask user to enter total budget.
budget = int(input("Enter Budget: "))
# 3. Ask user to enter travel destination.
travelDestination = input("Enter your travel destination: ")
# 4. Ask user to enter gas expense.
gas = int(input("How much do you think you will spend on gas? "))
# 5. Ask user to enter accommodation expense.
accomodationHotel = int(input("Approximately, how much will you need for accommodation/hotel? "))
# 6. Ask user to enter food expense.
food = int(input("Last, how much do you need for food? "))
print()

# 7. Add all expenses together.
print("-----------Travel Expenses----------")
# 8. Display the travel destination
print("Location:", travelDestination)
# 9. Display the initial budget.
print("Initial Budget:", budget)
# 10. Display each expense.
print()
print("Fuel:", gas)
print("Accommodation:", accomodationHotel)
print("Food:", food)
print()

# 11. Subtract total expenses from the budget.
finalResult = budget - gas - accomodationHotel - food

# 12. Display the remaining balance.
print("Remaining Balance:", finalResult)