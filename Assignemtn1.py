# ----- LIST -----
my_list = [3, 1, 4, 2]

# Add 1 new item
my_list.append(5)

# Remove 1 item
my_list.remove(1)

# Sort the list
my_list.sort()

print("Updated List:", my_list)


# ----- TUPLE -----
my_tuple = (10, 20, 30)

# Try modifying one element
try:
    my_tuple[0] = 99
except TypeError as e:
    print("\nTuple Error:", e)

print("Explanation: Tuples are immutable, so their elements cannot be changed.")


# ----- SET -----
my_set = {1, 2, 3}

# Add a value
my_set.add(4)

# Remove a value
my_set.remove(2)

# Print updated set
print("\nUpdated Set:", my_set)


# ----- DICTIONARY -----
my_dict = {"name": "John", "age": 20}

# Add a new key "grade"
my_dict["1.75"] = "1.75"

# Update "age"
my_dict["18"] =18

# Print all keys
print("\nDictionary Keys:", my_dict.keys())
