"""
File    : py_20261127_built_in_set.py
Date    : 2026-11-27
Topic   : Python Built-in Data Structure - Set

Description:
    A set stores unique elements.
    It is mutable, unordered and uses hashing.
    Elements must be hashable.
"""

# --------------------------------------------------
# 1. Set Creation
# --------------------------------------------------

print("\n1. Set Creation")

numbers = {10, 20, 30, 40, 50}
print("Numbers:", numbers)

# Duplicate elements are automatically removed
duplicates = {10, 20, 10, 30, 20}
print("Duplicates removed:", duplicates)

# Empty set
empty_set = set()
print("Empty set:", empty_set)

# Note: {} creates an empty dictionary, not a set
empty_dict = {}
print("Empty dictionary:", empty_dict)


# --------------------------------------------------
# 2. Adding Elements
# --------------------------------------------------

print("\n2. Adding Elements")

numbers.add(60)
print("After add:", numbers)

# Adding an existing element has no effect
numbers.add(20)
print("After adding duplicate:", numbers)

# Add multiple elements
numbers.update([70, 80, 90])
print("After update:", numbers)


# --------------------------------------------------
# 3. Removing Elements
# --------------------------------------------------

print("\n3. Removing Elements")

numbers.remove(30)
print("After remove:", numbers)

# discard() does not raise an error if absent
numbers.discard(100)
print("After discard:", numbers)

# pop() removes and returns an arbitrary element
removed = numbers.pop()
print("Popped element:", removed)
print("After pop:", numbers)


# --------------------------------------------------
# 4. Searching Elements
# --------------------------------------------------

print("\n4. Searching Elements")

if 20 in numbers:
    print("20 exists in the set")

if 100 not in numbers:
    print("100 does not exist in the set")


# --------------------------------------------------
# 5. Set Length
# --------------------------------------------------

print("\n5. Set Length")

print("Number of elements:", len(numbers))


# --------------------------------------------------
# 6. Iterating Through Set
# --------------------------------------------------

print("\n6. Set Iteration")

for value in numbers:
    print(value)

# Set iteration order is not guaranteed.


# --------------------------------------------------
# 7. Union Operation
# --------------------------------------------------

print("\n7. Union")

set_a = {10, 20, 30, 40}
set_b = {30, 40, 50, 60}

print("Set A:", set_a)
print("Set B:", set_b)

print("Union:", set_a | set_b)
print("Union using method:", set_a.union(set_b))


# --------------------------------------------------
# 8. Intersection Operation
# --------------------------------------------------

print("\n8. Intersection")

print("Intersection:", set_a & set_b)
print("Intersection using method:",
      set_a.intersection(set_b))


# --------------------------------------------------
# 9. Difference Operation
# --------------------------------------------------

print("\n9. Difference")

print("A - B:", set_a - set_b)
print("B - A:", set_b - set_a)


# --------------------------------------------------
# 10. Symmetric Difference
# --------------------------------------------------

print("\n10. Symmetric Difference")

print("Symmetric difference:",
      set_a ^ set_b)


# --------------------------------------------------
# 11. Subset and Superset
# --------------------------------------------------

print("\n11. Subset and Superset")

small = {10, 20}
large = {10, 20, 30, 40}

print("Small is subset:", small.issubset(large))
print("Large is superset:", large.issuperset(small))


# --------------------------------------------------
# 12. Disjoint Sets
# --------------------------------------------------

print("\n12. Disjoint Sets")

set_c = {1, 2, 3}
set_d = {4, 5, 6}

print("Are disjoint:", set_c.isdisjoint(set_d))


# --------------------------------------------------
# 13. Frozen Set
# --------------------------------------------------

print("\n13. Frozen Set")

fixed_numbers = frozenset([10, 20, 30, 40])

print("Frozen set:", fixed_numbers)

# Frozen sets are immutable.
# fixed_numbers.add(50)  # Raises AttributeError


# --------------------------------------------------
# 14. Set Comprehension
# --------------------------------------------------

print("\n14. Set Comprehension")

squares = {x * x for x in range(1, 6)}

