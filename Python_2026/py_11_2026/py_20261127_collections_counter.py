"""
File    : py_20261127_collections_counter.py
Date    : 2026-11-27
Module  : collections
Topic   : Counter

Description:
    Counter is a dictionary subclass used for frequency counting.

    Keys   : Elements being counted.
    Values : Number of occurrences.

    Internally uses dictionary/hash-table behaviour.
"""

from collections import Counter


# --------------------------------------------------
# 1. Counter Creation
# --------------------------------------------------

print("\n1. Counter Creation")

data = [10, 20, 10, 30, 20, 10, 40]

frequency = Counter(data)

print("Original data:", data)
print("Counter:", frequency)


# --------------------------------------------------
# 2. Counting Characters
# --------------------------------------------------

print("\n2. Counting Characters")

text = "embedded systems engineering"

char_count = Counter(text)

print("Text:", text)
print("Character frequency:", char_count)


# --------------------------------------------------
# 3. Counting Words
# --------------------------------------------------

print("\n3. Counting Words")

sentence = "linux kernel linux driver embedded linux"

word_count = Counter(sentence.split())

print("Word frequency:", word_count)


# --------------------------------------------------
# 4. Accessing Elements
# --------------------------------------------------

print("\n4. Accessing Elements")

print("Count of linux:", word_count["linux"])
print("Count of kernel:", word_count["kernel"])

# Missing keys return zero.
print("Count of python:", word_count["python"])


# --------------------------------------------------
# 5. Updating Counter
# --------------------------------------------------

print("\n5. Updating Counter")

word_count.update(["linux", "python", "linux"])

print("After update:", word_count)


# --------------------------------------------------
# 6. Subtracting Counts
# --------------------------------------------------

print("\n6. Subtracting Counts")

word_count.subtract(["linux", "kernel"])

print("After subtraction:", word_count)

# subtract() can produce zero or negative counts.


# --------------------------------------------------
# 7. Most Common Elements
# --------------------------------------------------

print("\n7. Most Common Elements")

events = [
    "interrupt",
    "page_fault",
    "interrupt",
    "context_switch",
    "interrupt",
    "page_fault",
    "interrupt"
]

event_count = Counter(events)

print("Event counts:", event_count)

print("Most common:", event_count.most_common(1))
print("Top two:", event_count.most_common(2))
print("All sorted by frequency:",
      event_count.most_common())


# --------------------------------------------------
# 8. Elements Method
# --------------------------------------------------

print("\n8. Elements Method")

numbers = Counter({
    "CPU": 3,
    "RAM": 2,
    "DISK": 1
})

print("Counter:", numbers)
print("Expanded elements:", list(numbers.elements()))

# elements() ignores zero and negative counts.


# --------------------------------------------------
# 9. Total Count
# --------------------------------------------------

print("\n9. Total Count")

print("Total occurrences:", numbers.total())


# --------------------------------------------------
# 10. Counter Arithmetic
# --------------------------------------------------

print("\n10. Counter Arithmetic")

counter_a = Counter(A=4, B=3, C=2)
counter_b = Counter(A=2, B=1, D=5)

print("Counter A:", counter_a)
print("Counter B:", counter_b)

print("Addition:", counter_a + counter_b)
print("Subtraction:", counter_a - counter_b)
print("Intersection:", counter_a & counter_b)
print("Union:", counter_a | counter_b)


# --------------------------------------------------
# 11. Negative and Zero Counts
# --------------------------------------------------

print("\n11. Negative and Zero Counts")

counter = Counter(A=5, B=0, C=-2)

print("Original:", counter)

print("Positive counts:", +counter)
print("Negative counts:", -counter)


# --------------------------------------------------
# 12. Deleting Counter Elements
# --------------------------------------------------

print("\n12. Deleting Elements")

counter = Counter(A=5, B=3, C=2)

del counter["B"]

print("After deletion:", counter)


# --------------------------------------------------
# 13. Clearing Counter
# --------------------------------------------------

print("\n13. Clearing Counter")

counter.clear()

print("After clear:", counter)


# --------------------------------------------------
# 14. Practical Example: Linux Log Analysis
# --------------------------------------------------

print("\n14. Linux Log Analysis")

logs = [
    "INFO",
    "ERROR",
    "WARNING",
    "INFO",
    "ERROR",
    "INFO",
    "CRITICAL",
    "ERROR",
    "WARNING"
]

log_frequency = Counter(logs)

print("Log statistics:", log_frequency)

print("Total ERROR:", log_frequency["ERROR"])
print("Total WARNING:", log_frequency["WARNING"])
print("Most frequent log:", log_frequency.most_common(1))


# --------------------------------------------------
# 15. Practical Example: Interrupt Statistics
# --------------------------------------------------

print("\n15. Interrupt Statistics")

interrupts = [
    "IRQ_TIMER",
    "IRQ_UART",
    "IRQ_TIMER",
    "IRQ_GPIO",
    "IRQ_TIMER",
    "IRQ_UART",
    "IRQ_TIMER"
]

