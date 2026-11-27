"""
File    : py_20261127_built_in_tuple.py
Date    : 2026-11-27
Topic   : Python Built-in Data Structure - Tuple

Description:
    A tuple is an ordered, immutable collection.
    It allows duplicate elements and mixed data types.
    Elements can be accessed using indexing and slicing.
"""

# --------------------------------------------------
# 1. Tuple Creation
# --------------------------------------------------

print("\n1. Tuple Creation")

numbers = (10, 20, 30, 40, 50)
print("Numbers:", numbers)

# Empty tuple
empty_tuple = ()
print("Empty tuple:", empty_tuple)

# Single element tuple
single = (10,)
print("Single element tuple:", single)

# Without parentheses
values = 10, 20, 30
print("Tuple without parentheses:", values)

# Mixed data types
mixed = (10, 20.5, "Python", True)
print("Mixed tuple:", mixed)

# Nested tuple
nested = ((1, 2), (3, 4))
print("Nested tuple:", nested)

# tuple() constructor
constructed = tuple([10, 20, 30])
print("Constructed tuple:", constructed)


# --------------------------------------------------
# 2. Accessing Elements
# --------------------------------------------------

print("\n2. Accessing Elements")

print("First element:", numbers[0])
print("Third element:", numbers[2])
print("Last element:", numbers[-1])
print("Second last:", numbers[-2])


# --------------------------------------------------
# 3. Tuple Slicing
# --------------------------------------------------

print("\n3. Tuple Slicing")

print("First three:", numbers[0:3])
print("From index 2:", numbers[2:])
print("Last two:", numbers[-2:])
print("Reverse:", numbers[::-1])


# --------------------------------------------------
# 4. Tuple Immutability
# --------------------------------------------------

print("\n4. Tuple Immutability")

immutable_tuple = (10, 20, 30)

print("Original tuple:", immutable_tuple)

# Tuple elements cannot be reassigned.
# immutable_tuple[0] = 100
# Uncommenting this line raises TypeError.


# --------------------------------------------------
# 5. Tuple with Mutable Elements
# --------------------------------------------------

print("\n5. Tuple with Mutable Elements")

data = (10, [20, 30], 40)

print("Original:", data)

# The tuple cannot be reassigned,
# but its contained list can be modified.
data[1].append(50)

print("After modifying nested list:", data)


# --------------------------------------------------
# 6. Tuple Operations
# --------------------------------------------------

print("\n6. Tuple Operations")

tuple_a = (10, 20, 30)
tuple_b = (40, 50)

print("Concatenation:", tuple_a + tuple_b)
print("Repetition:", tuple_a * 2)


# --------------------------------------------------
# 7. Searching Elements
# --------------------------------------------------

print("\n7. Searching Elements")

values = (10, 20, 30, 20, 40)

print("Index of 30:", values.index(30))
print("Count of 20:", values.count(20))

if 40 in values:
    print("40 exists in tuple")


# --------------------------------------------------
# 8. Iterating Through Tuple
# --------------------------------------------------

print("\n8. Tuple Iteration")

for value in numbers:
    print(value)

print("\nUsing enumerate")

for index, value in enumerate(numbers):
    print(f"Index: {index}, Value: {value}")


# --------------------------------------------------
# 9. Tuple Length
# --------------------------------------------------

print("\n9. Tuple Length")

print("Number of elements:", len(numbers))


# --------------------------------------------------
# 10. Tuple Unpacking
# --------------------------------------------------

print("\n10. Tuple Unpacking")

employee = ("Alex", 101, "Embedded Systems")

name, employee_id, department = employee

print("Name:", name)
print("Employee ID:", employee_id)
print("Department:", department)


# --------------------------------------------------
# 11. Extended Unpacking
# --------------------------------------------------

print("\n11. Extended Unpacking")

values = (10, 20, 30, 40, 50)

first, *middle, last = values

print("First:", first)
print("Middle:", middle)
print("Last:", last)


# --------------------------------------------------
# 12. Tuple Comprehension Concept
# --------------------------------------------------

print("\n12. Generator Expression")

# Parentheses with a comprehension create a generator,
# not a tuple.