print("Squares:", squares)


# --------------------------------------------------
# 15. Removing Duplicates from a List
# --------------------------------------------------

print("\n15. Removing Duplicates")

data = [10, 20, 10, 30, 20, 40, 30]

unique_data = set(data)

print("Original list:", data)
print("Unique elements:", unique_data)


# --------------------------------------------------
# 16. Set Copy
# --------------------------------------------------

print("\n16. Set Copy")

original = {10, 20, 30}

copied = original.copy()
copied.add(40)

print("Original:", original)
print("Copied:", copied)


# --------------------------------------------------
# 17. Clearing a Set
# --------------------------------------------------

print("\n17. Clearing Set")

temporary = {10, 20, 30}

temporary.clear()

print("After clear:", temporary)


# --------------------------------------------------
# 18. Set Characteristics
# --------------------------------------------------

print("\n18. Set Characteristics")

print("Ordered              : No guaranteed order")
print("Mutable              : Yes")
print("Duplicate elements   : No")
print("Indexed access       : No")
print("Hash table           : Yes")
print("Elements hashable    : Yes")


# --------------------------------------------------
# 19. Time Complexity
# --------------------------------------------------

print("\n19. Average Time Complexity")

print("Add          : O(1)")
print("Remove       : O(1)")
print("Search       : O(1)")
print("Union        : O(len(A) + len(B))")
print("Intersection : O(min(len(A), len(B)))")
print("Difference   : O(len(A))")
print("Iteration    : O(n)")

print("\nSet practice completed.")


# Concept : Explanation

# Hash function : Calculates a hash for an element
# Hash table : Organises elements using hashes
# Collision : Two elements can have the same hash
# Uniqueness : Equality checking prevents duplicate elements
# Resizing : Table capacity changes as elements are added


# --------------------------------------------------
# Output:

'''

1. Set Creation
Numbers: {50, 20, 40, 10, 30}
Duplicates removed: {10, 20, 30}
Empty set: set()
Empty dictionary: {}

2. Adding Elements
After add: {50, 20, 40, 10, 60, 30}
After adding duplicate: {50, 20, 40, 10, 60, 30}
After update: {70, 10, 80, 20, 90, 30, 40, 50, 60}

3. Removing Elements
After remove: {70, 10, 80, 20, 90, 40, 50, 60}
After discard: {70, 10, 80, 20, 90, 40, 50, 60}
Popped element: 70
After pop: {10, 80, 20, 90, 40, 50, 60}

4. Searching Elements
20 exists in the set
100 does not exist in the set

5. Set Length
Number of elements: 7

6. Set Iteration
10
80
20
90
40
50
60

7. Union
Set A: {40, 10, 20, 30}
Set B: {40, 50, 60, 30}
Union: {40, 10, 50, 20, 60, 30}
Union using method: {40, 10, 50, 20, 60, 30}

8. Intersection
Intersection: {40, 30}
Intersection using method: {40, 30}

9. Difference
A - B: {10, 20}
B - A: {50, 60}

10. Symmetric Difference
Symmetric difference: {10, 50, 20, 60}

11. Subset and Superset
Small is subset: True
Large is superset: True

12. Disjoint Sets
Are disjoint: True

13. Frozen Set
Frozen set: frozenset({40, 10, 20, 30})

14. Set Comprehension
Squares: {1, 4, 9, 16, 25}

15. Removing Duplicates
Original list: [10, 20, 10, 30, 20, 40, 30]
Unique elements: {40, 10, 20, 30}

16. Set Copy
Original: {10, 20, 30}
Copied: {40, 10, 20, 30}

17. Clearing Set
After clear: set()

18. Set Characteristics
Ordered              : No guaranteed order
Mutable              : Yes
Duplicate elements   : No
Indexed access       : No
Hash table           : Yes
Elements hashable    : Yes

19. Average Time Complexity
Add          : O(1)
Remove       : O(1)
Search       : O(1)
Union        : O(len(A) + len(B))
Intersection : O(min(len(A), len(B)))
Difference   : O(len(A))
Iteration    : O(n)

Set practice completed.

'''
