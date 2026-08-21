import copy

shopping_cart = [
    {
        "Product": "Laptop",
        "Features": ["8GB RAM", "512GB SSD", "Intel i5"]
    },
    {
        "Product": "Smartphone",
        "Features": ["128GB Storage", "6GB RAM", "5000mAh Battery"]
    }
]

print("Original Shopping Cart:")
print(shopping_cart)


shallow_cart = copy.copy(shopping_cart)

shallow_cart[0]["Features"].append("Backlit Keyboard")

print("\nAfter Modifying Shallow Copy:")
print("Shallow Copy Cart:")
print(shallow_cart)

print("\nOriginal Cart:")
print(shopping_cart)

# Check if original changed
if shopping_cart[0]["Features"] == shallow_cart[0]["Features"]:
    print("\nOriginal cart also changed because Shallow Copy shares nested objects.")
else:
    print("\nOriginal cart did not change.")

# -----------------------------
# Deep Copy
# -----------------------------
deep_cart = copy.deepcopy(shopping_cart)

# Modify features in deep copied cart
deep_cart[1]["Features"].append("Fast Charger")

print("\nAfter Modifying Deep Copy:")
print("Deep Copy Cart:")
print(deep_cart)

print("\nOriginal Cart:")
print(shopping_cart)

# Check if original changed
if shopping_cart[1]["Features"] == deep_cart[1]["Features"]:
    print("\nOriginal cart changed.")
else:
    print("\nOriginal cart did NOT change because Deep Copy creates completely independent objects.")

c=0
def m1():
    global c
    c=c+1
      
m1()
m1()
m1()
m1()
print(c)