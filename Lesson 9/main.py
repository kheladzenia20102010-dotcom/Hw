# პირველი დავალება

products = [
    {"cola": {
        "price": 1.5,
        "quantity": 10
    }},
    {"fanta": {
        "price": 2.5,
        "quantity": 5
    }},
    {"snickers": {
        "price": 3.5,
        "quantity": 12
    }},
    {"water": {
        "price": 4.5,
        "quantity": 8
    }},
    {"beer": {
        "price": 6.5,
        "quantity": 5
    }}
]

total_cost = 0

print("Product names:")

for product in products:

    for name, details in product.items():

        print("-", name)

        cost = details["price"] * details["quantity"]
        total_cost += cost

print("\nTotal cost of all products:", total_cost)

# მეორე დავალება

def analyze_text(user_text):
    upper_count = 0
    
    for char in user_text:
        if char.isupper():
            upper_count += 1

    upper_text = user_text.upper()

    return upper_count, upper_text

text_input = input("Enter your text: ")

count, new_text = analyze_text(text_input)

print("Uppercase letters count:", count)
print("Converted text:", new_text)

# მესამე დავალება

def camel_to_snake(text):
    snake_text = ""
    
    for char in text:
        if char.isupper():
            snake_text += "_" + char.lower()
        else:
            snake_text += char
            
    return snake_text

print(camel_to_snake("firstName"))
print(camel_to_snake("name"))
print(camel_to_snake("preferredFirstName"))
print(camel_to_snake("lastName"))