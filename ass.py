st = [("Sree", 85), ("Priya", 92), ("Dileep", 78), ("Kumar", 90)]
new = sorted(st, key=lambda x: x[1], reverse=True)
print(new)