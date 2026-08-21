def mult(a,b,c):
    return a*b*c
print(mult(5,10,15))

def pet(animal,name):
    print(animal,name)

'''def sum(a,b,c):
    return a+b+c
print(sum(1,2))'''

def power(base,exponent):
    return base**exponent
print(power(4,4))

def full_name(first,middle,last):
    return first+' '+middle+' '+last
print(full_name("Yasarla", "Sree", "Priya"))

def bill(price,quantity):
    return price*quantity
c = bill(10,18)
print(c)
if c <200:
    print(c+40)

def add(x,y):
    return x+y
print(add(3,4))

a = lambda x,y: x+y
print(a(3,4))

square = lambda s:s**2
print(square(12))
print(square(28))

cube = lambda y:y**3
print(cube(14))

large = lambda x, y :x if x>y else y
print(large(10,20))

even = lambda n :"Even" if n%2==0 else "Odd"
print(even(40))

# syntax : true express if command else false expression

l = [3,7,4,6,29,9,14,6]
l.sort(key=lambda x:x)
print(l)

l = [3,7,4,6,29,9,14,6]
l.sort(key=lambda x:-x)
print(l)

l = [(1,'banana'),(2,'apple'),(3,'cherry')]
l.sort(key = lambda x:x[1])
print(l)
l = [3,7,4,6,29,9,14,6]
l.sort(key=lambda x:x/2)
print(l)

t = [(1,'banana'),(2,'apple'),(3,'cherry')]
t.sort(key=lambda x:x[1])
print(t)

l = [1,2,3,4]
p = list(map(lambda x:x**2,l))
print(p)

def square(x):
    return x**2
print(square(3))
print(square(4))

l1=[1,2,3,4]
l2=[5,6,7,8]
l3 = list(map(lambda x,y:x+y,l1,l2))
print(l3)

l = [10,14,18,22,37]
l2 = list(map(lambda x:x/2,l))
print(l2)

def isEven(num):
    if num%2==0:
        return True
    else:
        return False

l1 = [10,13,14,6,9]
l2 = list(filter(isEven,l1))
print(l2)
#filter(function,iterate)
x = list(map(square,l))
print(list(filter(lambda x:x%2==0,p)))

l = [1000,5500,7800,6400]
l1 = list(map(lambda x:x*10/100,l))
print(l1)

a = ['sita','sree','priya','Hasini']

price = [100,200,300,400]
final_price = list(map(lambda x:x+0.1,price))
print(final_price)

username = ['alice','bob','henry','harry']
updated_username = list(map(lambda x:x.capitalize(),username))
print(updated_username)

a = [100,200,300,400]
b =list(filter(lambda x:x > 200,a))
print(b)

x = ['Alice','Bob','Henry','Riya']
y = list(map(lambda x : len(x),x))
print(y)

num = [65,50,24,32,88,76,89]
val = list(filter(lambda x:x > 50,num))
print(val)

c = [2,4,6,8]
d = list(map(lambda x:x*5,c))
print(d)


mul4 = list(filter(lambda x:x%4==0,c))
print(mul4)

l = [10,20,3,7,4,9]
l2 = list(filter(lambda x:x%4==0,list(map(lambda x:x**2,l))))
print(l2)

l = [2,3,4,5,6,7,8,9]
l2 = list(map(lambda x:x*3,list(filter(lambda x:x%2==0,l))))
print(l2)

l = [15,20,25,30,35,40]
l2 = list(map(lambda x:x**2, list(filter(lambda x:x>20,l))))
print(l2)

a = ['bob','alice','harry','riyan']
c = list(map(lambda x:x.capitalize(),list(filter(lambda x:len(x)>4,a))))
print(c)

from functools import reduce
l = [1,2,3,4,7,9,14]

print(reduce(lambda x,y : x+y,l))

from functools import reduce
s = [2,4,6,8,10]
print(reduce(lambda x,y : x*y,s))

