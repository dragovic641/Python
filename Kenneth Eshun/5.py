amount = float(input("Enter amount to send: "))
if amount <= 100:
    charge = 2
elif amount <=500:
    charge = 5
else:
    charge = 10

final = amount - charge

print("Amount sent:", amount)
print("charge:", charge)
print("Receiver gets:", final)