a = {10, 20, 30, 40}
b = {30, 40, 50, 60}

print("Set A:", a)
print("Set B:", b)

# Add element
a.add(50)
print("After adding:", a)

# Remove element
a.remove(20)
print("After removing:", a)

# Find common elements (duplicates)
print("Duplicates:", a.intersection(b))

# Add both sets
print("Combined Set:", a.union(b))