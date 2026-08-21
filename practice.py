'''from functools import reduce
transactions = [{"type": "credit","amount":1000},
{"type": "debit","amount":500},
{"type": "debit","amount":2000}]
s = sorted(list(map(lambda x:x["amount"]*1.05,list(filter(lambda x:x["type"]=="credit", transactions)))),key = lambda x:x["amount"], reverse = True)
print(reduce(lambda x,y:x+y["amount"],s,0)'''

from functools import reduce
transactions = [
    {"type": "credit", "amount": 1000},
    {"type": "debit", "amount": 500},
    {"type": "debit", "amount": 2000}
]
s = sorted(map(lambda x: x["amount"] * 1.05,filter(lambda x: x["type"] == "credit", transactions)),reverse=True)
total = reduce(lambda x, y: x["amount"] + y["amount"], s)
print(total)

name = ["Anuhya","Virat","Elle","Samrati"]
r = list(filter(lambda x:x[0].lower()==x[-1].lower(),name))
print(r)

a = int(input())
b = int(input())
for i in range(a,b+1):
    