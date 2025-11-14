name = input("Enter your name: ")
age = int(input("Enter your age: "))
nationality = input("Enter your nationality: ").lower()

if age >=18 and nationality =="ghanaian":
    print(f"{name} is Eligible to vote")
else:
    print(f"{name} is not Eligible to vote")