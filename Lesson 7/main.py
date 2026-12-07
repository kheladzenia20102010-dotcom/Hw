# პირველი დავალება

numbers = [10, 20, 30, 40, 50]

total_sum = 0
count = 0

for num in numbers:
    total_sum = total_sum + num
    count = count + 1

average = total_sum / count

print("Sum:", total_sum)
print("Average:", average)

# მეორე დავალება

items = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]

unique_items = []

for item in items:
    if item not in unique_items:
        unique_items.append(item)

print("Unique elements:", unique_items)

# მესამე დავალება

import random

random_numbers = []
even_numbers = []

for i in range(20):
    num = random.randint(-50, 50)
    random_numbers.append(num)

for num in random_numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print("All random numbers:", random_numbers)
print("Even numbers only:", even_numbers)

# მეოთხე დავალება

persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33), 
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]

while True:
    first_name = input("Enter first name (or 'stop' to quit): ")
    if first_name == "stop":
        print("Program stopped.")
        break
    
    name_found = False
    for person in persons:
        if person[0] == first_name:
            name_found = True
            break

    if not name_found:
        print("This first name is not in the list.")
        continue

    last_name = input("Enter last name: ")
    if last_name == "stop":
        print("Program stopped.")
        break

    person_found = False
    for person in persons:
        if person[0] == first_name and person[1] == last_name:
            print("Age:", person[2])
            person_found = True
            break
            
    if not person_found:
        print("This last name is not in the list for this first name.")

