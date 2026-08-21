
def add(a, b):
    return a + b
print(add(1,2))
from multiprocessing import process

def hello():
    print("Welcome to Python!")
hello()

def name():
    print("Hi class!")
name()

def area(l,b):
    return l*b
print(area(12,6))
def add(a,b):
    return a+b
    
def display_details(name, strength1, strength2, strength3):
    return name, strength1, strength2, strength3

name, strength1, strength2, strength3 = display_details(
    "Sree Priya",
    "Communication Skills",
    "Quick Learner",
    "Problem Solving"
)

print("My name is", name, "I have", strength1 + ",", strength2, "and", strength3, "as my strengths.")


def say_hello():
    print("Welcome to Python!")
say_hello()



def add(a,b):
    return a + b
print(add(1,2))

def area(l,b):
    return l*b
print(area(4,5))

def product(a,b,c):
    return a*b*c
print(product(1,2,3))

def pet(animal,name):
    print(f"My {animal} is {name} ")
pet("dog","Zuzo")

def full_name(a,b,c):
    return a+" " +b+" "+ c
print(full_name("Yasarla", "Sree", "Priya"))

def intro(name,city,hobby):
    print(f"My name is {name},I am from {city},My hobby is {hobby}")
intro("Sree","Hyd","Dancing")

def intro(name, city, hobby):
    print(f"My name is {name}, I am from {city}, My hobby is {hobby}")

intro("Sree", "Hyd", "Dancing")

def email(to,subject,body):
    print(f"My email is {to},{subject},{body}")
email(to="Hasi",body="Leave",subject="My subject")

def profile(first_name,last_name,age):
    return first_name,last_name,age
print(profile(first_name="Hasi",last_name="Yasarla",age=20))
print(profile(last_name="Yasarla",first_name="Hasi",age=20))
print(profile("Yasarla",last_name="Hasi",age=20))
print(profile("Yasarla","Hasi",age=20))

def power(base,exponenet= 2):
    return base**exponenet
print(power(2,6))

def multiply_all(*args):
    product =1
    for i in args:
        product *= i
    return product

print(multiply_all(2, 3, 4))
print(multiply_all(5, 10))
print(multiply_all(1, 2, 3, 4, 5))

def display_tags(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

display_tags(name="Sree", city="Hyderabad", hobby="Dancing")

def describe_person(name, *hobbies):
    print("Name:", name)
    print("Hobbies:", hobbies)

describe_person("Sree", "Dancing", "Reading", "Traveling")

count = len

numbers = [10, 20, 30, 40, 50]

print(count(numbers))

def square(x):
    return x * x

def run_twice(func, value):
    return func(func(value))

print(run_twice(square, 2))

text = input("Enter a string: ")

operations = {
    "upper": str.upper,
    "lower": str.lower,
    "title": str.title
}

choice = input("Choose (upper/lower/title): ")

if choice in operations:
    print(operations[choice](text))
else:
    print("Invalid choice")

def make_multiplier(n):
    def multiply(x):
        return x * n
    return multiply

times3 = make_multiplier(3)

print(times3(5))
print(times3(10))

def greet():
    return "Hello"

functions = {
    "first": greet,
    "second": greet,
    "third": greet
}

print(functions["first"]())
print(functions["second"]())
print(functions["third"]())

fruits = [(1, "banana"), (2, "apple"), (3, "cherry")]
fruits.sort(key=lambda x: x[1])
print(fruits)

def apply_operation(a, b, op):
    return op(a, b)

add = lambda a, b: a + b
subtract = lambda a, b: a - b
multiply = lambda a, b: a * b

print(apply_operation(10, 5, add))
print(apply_operation(10, 5, subtract))
print(apply_operation(10, 5, multiply))

def make_greeting(name, prefix='Hello', formatter=lambda x: x):
    greeting = f"{prefix}, {name}!"
    return formatter(greeting)

print(make_greeting("Sree"))
print(make_greeting("Sree", prefix="Hi"))
print(make_greeting("Sree", formatter=str.upper))

double = lambda x: x * 2
triple = lambda x: x * 3
quadruple = lambda x: x * 4

funcs = [double, triple, quadruple]

def apply_all(funcs, value):
    for func in funcs:
        value = func(value)
    return value

print(apply_all(funcs, 2))

from functools import reduce

def weighted_average(**scores):
    total = reduce(lambda x, y: x + y, scores.values())
    return total / len(scores)

print(weighted_average(Math=80, Science=90, English=70))

students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 55},
    {"name": "Charlie", "score": 72},
    {"name": "David", "score": 45},
    {"name": "Eve", "score": 90}
]

passed = filter(lambda student: student["score"] >= 60, students)

graded = map(
    lambda student: {**student, "grade": "Pass"},
    passed
)

result = sorted(graded, key=lambda student: student["score"], reverse=True)

print(result)

students = [
    ("Alice", 85),
    ("Bob", 72),
    ("Charlie", 95),
    ("David", 60)
]

strategies = {
    "by_name": lambda x: x[0],
    "by_score": lambda x: x[1],
    "by_length": lambda x: len(x[0])
}

choice = input("Choose strategy (by_name, by_score, by_length): ")

if choice in strategies:
    result = sorted(students, key=strategies[choice])
    print(result)
else:
    print("Invalid strategy")

def calculator(*args, operation='add', **options):
    operations = {
        'add': lambda a, b: a + b,
        'multiply': lambda a, b: a * b,
        'max': lambda a, b: max(a, b),
        'min': lambda a, b: min(a, b)
    }

    result = args[0]

    for num in args[1:]:
        old = result
        result = operations[operation](result, num)

        if options.get('show_steps', False):
            print(old, operation, num, '=', result)

    return result


print(calculator(10, 20, 30))
print(calculator(10, 20, 30, operation='multiply'))
print(calculator(10, 20, 30, operation='max', show_steps=True))
print(calculator(10, 20, 30, operation='min', show_steps=True))