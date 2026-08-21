a =  10
b =  20
c =  30
if(a>b & a>c):
    print("A")
elif(b>c):
    print("B")
else:
    print("C")

kg = 5.6
g = kg*1000
print(g)

c= 35
f = (c*9/5)+35
print(f)

c = float(input())
fh = ((c*9/5)+35)
print(f"{fh:.2f}F")

sum = 0
for n in range(56,153):
    sum = sum + n
print(sum)

for i in range(700,900):
    if i%2==0:
        print(i)

for i in range(33):
    print("CVCORP")

n =  33
if(n>=11 and n<=99):
    for i in range(1,n+1):
        print("CVCORP")
else:
    print("Invalid")

n = 158
if 100 < n <1000:#if(n>=100 and a<=1000)
     if (n%2==0):
         print(n%3)
     else:
         print(n%2)
else:
     print("Invalid")

n = int(input())
if n<0 or n>100:
    print("InValid")
else:
    if 91<n<100:
        print("Super smart")
    elif 81<n<90:
        print("Smart")
    elif 71<n<80:
        print("Smart enough")
    elif 61<n<70:
        print("Smart")
    elif 36<n<60:
        print("Dumb")


for i in range(250,550):
    if i %11==0:
        print(i)


a = int(input())
b = int(input())
c = input()
if (c=='+'):
    print(a+b)
elif (c=='-'):
    print(a-b)
elif (c=='*'):
    print(a*b)
elif (c=='//'):
    print(a//b)
else:
    print("Invalid input")

a = int(input())
b = int(input())
if (a>b):
    print("Invalid range")
else:
    sum = 0
    for i in range(a,b+1):
        sum = sum + i
    print(sum)

n =  9
for i in range(1,10):
    if i%2==0:
        print("A",end = " ")
    else:
        print("B",end = " ")