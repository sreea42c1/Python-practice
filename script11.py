student = [("Bhanu",75),
           ("Jaya",87),
           ("Prakash",65),
           ("Naidu",95)]
n = sorted(student,key=lambda x:(-x[1],x[0]))
print(n)

name = ["Viya","Arha","Vamika","Samaira","Ziva"]
r = sorted(name,key  = lambda x:(len(x),x[0]))
print(r)

from functools import reduce
int = [10,12,20,15,14,40]
t = list(map(lambda x:x+5,list(filter(lambda x:x%2==0 and x%5==0 ,int))))
print(reduce(lambda x,y:x*y,t))

from functools import reduce
num = [2,4,6,8,10,12,14,16]

r = sorted((map(lambda x:x+3,filter(lambda x:x%2==0 and x%4!=0,num))),key = lambda x:x,reverse = True)
print(reduce(lambda x,y:x*y,r))

from functools import reduce
nm = ["Aadhya","Hih","Sweet","Apricot","Bob"]
a = list(filter(lambda x:x.lower()[0]==x.lower()[-1],nm))
b = list(map(lambda x:x.lower(),a))
c = sorted(b,key=lambda x:(x[-1],len(x)))
print(reduce(lambda x,y: x + y,c))

from functools import reduce

transactions = [
    {"type": "credit", "amount": 1000},
    {"type": "debit", "amount": 500},
    {"type": "credit", "amount": 2000}
]

# Filter only credit transactions
credits = filter(lambda x: x["type"] == "credit", transactions)

# Apply 5% bonus
bonus = map(lambda x: {"type": x["type"],
                       "amount": x["amount"] * 1.05}, credits)

# Sort in descending order based on amount
result = sorted(bonus, key=lambda x: x["amount"], reverse=True)

# Find total credited amount
total = reduce(lambda a, b: a + b["amount"], result, 0)

print("Updated Transactions:")
print(result)

print("Total Credited Amount:", total)