s = [5,7,10,13,15,18,20]
r = list(map(lambda x: x+10,list(filter(lambda x:x%5==0,s))))
print(r)

i = [37,42,34,48,50]
k = list(map(lambda x: x+5,list(filter(lambda x:x>40,i))))
print(k)

from functools import reduce
r = ['Sree','Priya','Sri','Hashini']
print(reduce(lambda x,y : x+y,r))

from functools import reduce
s = [1,2,3]
print(reduce(lambda x,y : x+y,s))

students = [{'name':'Alice','score':85},
            {'name':'Bob','score':79},
            {'name':'Harry','score':97}]
print(sorted(students,key=lambda x:x['score']))

a = [{'name':'Bobby'},{'name':'Ram'},{'name':'Krishna'},{'name':'Vihar'}]
print(sorted(a,key = lambda x:len(x)))

s =['Sneha','Viraj','Prithvi','Bhavya']
l = sorted(s,key=lambda x:len(x))
print(l)

z = [36,42,54,68]
y  = list(map(lambda x:(x*9/5)+32,z))
print(y)

c = ['Anu','bhanu','charan','Divya','Neha','Virat']
d = list(filter(lambda x:x[0].isupper(),c))
print(d)

from functools import reduce
r = [1,2,3,4,5]
print(reduce(lambda x,y:x*y,r))

dict = [{'name':'Vidhya','age':25},
        {'name':'Rohit','age':45},
        {'name':'Ritika','age':34},
        {'name':'Samaira','age':8}]
print(sorted(dict,key=lambda x:x['age'],reverse=True))

r = [1,2,3,4,5,6,7,8,9,10]
s = list(map(lambda x:x*x,list(filter(lambda x:x%2==0,r))))
print(s)

from functools import reduce
r = ['elephant','rhinoceres','dog','cat']
print(reduce(lambda x,y : x if len(x)>len(y) else y,r))

from functools import reduce
v = [450,500,550,350,570,590]
q = list(map(lambda x:x*0.1,list(filter(lambda x:x>500,v))))
r = print(reduce(lambda x,y : x + y,q))


from functools import reduce
a = [-1,-2,1,2,3,-5]
c = list(map(lambda x:abs(x),list(filter(lambda x:x<0,a))))
d = print(reduce(lambda x,y:x+y,c))

from functools import reduce
s = ['cat','apple','balloon','dog','knife']
u = list(map(lambda x:x.upper(),list(filter(lambda x:len(x)>3,s))))
v = print(reduce(lambda x,y:x+" "+y,u))

from functools import reduce
n = [45,40,55,52,35,30]
m = list(map(lambda x:x*3,list(filter(lambda x:x<50,n))))
p = print(reduce(lambda x,y : x if x>y else y,p))

from functools import reduce
sal = [25000,30000,32000,33000,35000]
sal3 = list(map(lambda x:x*0.15,list(filter(lambda x:x>30000,sal))))
sal4 = print(reduce(lambda x,y : x+y,sal3))

from functools import reduce
data = [3,5,6,7,8,9]
square = list(map(lambda x:x**2,list(filter(lambda x:x%2!=0,data))))
sum =print(reduce(lambda x,y:x+y,square))

def my_map(func, lst):
    res = []
    for i in lst:
        x = func(i)
        res.append(x)
    return res

def square(x):
    return x ** 2

def my_filter(func, lst):
    res = []
    for i in lst:
        if func(i):
            res.append(i)
    return res

def even(x):
    return x % 2 == 0

l = [2, 4, 5, 6, 7, 8]

print("Map Output:", my_map(square, l))
print("Filter Output:", my_filter(even, l))

# Function that accepts two numbers and a lambda function
def apply_operation(a, b, op):
    return op(a, b)

# Addition
print("Addition:", apply_operation(10, 5, lambda x, y: x + y))

# Subtraction
print("Subtraction:", apply_operation(10, 5, lambda x, y: x - y))

# Multiplication
print("Multiplication:", apply_operation(10, 5, lambda x, y: x * y))

