
username = "SreePriya"
order_id = 1001
delivery_time = "30 Minutes"

# Available Restaurants
available_restaurants = [
    "Paradise",
    "KFC",
    "Dominos",
    "Pizza Hut",
    "Burger King"
]

# Cart Items
cart_items = [
    "Chicken Biryani",
    "French Fries",
    "Pepsi"
]

# Order Details (Dictionary)
order_details = {
    "Restaurant": "KFC",
    "Payment Mode": "Online",
    "Delivery Address": "Hyderabad"
}

# -----------------------------
# Display Initial Details
# -----------------------------
print("========== SWIGGY FOOD ORDERING SYSTEM ==========")

print("\nUser Details")
print("Username:", username)
print("Order ID:", order_id)
print("Delivery Time:", delivery_time)

print("\nAvailable Restaurants")
for restaurant in available_restaurants:
    print("-", restaurant)

print("\nCart Items")
for item in cart_items:
    print("-", item)


cart_items.append("Veg Burger")
cart_items.append("Chocolate Shake")


available_restaurants.append("Mehfil")
available_restaurants.append("Bawarchi")


order_details["Payment Mode"] = "Cash on Delivery"
order_details["Delivery Address"] = "KPHB, Hyderabad"


item_price = 250
total_amount = len(cart_items) * item_price

coupon = input("\nEnter Coupon Code (Type 'DISCOUNT' to get discount): ")

if coupon.upper() == "DISCOUNT":
    discount = total_amount * 0.20
    final_amount = total_amount - discount
    print("\nCoupon Applied Successfully!")
else:
    discount = 0
    final_amount = total_amount
    print("\nInvalid Coupon! No Discount.")

# -----------------------------
# Final Order Summary
# -----------------------------
print("\n========== FINAL ORDER SUMMARY ==========")

print("Username:", username)
print("Order ID:", order_id)
print("Restaurant:", order_details["Restaurant"])
print("Delivery Time:", delivery_time)

print("\nOrdered Items:")
for item in cart_items:
    print("-", item)

print("\nPayment Mode:", order_details["Payment Mode"])
print("Delivery Address:", order_details["Delivery Address"])

print("\nTotal Amount : ₹", total_amount)
print("Discount     : ₹", discount)
print("Final Amount : ₹", final_amount)

print("\nThank You for Ordering with Swiggy!")