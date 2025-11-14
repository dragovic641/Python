bags = int(input("Enter the number of bags: "))

total_income = bags * 850

if bags > 100:
    total_income = total_income +2000

print("The total income is:", total_income)