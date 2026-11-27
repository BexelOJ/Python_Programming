"""
File    : py_20261127_built_in_dict.py
Date    : 2026-11-27
Topic   : Python Built-in Data Structure - Dictionary

Description:
    Dictionary stores data as key-value pairs.
    It is mutable, insertion-ordered and uses hashing
    for efficient key-based lookup.
"""

# --------------------------------------------------
# 1. Dictionary Creation
# --------------------------------------------------

employee = {
    "id": 101,
    "name": "Alex",
    "department": "Embedded Systems",
    "salary": 75000
}

print("\n1. Dictionary Creation")
print(employee)


# --------------------------------------------------
# 2. Accessing Elements
# --------------------------------------------------

print("\n2. Accessing Elements")

print("Employee ID:", employee["id"])
print("Employee Name:", employee.get("name"))

# get() returns None if the key does not exist
print("Age:", employee.get("age"))

# get() can also return a default value
print("Age:", employee.get("age", 30))


# --------------------------------------------------
# 3. Adding New Elements
# --------------------------------------------------

print("\n3. Adding Elements")

employee["age"] = 30
employee["location"] = "Bengaluru"

print(employee)


# --------------------------------------------------
# 4. Updating Elements
# --------------------------------------------------

print("\n4. Updating Elements")

employee["salary"] = 85000

employee.update({
    "department": "Linux Kernel",
    "experience": 5
})

print(employee)


# --------------------------------------------------
# 5. Removing Elements
# --------------------------------------------------

print("\n5. Removing Elements")

removed_value = employee.pop("age")
print("Removed age:", removed_value)

del employee["location"]

print(employee)


# --------------------------------------------------
# 6. Dictionary Keys, Values and Items
# --------------------------------------------------

print("\n6. Dictionary Views")

print("Keys:", employee.keys())
print("Values:", employee.values())
print("Items:", employee.items())


# --------------------------------------------------
# 7. Iterating Through Dictionary
# --------------------------------------------------

print("\n7. Dictionary Iteration")

for key in employee:
    print(key, ":", employee[key])

print("\nIterating through key-value pairs")

for key, value in employee.items():
    print(f"{key} -> {value}")


# --------------------------------------------------
# 8. Checking Key Existence
# --------------------------------------------------

print("\n8. Key Existence")

if "name" in employee:
    print("Name key exists")

if "age" not in employee:
    print("Age key does not exist")


# --------------------------------------------------
# 9. Dictionary Length
# --------------------------------------------------

print("\n9. Dictionary Length")

print("Number of key-value pairs:", len(employee))


# --------------------------------------------------
# 10. Nested Dictionary
# --------------------------------------------------

print("\n10. Nested Dictionary")

system = {
    "cpu": {
        "model": "ARM Cortex-A72",
        "cores": 4
    },
    "memory": {
        "ram": "4GB",
        "type": "LPDDR4"
    }
}

print("CPU Model:", system["cpu"]["model"])
print("RAM:", system["memory"]["ram"])


# --------------------------------------------------
# 11. Dictionary Comprehension
# --------------------------------------------------

print("\n11. Dictionary Comprehension")

squares = {x: x * x for x in range(1, 6)}

print(squares)


# --------------------------------------------------
# 12. Copying Dictionary
# --------------------------------------------------

print("\n12. Dictionary Copy")

original = {"a": 10, "b": 20}

shallow_copy = original.copy()

shallow_copy["a"] = 100

print("Original:", original)
print("Copy:", shallow_copy)


# --------------------------------------------------
# 13. Clearing Dictionary
# --------------------------------------------------

print("\n13. Dictionary Clear")

temporary = {"x": 1, "y": 2}

temporary.clear()

print("After clear:", temporary)


# --------------------------------------------------
# 14. Dictionary Characteristics
# --------------------------------------------------

print("\n14. Dictionary Characteristics")

print("Mutable              : Yes")
print("Insertion Ordered    : Yes")
print("Duplicate Keys       : No")
print("Duplicate Values     : Yes")
print("Keys must be hashable: Yes")
print("Values can be mutable: Yes")


# --------------------------------------------------
# 15. Time Complexity
# --------------------------------------------------

print("\n15. Average Time Complexity")

print("Access       : O(1)")
print("Insert       : O(1)")
print("Update       : O(1)")
print("Delete       : O(1)")
print("Search       : O(1) for key lookup")
print("Iteration    : O(n)")

print("\nDictionary practice completed.")

# --------------------------------------------------
# Important concepts to understand
# Operation	Average time complexity
# Access by key	O(1)
# Insert	O(1)
# Update	O(1)
# Delete	O(1)
# Search by key	O(1)
# Iterate	O(n)

# --------------------------------------------------

