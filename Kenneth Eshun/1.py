route = input("Enter your route: ")
passengers = int(input("Enter the number of passengers: "))

if route =="Accra to Madina":
    fare = 5
elif route =="Accra to Kasoa":
    fare = 10
elif route =="Accra to Tema":
    fare =8
else:
    fare =0

total = fare * passengers

print("Total fare is:GHS", total)