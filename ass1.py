import copy

# Original Shopping Cart
org_cart = [
    ["Laptop", ["8GB RAM", "512GB SSD"]],
    ["Mobile", ["128GB Storage", "5000mAh Battery"]]
]

print("Original Cart:")
print(org_cart)

# ------------------ Shallow Copy ------------------
shal_copy = copy.copy(org_cart)

# Modify the first product
shal_copy[0] = ["Headphones", ["Bluetooth", "Noise Cancellation"]]

print("\nShallow Copy:")
print(shal_copy)

print("\nOriginal Cart After Shallow Copy:")
print(org_cart)

# ------------------ Deep Copy ------------------
dp_copy = copy.deepcopy(org_cart)

# Modify a feature of the second product
dp_copy[1][1][0] = "256GB Storage"

print("\nDeep Copy:")
print(dp_copy)

print("\nOriginal Cart After Deep Copy:")
print(org_cart)

def make_greeting(name,prefix='Hello',formatter = lambda x:x):
    greet = (f'{prefix} {name}')
    return greet
print(make_greeting('Laptop'))
print(make_greeting('Mobile',prefix='Mob'))
print(make_greeting('Laptop',prefix='Laptop',formatter=lambda x:x.upper()))

l = [2,3,4,6,8,9,10,12,13,15]

b = list(map(lambda x:x**2,list(filter(lambda x:x%3==0,l))))
print(b)

double = lambda x:x*2
triple = lambda x:x*3
quadruple = lambda x:x*4
funcs=[double,triple,quadruple]
def apply_all(funcs,value):
    for func in funcs:
        value = func(value)
    return value
print(apply_all(funcs,2))

