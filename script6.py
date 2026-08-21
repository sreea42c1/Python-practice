def intro(name,city,hobby):
    print("name",name)
    print("city",city)
    print("hobby",hobby)
intro("Sree","Vizag","Drawing")

def subtract(a,b):
    return a-b
print(subtract(10,3))
print(subtract(3,10))

def bio(first_name,last_name,age):
    return first_name+", "+last_name+", "+str(age)
print(bio("Sree","Priya","21"))

def email(to,subject,body):
    return to+", "+subject+", "+body
print(email("Sahil","meeting at 10AM","Meeting remainder"))


def trip_details(name,pickup,dropoff,fare):
    print("Driver name:",name)
    print("Pickup:",pickup)
    print("Dropoff:",dropoff)
    print("Fare:",fare)
trip_details("Sri","kphb","hitech",120)
trip_details("Ram","madhapur",fare = "160",dropoff = "Gachibowli")
#trip_details(pickup = "Uppal",name = "Ravi","KPHB","320")

def greet(name:str = "User"):
    print("Hello!",name)
greet("Anisha")
greet()

def power(base,exponent=2):
    return base**exponent
print(power(4,4))
print(power(5))
print(power(base =3))
print(power(exponent = 3,base = 4))

def connect(host,port=3306,protocol="TCP"):
    print("connecting to",host,":",port,protocol)
connect("Sree",1082,"UDP")


#def fun(name='Guest',age):
#def fun(age,name="Guest"):

def discount_price(price,discount = 10):
    return price*discount
print(discount_price(100,0.2))
print(discount_price(100))

def mult(*args):
    prod = 1
    for i in args:
        prod *= i
    print(prod)
mult(20,40,60,80,100)

'''def hospital(*args):
    print(args)
    num = 0
    for i in args:
        sum = 1
        for key,value ini.items():
            print("charges:"100)
      print("")'''
'''def cal_total(*prices):
    total = 0
    for price in prices:
        total += price
        return total
def discount(*amount):
    total = amount[0]
    if total > 1500:
        return total - total * 0.1
    return total
def final_bill(**details):
    total_bill = 0
    for service, charge in details.items():
        print(service, ":" , charge)
        total_bill += charge
    print("Your Final Bill is: Rs.",total_bill)
final_bill(total_bill = discount(calculate_total(*prices)))'''

# Function to display food delivery order summary

def food_order(customer_name, order_type="Regular", *food_items, **details):

    print("FOOD DELIVERY ORDER")
    print("Customer Name :", customer_name)
    print("Order Type    :", order_type)

    print("\nOrdered Items:")
    for item in food_items:
        print("-", item)

    print("\nTotal Items Ordered :", len(food_items))

    print("\nAdditional Details:")
    for key, value in details.items():
        print(f"{key} : {value}")

    print("=========================================")


# Function Call
food_order(
    "Sree Priya",
    "Express",
    "Pizza",
    "Burger",
    "French Fries",
    "Coke",
    payment_mode="UPI",
    address="Hyderabad",
    delivery_instruction="Leave at the door",
    discount="20%"
)

def swiggy(customer_name, order_type = "regular",*items , **customer_details):
    print("Hi", customer_name)
    print("Your order type is:", order_type)
    print("Your cart:")
    total_bill = 0
    for item in items:
        print(item[0], " : Rs.", item[1])
        total_bill += item[1]
    print("Total items in cart :", len(items))
    print("Additional Details:")
    for detail, description in customer_details.items():
        print(detail,":",description)
swiggy(customer_name = "Sree", order_type = "Swiggy one",
       ["Burger",250],["Fries",60],["Coke",40],
       payment_mode="UPI",delivery_instruction="Donot ring the bell",
       address="Hyderabad")