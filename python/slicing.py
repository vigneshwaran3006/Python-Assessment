
numbers = (10, 20, 30, 40, 50, 60, 70, 80)

print("Original Tuple:", numbers)

# 1. First three elements
print("First three:", numbers[0:3])

# 2. Elements from index 2 to 5
print("Index 2 to 5:", numbers[2:6])

# 3. Elements from beginning
print("Beginning:", numbers[:4])

# 4. Elements till the end
print("Till end:", numbers[3:])

# 5. Negative indexing
print("Negative slicing:", numbers[-5:-1])

# 6. Every second element
print("Step slicing:", numbers[::2])

# 7. Reverse the tuple
print("Reverse:", numbers[::-1])

# 8. Copy the entire tuple
print("Copy:", numbers[:])
