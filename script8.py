list = [['Hi','Hello'],['How are you','I am fine'],['where are living','Hyderabad']]
import copy
shal = copy.copy(list)
shal[0][0]=['Heyy']
print(shal)
deep = copy.deepcopy(list)
deep[0][0]=["Wats'up??"]
print(deep)

def create_profile(name,*skills,**details):
    print("Name:",name)
    print("Skills:",skills)
    print("Details:",details)
create_profile("Sree",'Python','java','sql',age = "21",city = "Hyderabad",experience = "Fresher")

def total_price(price,cost=5,discount=10):
    total_price = (price + cost) - discount
    return total_price
print(total_price(1000))
print(total_price(500,10,5))
print(total_price(650,10))

n =  9
for i in range(1,10):
    if i%2==0:
        print("B",end = "")
    else:
        print("A",end = "")

n = 11
for i in range(1,12):
    if i%3==0:
        print("C",end = "")
    elif i%3==1:
        print("A",end = "")
    else:
        print("B",end = "")