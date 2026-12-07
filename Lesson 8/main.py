# პირველი დავალება

squares_dict = {}

for num in range(1, 11):
    squares_dict[num] = num ** 2

print(squares_dict)

# მეორე დავალება

fruits = {}

while True:
    fruit = input("Enter your favorite fruit: ")
    
    if fruit == "stop":
        break
        
    if fruit in fruits:
        fruits[fruit] += 1
    else:
        fruits[fruit] = 1

print(fruits)