# Function with default parameter and lambda
def make_greeting(name, prefix="Hello", formatter=lambda x: x):
    greeting = f"{prefix}, {name}"
    return formatter(greeting)

# Default formatter (lambda x: x)
print(make_greeting("Priya"))

# Using keyword argument with str.upper
print(make_greeting("Priya", formatter=str.upper))

l = [2,5,8,12,15,18]

n = list(map(lambda x:x*x,list(filter(lambda x:x%3==0,l))))
print(n)

# Lambda functions
double = lambda x: x * 2
triple = lambda x: x * 3
quadruple = lambda x: x * 4

# List of function references
functions = [double, triple, quadruple]

# Higher-order function
def apply_all(funcs, value):
    for func in funcs:
        value = func(value)
    return value

# Function call
result = apply_all(functions, 2)

print("Final Result:", result)

from functools import reduce

# Function to calculate average
def weighted_average(**scores):
    values = list(scores.values())      # Get only the scores

    total = reduce(lambda x, y: x + y, values)   # Sum all scores

    average = total / len(values)       # Calculate average

    return average

# Function call
result = weighted_average(Math=90, English=80, Science=70)

print("Average:", result)

# List of student dictionaries
students = [
    {"name": "Ram", "score": 75},
    {"name": "Priya", "score": 55},
    {"name": "Anil", "score": 90},
    {"name": "Sita", "score": 65}
]

# Step 1: Filter students with score >= 60
passed_students = filter(lambda student: student["score"] >= 60, students)

# Step 2: Add a new key 'grade' with value 'Pass'
graded_students = map(
    lambda student: {**student, "grade": "Pass"},
    passed_students
)

# Step 3: Sort by score in descending order
final_result = sorted(
    graded_students,
    key=lambda student: student["score"],
    reverse=True
)

# Print the final result
for student in final_result:
    print(student)

from functools import reduce

def calculator(*args, operation="add", **options):

    # Dictionary of lambda functions
    operations = {
        "add": lambda nums: reduce(lambda x, y: x + y, nums),
        "multiply": lambda nums: reduce(lambda x, y: x * y, nums),
        "max": lambda nums: reduce(lambda x, y: x if x > y else y, nums),
        "min": lambda nums: reduce(lambda x, y: x if x < y else y, nums)
    }

    # Print steps if show_steps=True
    if options.get("show_steps", False):
        print("Numbers:", args)
        print("Operation:", operation)

    # Perform the selected operation
    result = operations[operation](args)

    if options.get("show_steps", False):
        print("Result:", result)

    return result


# Function Calls
print(calculator(10, 20, 30))

print(calculator(2, 3, 4, operation="multiply", show_steps=True))

print(calculator(15, 8, 25, 6, operation="max", show_steps=True))

print(calculator(15, 8, 25, 6, operation="min", show_steps=True))

def my_map(func, lst):
    res = []
    for i in lst:
        x = func(i)
        res.append(x)
    return res

def square(x):
    return x ** 2

def my_filter(func, lst):
    res = []
    for i in lst:
        if func(i):
            res.append(i)
    return res

def even(x):
    return x % 2 == 0

l = [2, 4, 5, 6, 7, 8]

print("Map Output:", my_map(square, l))
print("Filter Output:", my_filter(even, l))

from functools import reduce
transactions = [
    {"type": "credit", "amount": 1000},
    {"type": "debit", "amount": 500},
    {"type": "credit", "amount": 2000}
]



def apply_operation(a, b, op):
    return op(a, b)
print("Addition:", apply_operation(10, 5, lambda x, y: x + y))
print("Subtraction:", apply_operation(10, 5, lambda x, y: x - y))
print("Multiplication:", apply_operation(10, 5, lambda x, y: x * y))

def recursive_sum(*args):
    def helper(lst):
        if len(lst) == 0:
            return 0
        return lst[0] + helper(lst[1:])
print(recursive_sum(10, 20, 30, 40))
 
