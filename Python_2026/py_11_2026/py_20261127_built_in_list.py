"""
File    : py_20261127_built_in_list.py
Date    : 2026-11-27
Topic   : Python Built-in Data Structure - List

Description:
    A list is an ordered, mutable collection.
    It supports duplicate elements and heterogeneous data types.
"""

# --------------------------------------------------
# 1. List Creation
# --------------------------------------------------

print("\n1. List Creation")

numbers = [10, 20, 30, 40, 50]
print("Numbers:", numbers)

# Empty list
empty_list = []
print("Empty list:", empty_list)

# Mixed data types
mixed = [10, 20.5, "Python", True]
print("Mixed list:", mixed)

# Nested list
matrix = [[1, 2], [3, 4]]
print("Nested list:", matrix)


# --------------------------------------------------
# 2. Accessing Elements
# --------------------------------------------------

print("\n2. Accessing Elements")

print("First element:", numbers[0])
print("Third element:", numbers[2])
print("Last element:", numbers[-1])
print("Second last:", numbers[-2])


# --------------------------------------------------
# 3. List Slicing
# --------------------------------------------------

print("\n3. List Slicing")

print("First three:", numbers[0:3])
print("From index 2:", numbers[2:])
print("Last two:", numbers[-2:])
print("Reverse:", numbers[::-1])


# --------------------------------------------------
# 4. Adding Elements
# --------------------------------------------------

print("\n4. Adding Elements")

numbers.append(60)
print("After append:", numbers)

numbers.insert(0, 5)
print("After insert:", numbers)

numbers.extend([70, 80, 90])
print("After extend:", numbers)


# --------------------------------------------------
# 5. Updating Elements
# --------------------------------------------------

print("\n5. Updating Elements")

numbers[0] = 1
print("After updating index 0:", numbers)


# --------------------------------------------------
# 6. Removing Elements
# --------------------------------------------------

print("\n6. Removing Elements")

numbers.remove(30)
print("After remove:", numbers)

removed = numbers.pop()
print("Popped element:", removed)
print("After pop:", numbers)

del numbers[0]
print("After del:", numbers)


# --------------------------------------------------
# 7. Searching Elements
# --------------------------------------------------

print("\n7. Searching Elements")

values = [10, 20, 30, 20, 40]

print("Index of 30:", values.index(30))
print("Count of 20:", values.count(20))

if 40 in values:
    print("40 exists in the list")


# --------------------------------------------------
# 8. Iterating Through List
# --------------------------------------------------

print("\n8. List Iteration")

for value in values:
    print(value)

print("\nUsing enumerate")

for index, value in enumerate(values):
    print(f"Index: {index}, Value: {value}")


# --------------------------------------------------
# 9. Sorting and Reversing
# --------------------------------------------------

print("\n9. Sorting and Reversing")

data = [50, 10, 40, 20, 30]

data.sort()
print("Ascending:", data)

data.sort(reverse=True)
print("Descending:", data)

data.reverse()
print("Reversed:", data)


# --------------------------------------------------
# 10. List Comprehension
# --------------------------------------------------

print("\n10. List Comprehension")

squares = [x * x for x in range(1, 6)]
print("Squares:", squares)

even_numbers = [x for x in range(1, 11) if x % 2 == 0]
print("Even numbers:", even_numbers)


# --------------------------------------------------
# 11. Copying Lists
# --------------------------------------------------

print("\n11. List Copy")

original = [10, 20, 30]

shallow_copy = original.copy()
shallow_copy[0] = 100

print("Original:", original)
print("Copy:", shallow_copy)


# --------------------------------------------------
# 12. Nested Lists and Shallow Copy
# --------------------------------------------------

print("\n12. Nested List Copy")

original_matrix = [[1, 2], [3, 4]]

copied_matrix = original_matrix.copy()

copied_matrix[0][0] = 999

print("Original:", original_matrix)
print("Copied:", copied_matrix)

# Notice that the nested list is shared.


# --------------------------------------------------
# 13. Deep Copy
# --------------------------------------------------

print("\n13. Deep Copy")

import copy

original_matrix = [[1, 2], [3, 4]]

deep_copy = copy.deepcopy(original_matrix)

deep_copy[0][0] = 999

print("Original:", original_matrix)
print("Deep copy:", deep_copy)


# --------------------------------------------------
# 14. List Length and Memory
# --------------------------------------------------

print("\n14. List Length and Memory")

sample = [10, 20, 30, 40]

print("Number of elements:", len(sample))
print("Memory occupied by list object:", sample.__sizeof__(), "bytes")


# --------------------------------------------------
# 15. Clearing a List
# --------------------------------------------------

print("\n15. Clearing List")

temporary = [10, 20, 30]

temporary.clear()

print("After clear:", temporary)


# --------------------------------------------------
# 16. List Characteristics
# --------------------------------------------------

print("\n16. List Characteristics")

print("Ordered              : Yes")
print("Mutable              : Yes")
print("Duplicate elements   : Yes")
print("Mixed data types     : Yes")
print("Dynamic resizing     : Yes")
print("Indexed access       : Yes")


# --------------------------------------------------
# 17. Time Complexity
# --------------------------------------------------

print("\n17. Average Time Complexity")

print("Access by index : O(1)")
print("Append          : O(1) amortised")
print("Insert          : O(n)")
print("Delete          : O(n)")
print("Search          : O(n)")
print("Sort            : O(n log n)")
print("Iteration       : O(n)")

print("\nList practice completed.")


# Python lists are implemented as dynamic arrays 
# of object references.

# Concept : Explanation

# Size : Number of elements currently stored
# Capacity : Allocated space for element references
# Dynamic resizing : Allocates additional space as needed
# Indexing : Direct access using an index
# Reference : List elements point to Python objects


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


'''

