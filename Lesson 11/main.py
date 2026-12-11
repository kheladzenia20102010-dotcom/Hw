import random
from faker import Faker

fake = Faker()

def generate_student(student_id: int) -> dict:
    return {
        "ID": student_id,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "age": random.randint(18, 80)
    }

def generate_students(count: int) -> list[dict]:
    students = []
    
    # Loop from 1 to count (inclusive) so IDs start at 1 and increment by 1
    for i in range(1, count + 1):
        student = generate_student(i)
        students.append(student)
        
    return students

# --- Testing the functions ---
students_list = generate_students(5)

for student in students_list:
    print(student)