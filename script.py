org_msg = [['Hi','HRU?'],['WRD?','Dude']]
import copy
shal_copy = copy.copy(org_msg)
shal_copy[0]= ['Hoii']
print(shal_copy)
dp_copy = copy.deepcopy(org_msg)
dp_copy[0][0] = 'Hello'
print(dp_copy)

dp = copy.deepcopy(dp_copy)
print(dp)



def simple_interest(principal,rate=5,time=1):
    simple_interest = principal*time*rate/100
    print(simple_interest)
simple_interest(100,2,5)
simple_interest(500)
simple_interest(450,2,6)

def student_info(name,*subject,**details):
    print("Name:",name)
    for subject in subject:
        print("Subject:",subject)
    for key,value in details.items():
        print("Details:",key,value)
student_info("Sree","Python","SQL","CC",grade = "A",college = "TVIS")

def order_food(*items,**preferences):
    print(items)
    print(preferences)
order_food('Pizza','Burger','Nuggets','Manchurian',spice = ("Too spicy","Moderate","Low"),delivery_time = ("Morning","Afternoon","Night"))

def register_user(username,role = "user",*permission,**details):
    print("Username:",username)
    print("Role:",role)
    print("Permission:",permission)
    print("Details:",details)
register_user("Priya","Yes","No",address = "KPHB",email = "ysp@gmail.com")


list = [{'name':'Sree','Age':'21'},{'name':'Priya','Age':'21'}]
import copy
shal_copy = copy.copy(list)
shal_copy[0]['name'] = 'Shree'
print(shal_copy)
deep_Copy = copy.deepcopy(list)
deep_Copy[0]['name'] = 'Hasii'
print(deep_Copy)

def login(username,password = "1234"):
    print("Username:",username)
    print("Password:",password)
login("Priya")
login("Sree","Sree@2005")

def area(length,breadth=None):
    x = length*breadth
    print(x)
area(10)

