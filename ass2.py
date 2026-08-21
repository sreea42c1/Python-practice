from functools import reduce
price = [550,470,580,650,400,780]
total = reduce(lambda x,y : x + y,list(map(lambda x: x * 0.1,list(filter(lambda x:x>500,price)))))
print(total)

