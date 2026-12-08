# პირველი დავალება

def sum_user_numbers(count=5):
    total_sum = 0

    for i in range(count):
        num = int(input("Enter a number: "))
        total_sum += num
        
    return total_sum

result1 = sum_user_numbers(3)
print("Sum of 3 numbers:", result1)

result2 = sum_user_numbers()
print("Sum of 5 numbers:", result2)

# მეორე დავალება

def separate_odd_even(*numbers):
    odd_numbers = []
    even_numbers = []
    
    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)
        else:
            odd_numbers.append(num)
            
    return odd_numbers, even_numbers

odds, evens = separate_odd_even(1, 2, 3, 4, 5, 6, 7, 10, 15)

print("Odd numbers:", odds)
print("Even numbers:", evens)

# მესამე დავალება

def count_words(sentence):
    sentence = sentence.lower()
    
    punctuation = ".,!?;:-"
    for mark in punctuation:
        sentence = sentence.replace(mark, "")
        
    words = sentence.split()
    
    word_counts = {}
    
    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1
            
    return word_counts

user_sentence = input("Enter a sentence: ")
result = count_words(user_sentence)
print(result)

# მეოთხე დავალება

from functools import reduce

products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 15},
    {"name": "Keyboard", "price": 25},
    {"name": "Monitor", "price": 150},
    {"name": "Power", "price": 100},
    {"name": "Pad", "price": 10},
]

cheap_products = list(filter(lambda p: p["price"] < 100, products))
print("1. Cheap products (< 100):", cheap_products)

name_and_price = list(map(lambda p: f"{p['name']} - {p['price']}", products))
print("\n2. Names and prices:", name_and_price)

sorted_products = sorted(products, key=lambda p: p["price"])
print("\n3. Sorted by price:", sorted_products)

total_price = reduce(lambda acc, p: acc + p["price"], products, 0)
print("\n4. Total price:", total_price)

# მეხუთე დავალება

def recursive_sum(n):
    if n <= 1:
        return n
    
    return n + recursive_sum(n - 1)

result = recursive_sum(5)
print("Sum from 1 to 5:", result)