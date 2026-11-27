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
# Output:

'''
1. List Creation
Numbers: [10, 20, 30, 40, 50]
Empty list: []
Mixed list: [10, 20.5, 'Python', True]
Nested list: [[1, 2], [3, 4]]

2. Accessing Elements
First element: 10
Third element: 30
Last element: 50
Second last: 40

3. List Slicing
First three: [10, 20, 30]
From index 2: [30, 40, 50]
Last two: [40, 50]
Reverse: [50, 40, 30, 20, 10]

4. Adding Elements
After append: [10, 20, 30, 40, 50, 60]
After insert: [5, 10, 20, 30, 40, 50, 60]
After extend: [5, 10, 20, 30, 40, 50, 60, 70, 80, 90]

5. Updating Elements
After updating index 0: [1, 10, 20, 30, 40, 50, 60, 70, 80, 90]

6. Removing Elements
After remove: [1, 10, 20, 40, 50, 60, 70, 80, 90]
Popped element: 90
After pop: [1, 10, 20, 40, 50, 60, 70, 80]
After del: [10, 20, 40, 50, 60, 70, 80]

7. Searching Elements
Index of 30: 2
Count of 20: 2
40 exists in the list

8. List Iteration
10
20
30
20
40

Using enumerate
Index: 0, Value: 10
Index: 1, Value: 20
Index: 2, Value: 30
Index: 3, Value: 20
Index: 4, Value: 40

9. Sorting and Reversing
Ascending: [10, 20, 30, 40, 50]
Descending: [50, 40, 30, 20, 10]
Reversed: [10, 20, 30, 40, 50]

10. List Comprehension
Squares: [1, 4, 9, 16, 25]
Even numbers: [2, 4, 6, 8, 10]

11. List Copy
Original: [10, 20, 30]
Copy: [100, 20, 30]

12. Nested List Copy
Original: [[999, 2], [3, 4]]
Copied: [[999, 2], [3, 4]]

13. Deep Copy
Original: [[1, 2], [3, 4]]
Deep copy: [[999, 2], [3, 4]]

14. List Length and Memory
Number of elements: 4
Memory occupied by list object: 72 bytes

15. Clearing List
After clear: []

16. List Characteristics
Ordered              : Yes
Mutable              : Yes
Duplicate elements   : Yes
Mixed data types     : Yes
Dynamic resizing     : Yes
Indexed access       : Yes

17. Average Time Complexity
Access by index : O(1)
Append          : O(1) amortised
Insert          : O(n)
Delete          : O(n)
Search          : O(n)
Sort            : O(n log n)
Iteration       : O(n)

List practice completed.
exin@exin-desktop:~/Workspace/Python/Python_2026/py_11_2026$ python3 py_20261127_built_in_dict.py

1. Dictionary Creation
{'id': 101, 'name': 'Alex', 'department': 'Embedded Systems', 'salary': 75000}

2. Accessing Elements
Employee ID: 101
Employee Name: Alex
Age: None
Age: 30

3. Adding Elements
{'id': 101, 'name': 'Alex', 'department': 'Embedded Systems', 'salary': 75000, 'age': 30, 'location': 'Bengaluru'}

4. Updating Elements
{'id': 101, 'name': 'Alex', 'department': 'Linux Kernel', 'salary': 85000, 'age': 30, 'location': 'Bengaluru', 'experience': 5}

5. Removing Elements
Removed age: 30
{'id': 101, 'name': 'Alex', 'department': 'Linux Kernel', 'salary': 85000, 'experience': 5}

6. Dictionary Views
Keys: dict_keys(['id', 'name', 'department', 'salary', 'experience'])
Values: dict_values([101, 'Alex', 'Linux Kernel', 85000, 5])
Items: dict_items([('id', 101), ('name', 'Alex'), ('department', 'Linux Kernel'), ('salary', 85000), ('experience', 5)])

7. Dictionary Iteration
id : 101
name : Alex
department : Linux Kernel
salary : 85000
experience : 5

Iterating through key-value pairs
id -> 101
name -> Alex
department -> Linux Kernel
salary -> 85000
experience -> 5

8. Key Existence
Name key exists
Age key does not exist

9. Dictionary Length
Number of key-value pairs: 5

10. Nested Dictionary
CPU Model: ARM Cortex-A72
RAM: 4GB

11. Dictionary Comprehension
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

12. Dictionary Copy
Original: {'a': 10, 'b': 20}
Copy: {'a': 100, 'b': 20}

13. Dictionary Clear
After clear: {}

14. Dictionary Characteristics
Mutable              : Yes
Insertion Ordered    : Yes
Duplicate Keys       : No
Duplicate Values     : Yes
Keys must be hashable: Yes
Values can be mutable: Yes

15. Average Time Complexity
Access       : O(1)
Insert       : O(1)
Update       : O(1)
Delete       : O(1)
Search       : O(1) for key lookup
Iteration    : O(n)

Dictionary practice completed.

'''

