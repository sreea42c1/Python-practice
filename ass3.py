students = [
    {"name": "Vamika", "score": 85},
    {"name": "Ahaan", "score": 45},
    {"name": "Samaira", "score": 72},
    {"name": "Angadh", "score": 58},
    {"name": "Acsah", "score": 91}
]
final_result = sorted(map(lambda student: {**student, "grade": "Pass"},filter(lambda student: student["score"] >= 60, students)),key=lambda student: student["score"],reverse=True)
print("Final Result:")
for student in final_result:
    print(student)


def make_greeting(name, prefix="Hello", formatter=lambda x: x):
    greeting = f"{prefix}, {name}!"
    return formatter(greeting)
print(make_greeting("Alice"))
print(make_greeting("Alice", formatter=str.upper))

l = [1,3,5,7,9,11,13,15,18]
sq = list(map(lambda x:x**2,list(filter(lambda x:x % 3==0,l))))
print(sq)

from functools import reduce

def weighted_average(**scores):
    values = scores.values()
    total = reduce(lambda x, y: x + y, values)
    average = total / len(scores)
    return average
result = weighted_average(Math=90, English=80, Science=85, Social=95)
print("Average Score:", result)