irq_count = Counter(interrupts)

print("Interrupt statistics:")

for irq, count in irq_count.items():
    print(f"{irq}: {count}")


# --------------------------------------------------
# 16. Counter Characteristics
# --------------------------------------------------

print("\n16. Counter Characteristics")

print("Dictionary subclass       : Yes")
print("Frequency counting        : Yes")
print("Missing key returns zero  : Yes")
print("Zero counts allowed       : Yes")
print("Negative counts allowed   : Yes")
print("Insertion ordered         : Yes")
print("Mutable                   : Yes")


# --------------------------------------------------
# 17. Time Complexity
# --------------------------------------------------

print("\n17. Average Time Complexity")

print("Single key lookup  : O(1)")
print("Single update      : O(1)")
print("Counting n items   : O(n) average")
print("Most common        : O(n log k) typical")
print("Iteration          : O(k)")

# n = number of input elements
# k = number of unique elements

print("\nCounter practice completed.")

# --------------------------------------------------
# Notes:

'''
Important Counter methods:

Method : Purpose

Counter() : Create a counter
update() : Add counts
subtract() : Subtract counts
most_common() : Find highest-frequency elements
elements() : Return elements repeated by their positive counts
total() : Sum all counts
clear() : Remove all entries

# --------------------------------------------------
Practical applications:

Embedded Linux applications

- Count interrupt occurrences.
- Analyse kernel log severity.
- Identify frequently occurring error codes.
- Analyse packet types received by a network interface.
- Monitor device event frequencies.

'''


# --------------------------------------------------
# Output:

'''
1. Counter Creation
Original data: [10, 20, 10, 30, 20, 10, 40]
Counter: Counter({10: 3, 20: 2, 30: 1, 40: 1})

2. Counting Characters
Text: embedded systems engineering
Character frequency: Counter({'e': 7, 'd': 3, 's': 3, 'n': 3, 'm': 2, ' ': 2, 'g': 2, 'i': 2, 'b': 1, 'y': 1, 't': 1, 'r': 1})

3. Counting Words
Word frequency: Counter({'linux': 3, 'kernel': 1, 'driver': 1, 'embedded': 1})

4. Accessing Elements
Count of linux: 3
Count of kernel: 1
Count of python: 0

5. Updating Counter
After update: Counter({'linux': 5, 'kernel': 1, 'driver': 1, 'embedded': 1, 'python': 1})

6. Subtracting Counts
After subtraction: Counter({'linux': 4, 'driver': 1, 'embedded': 1, 'python': 1, 'kernel': 0})

7. Most Common Elements
Event counts: Counter({'interrupt': 4, 'page_fault': 2, 'context_switch': 1})
Most common: [('interrupt', 4)]
Top two: [('interrupt', 4), ('page_fault', 2)]
All sorted by frequency: [('interrupt', 4), ('page_fault', 2), ('context_switch', 1)]

8. Elements Method
Counter: Counter({'CPU': 3, 'RAM': 2, 'DISK': 1})
Expanded elements: ['CPU', 'CPU', 'CPU', 'RAM', 'RAM', 'DISK']

9. Total Count
Total occurrences: 6

10. Counter Arithmetic
Counter A: Counter({'A': 4, 'B': 3, 'C': 2})
Counter B: Counter({'D': 5, 'A': 2, 'B': 1})
Addition: Counter({'A': 6, 'D': 5, 'B': 4, 'C': 2})
Subtraction: Counter({'A': 2, 'B': 2, 'C': 2})
Intersection: Counter({'A': 2, 'B': 1})
Union: Counter({'D': 5, 'A': 4, 'B': 3, 'C': 2})

11. Negative and Zero Counts
Original: Counter({'A': 5, 'B': 0, 'C': -2})
Positive counts: Counter({'A': 5})
Negative counts: Counter({'C': 2})

12. Deleting Elements
After deletion: Counter({'A': 5, 'C': 2})

13. Clearing Counter
After clear: Counter()

14. Linux Log Analysis
Log statistics: Counter({'INFO': 3, 'ERROR': 3, 'WARNING': 2, 'CRITICAL': 1})
Total ERROR: 3
Total WARNING: 2
Most frequent log: [('INFO', 3)]

15. Interrupt Statistics
Interrupt statistics:
IRQ_TIMER: 4
IRQ_UART: 2
IRQ_GPIO: 1

16. Counter Characteristics
Dictionary subclass       : Yes
Frequency counting        : Yes
Missing key returns zero  : Yes
Zero counts allowed       : Yes
Negative counts allowed   : Yes
Insertion ordered         : Yes
Mutable                   : Yes

17. Average Time Complexity
Single key lookup  : O(1)
Single update      : O(1)
Counting n items   : O(n) average
Most common        : O(n log k) typical
Iteration          : O(k)

Counter practice completed.

'''

