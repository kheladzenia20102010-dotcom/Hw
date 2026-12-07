# პირველი დავალება

number = int(input("Enter a number: "))

factorial = 1

for i in range(1, number + 1):
    factorial *= i

print(f"{number}-'s factorial is: {factorial}")

# მეორე დავალება

number = int(input("Enter a number: "))

for i in range(1, 10):
    print(number, "*", i, "=", number * i)

# მესამე დავალება

amount_to_pay = 50

print("Amount to pay:", amount_to_pay, "GEL")

while amount_to_pay > 0:
    bill = int(input("Insert a bill (5, 10, or 20 GEL): "))
    
    if bill == 5 or bill == 10 or bill == 20:
        amount_to_pay = amount_to_pay - bill

        if amount_to_pay > 0:
            print("Remaining amount:", amount_to_pay, "GEL")
            
    else:
        print("Please insert a valid bill (only 5, 10, or 20)!")

print("Payment successful!")

if amount_to_pay < 0:
    change = -amount_to_pay
    print("Your change is:", change, "GEL")