squares_generator = (x * x for x in range(1, 6))

print("Generator object:", squares_generator)

squares_tuple = tuple(squares_generator)

print("Tuple of squares:", squares_tuple)


# --------------------------------------------------
# 13. Tuple Copy and Reference
# --------------------------------------------------

print("\n13. Tuple Copy")

original = (10, 20, 30)

copied = tuple(original)

print("Original:", original)
print("Copied:", copied)
print("Same object:", original is copied)

# Immutable tuples may be reused by Python.


# --------------------------------------------------
# 14. Tuple Conversion
# --------------------------------------------------

print("\n14. Tuple Conversion")

list_data = [10, 20, 30]
set_data = {40, 50, 60}

print("List to tuple:", tuple(list_data))
print("Set to tuple:", tuple(set_data))


# --------------------------------------------------
# 15. Tuple Characteristics
# --------------------------------------------------

print("\n15. Tuple Characteristics")

print("Ordered              : Yes")
print("Mutable              : No")
print("Duplicate elements   : Yes")
print("Mixed data types     : Yes")
print("Indexed access       : Yes")
print("Hashable             : Depends on elements")


# --------------------------------------------------
# 16. Time Complexity
# --------------------------------------------------

print("\n16. Average Time Complexity")

print("Access by index : O(1)")
print("Search          : O(n)")
print("Count           : O(n)")
print("Index           : O(n)")
print("Iteration       : O(n)")
print("Concatenation   : O(n + m)")

print("\nTuple practice completed.")


# Property : List : Tuple
# Mutability : Mutable : Immutable
# Dynamic resizing : Yes : No
# Indexing : O(1) : O(1)
# Append : Supported : Not supported
# Duplicate elements : Allowed : Allowed
# Hashable : No : Depends on elements

# --------------------------------------------------
# Output:

'''

1. Tuple Creation
Numbers: (10, 20, 30, 40, 50)
Empty tuple: ()
Single element tuple: (10,)
Tuple without parentheses: (10, 20, 30)
Mixed tuple: (10, 20.5, 'Python', True)
Nested tuple: ((1, 2), (3, 4))
Constructed tuple: (10, 20, 30)

2. Accessing Elements
First element: 10
Third element: 30
Last element: 50
Second last: 40

3. Tuple Slicing
First three: (10, 20, 30)
From index 2: (30, 40, 50)
Last two: (40, 50)
Reverse: (50, 40, 30, 20, 10)

4. Tuple Immutability
Original tuple: (10, 20, 30)

5. Tuple with Mutable Elements
Original: (10, [20, 30], 40)
After modifying nested list: (10, [20, 30, 50], 40)

6. Tuple Operations
Concatenation: (10, 20, 30, 40, 50)
Repetition: (10, 20, 30, 10, 20, 30)

7. Searching Elements
Index of 30: 2
Count of 20: 2
40 exists in tuple

8. Tuple Iteration
10
20
30
40
50

Using enumerate
Index: 0, Value: 10
Index: 1, Value: 20
Index: 2, Value: 30
Index: 3, Value: 40
Index: 4, Value: 50

9. Tuple Length
Number of elements: 5

10. Tuple Unpacking
Name: Alex
Employee ID: 101
Department: Embedded Systems

11. Extended Unpacking
First: 10
Middle: [20, 30, 40]
Last: 50

12. Generator Expression
Generator object: <generator object <genexpr> at 0xffffaa4bb9f0>
Tuple of squares: (1, 4, 9, 16, 25)

13. Tuple Copy
Original: (10, 20, 30)
Copied: (10, 20, 30)
Same object: True

14. Tuple Conversion
List to tuple: (10, 20, 30)
Set to tuple: (40, 50, 60)

15. Tuple Characteristics
Ordered              : Yes
Mutable              : No
Duplicate elements   : Yes
Mixed data types     : Yes
Indexed access       : Yes
Hashable             : Depends on elements

16. Average Time Complexity
Access by index : O(1)
Search          : O(n)
Count           : O(n)
Index           : O(n)
Iteration       : O(n)
Concatenation   : O(n + m)

Tuple practice completed.
'''

