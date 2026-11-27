"""
Filename : py_20261127_collections_deque.py
Date     : 2026-11-27
Module   : collections
Topic    : deque (Double-Ended Queue)

Description:
    Demonstrates Python deque:
    - Creating a deque
    - append() and appendleft()
    - pop() and popleft()
    - extend() and extendleft()
    - Indexing and iteration
    - rotate()
    - maxlen (bounded deque)
    - Queue and stack operations
    - Practical embedded-system event buffer
"""

from collections import deque


def section(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


# ------------------------------------------------------------
# 1. Creating a deque
# ------------------------------------------------------------

section("1. CREATING A DEQUE")

empty_queue = deque()

numbers = deque([10, 20, 30, 40])

print("Empty deque:", empty_queue)
print("Numbers:", numbers)

print("Type:", type(numbers))


# ------------------------------------------------------------
# 2. append() - Insert at the right end
# ------------------------------------------------------------

section("2. APPEND")

queue = deque([10, 20, 30])

queue.append(40)

print("After append(40):", queue)


# ------------------------------------------------------------
# 3. appendleft() - Insert at the left end
# ------------------------------------------------------------

section("3. APPENDLEFT")

queue = deque([10, 20, 30])

queue.appendleft(5)

print("After appendleft(5):", queue)


# ------------------------------------------------------------
# 4. pop() - Remove from the right end
# ------------------------------------------------------------

section("4. POP")

queue = deque([10, 20, 30])

removed = queue.pop()

print("Removed:", removed)
print("Remaining:", queue)


# ------------------------------------------------------------
# 5. popleft() - Remove from the left end
# ------------------------------------------------------------

section("5. POPLEFT")

queue = deque([10, 20, 30])

removed = queue.popleft()

print("Removed:", removed)
print("Remaining:", queue)


# ------------------------------------------------------------
# 6. extend() - Add multiple elements at the right
# ------------------------------------------------------------

section("6. EXTEND")

queue = deque([10, 20])

queue.extend([30, 40, 50])

print("After extend():", queue)


# ------------------------------------------------------------
# 7. extendleft() - Add multiple elements at the left
# ------------------------------------------------------------

section("7. EXTENDLEFT")

queue = deque([10, 20])

queue.extendleft([1, 2, 3])

print("After extendleft():", queue)

# Important:
# extendleft() adds each element to the left.
# Therefore, the input order is reversed.


# ------------------------------------------------------------
# 8. Indexing
# ------------------------------------------------------------

section("8. INDEXING")

queue = deque([10, 20, 30, 40, 50])

print("First element:", queue[0])
print("Last element:", queue[-1])
print("Second element:", queue[1])

# Deque supports indexing, but middle indexing
# is slower than accessing either end.


# ------------------------------------------------------------
# 9. Slicing limitation
# ------------------------------------------------------------

section("9. SLICING")

queue = deque([10, 20, 30, 40, 50])

try:
    print(queue[1:4])
except TypeError as error:
    print("Slicing is not supported:", error)

# Convert to list if slicing is required.
print("Sliced list:", list(queue)[1:4])


# ------------------------------------------------------------
# 10. Iteration
# ------------------------------------------------------------

section("10. ITERATION")

queue = deque(["UART", "GPIO", "SPI", "I2C"])

for item in queue:
    print(item)


# ------------------------------------------------------------
# 11. rotate() - Rotate elements
# ------------------------------------------------------------

section("11. ROTATE")

queue = deque([10, 20, 30, 40, 50])

queue.rotate(1)

print("Rotate right by 1:", queue)

queue.rotate(-2)

print("Rotate left by 2:", queue)


# ------------------------------------------------------------
# 12. maxlen - Bounded deque
# ------------------------------------------------------------

section("12. BOUNDED DEQUE")

queue = deque(maxlen=3)

queue.append(10)
queue.append(20)
queue.append(30)

print("Before overflow:", queue)

queue.append(40)

print("After append(40):", queue)

# The oldest element is automatically discarded
# when a bounded deque is full and a new element
# is appended at the opposite end.


# ------------------------------------------------------------
# 13. maxlen with appendleft()
# ------------------------------------------------------------

section("13. BOUNDED DEQUE WITH APPENDLEFT")

queue = deque([10, 20, 30], maxlen=3)

queue.appendleft(5)

print("After appendleft(5):", queue)

# The rightmost element is discarded.


# ------------------------------------------------------------
# 14. Queue implementation (FIFO)
# ------------------------------------------------------------

section("14. QUEUE - FIFO")

# FIFO = First In, First Out

task_queue = deque()

task_queue.append("Task 1")
task_queue.append("Task 2")
task_queue.append("Task 3")

print("Queue:", task_queue)

while task_queue:
    task = task_queue.popleft()
    print("Processing:", task)

print("Queue after processing:", task_queue)


# ------------------------------------------------------------
# 15. Stack implementation (LIFO)
# ------------------------------------------------------------

section("15. STACK - LIFO")

# LIFO = Last In, First Out

stack = deque()

stack.append("Function A")
stack.append("Function B")
stack.append("Function C")

print("Stack:", stack)

while stack:
    function = stack.pop()
    print("Executing:", function)


# ------------------------------------------------------------
# 16. remove() and count()
# ------------------------------------------------------------

section("16. REMOVE AND COUNT")

queue = deque([10, 20, 30, 20, 40])

print("Count of 20:", queue.count(20))

queue.remove(20)

print("After remove(20):", queue)


# ------------------------------------------------------------
# 17. insert()
# ------------------------------------------------------------

section("17. INSERT")

queue = deque([10, 20, 40])

queue.insert(2, 30)

print("After insert(2, 30):", queue)


# ------------------------------------------------------------
# 18. reverse()
# ------------------------------------------------------------

section("18. REVERSE")

queue = deque([10, 20, 30, 40])

queue.reverse()

print("After reverse():", queue)


# ------------------------------------------------------------
# 19. copy()
# ------------------------------------------------------------

section("19. COPY")

original = deque([10, 20, 30])

copied = original.copy()

copied.append(40)

print("Original:", original)
print("Copied:", copied)


# ------------------------------------------------------------
# 20. Membership and length
# ------------------------------------------------------------

section("20. MEMBERSHIP AND LENGTH")

queue = deque(["UART", "SPI", "GPIO"])

print("UART exists:", "UART" in queue)
print("I2C exists:", "I2C" in queue)

print("Queue length:", len(queue))


# ------------------------------------------------------------
# 21. Clear
# ------------------------------------------------------------

section("21. CLEAR")

queue = deque([10, 20, 30])

queue.clear()

print("After clear():", queue)


# ------------------------------------------------------------
# 22. Practical example: Embedded event buffer
# ------------------------------------------------------------

section("22. EMBEDDED EVENT BUFFER")

# Keep only the latest five hardware events.
# Older events are discarded automatically.

event_buffer = deque(maxlen=5)

hardware_events = [
    "UART_RX",
    "GPIO_INTERRUPT",
    "SPI_TRANSFER",
    "TIMER_INTERRUPT",
    "I2C_ERROR",
    "UART_TX",
    "WATCHDOG_EVENT",
]

for event in hardware_events:
    event_buffer.append(event)
    print(f"Received: {event}")
    print("Current buffer:", list(event_buffer))

print("\nFinal event buffer:")

for event in event_buffer:
    print(event)


# ------------------------------------------------------------
# 23. Practical example: Sliding window
# ------------------------------------------------------------

section("23. SLIDING WINDOW")

# Maintain the latest three temperature readings.

temperature_window = deque(maxlen=3)

readings = [28.5, 29.0, 29.4, 30.1, 29.8]

for temperature in readings:
    temperature_window.append(temperature)

    average = sum(temperature_window) / len(temperature_window)

    print(
        f"New reading: {temperature} C | "
        f"Window: {list(temperature_window)} | "
        f"Average: {average:.2f} C"
    )


# ------------------------------------------------------------
# 24. Characteristics
# ------------------------------------------------------------

section("24. DEQUE CHARACTERISTICS")

print("""
1. deque means Double-Ended Queue.
2. It belongs to the collections module.
3. Efficient insertion at both ends.
4. Efficient removal from both ends.
5. Supports FIFO queue operations.
6. Supports LIFO stack operations.
7. Supports indexing, but not slicing.
8. Supports rotation using rotate().
9. Supports bounded storage using maxlen.
10. Useful for event buffers and sliding windows.
11. Implemented using a linked-block data structure.
12. Does not provide the full synchronization guarantees
    of queue.Queue for multi-threaded producer/consumer use.
""")


# ------------------------------------------------------------
# 25. Time complexity
# ------------------------------------------------------------

section("25. TIME COMPLEXITY")

print("""
Operation                  Complexity
--------------------------------------
append()                   O(1)
appendleft()               O(1)
pop()                      O(1)
popleft()                  O(1)
extend()                   O(k)
extendleft()               O(k)
Access at either end       O(1)
Middle indexing            O(n)
insert()                   O(n)
remove()                   O(n)
count()                    O(n)
index()                    O(n)
reverse()                  O(n)
copy()                     O(n)
Iteration                  O(n)
rotate()                   O(k)

Note:
    k is the number of elements processed.
    rotate() complexity depends on the effective
    rotation distance.
""")

print("\nEnd of deque demonstration.")


# ------------------------------------------------------------
'''
Notes:

Deque vs List
Operation	List	Deque
Add at right	O(1) amortized	O(1)
Remove at right	O(1)	O(1)
Add at left	O(n)	O(1)
Remove at left	O(n)	O(1)
Middle indexing	O(1)	O(n)

# ------------------------------------------------------------
Important embedded-system connection:

Imagine a device receiving hardware events:

- UART receive interrupt
- GPIO interrupt
- Timer interrupt
- SPI transfer completion
- Watchdog event

# ------------------------------------------------------------
Output:

=================================================================
1. CREATING A DEQUE
=================================================================
Empty deque: deque([])
Numbers: deque([10, 20, 30, 40])
Type: <class 'collections.deque'>

=================================================================
2. APPEND
=================================================================
After append(40): deque([10, 20, 30, 40])

=================================================================
3. APPENDLEFT
=================================================================
After appendleft(5): deque([5, 10, 20, 30])

=================================================================
4. POP
=================================================================
Removed: 30
Remaining: deque([10, 20])

=================================================================
5. POPLEFT
=================================================================
Removed: 10
Remaining: deque([20, 30])

=================================================================
6. EXTEND
=================================================================
After extend(): deque([10, 20, 30, 40, 50])

=================================================================
7. EXTENDLEFT
=================================================================
After extendleft(): deque([3, 2, 1, 10, 20])

=================================================================
8. INDEXING
=================================================================
First element: 10
Last element: 50
Second element: 20

=================================================================
9. SLICING
=================================================================
Slicing is not supported: sequence index must be integer, not 'slice'
Sliced list: [20, 30, 40]

=================================================================
10. ITERATION
=================================================================
UART
GPIO
SPI
I2C

=================================================================
11. ROTATE
=================================================================
Rotate right by 1: deque([50, 10, 20, 30, 40])
Rotate left by 2: deque([20, 30, 40, 50, 10])

=================================================================
12. BOUNDED DEQUE
=================================================================
Before overflow: deque([10, 20, 30], maxlen=3)
After append(40): deque([20, 30, 40], maxlen=3)

=================================================================
13. BOUNDED DEQUE WITH APPENDLEFT
=================================================================
After appendleft(5): deque([5, 10, 20], maxlen=3)

=================================================================
14. QUEUE - FIFO
=================================================================
Queue: deque(['Task 1', 'Task 2', 'Task 3'])
Processing: Task 1
Processing: Task 2
Processing: Task 3
Queue after processing: deque([])

=================================================================
15. STACK - LIFO
=================================================================
Stack: deque(['Function A', 'Function B', 'Function C'])
Executing: Function C
Executing: Function B
Executing: Function A

=================================================================
16. REMOVE AND COUNT
=================================================================
Count of 20: 2
After remove(20): deque([10, 30, 20, 40])

=================================================================
17. INSERT
=================================================================
After insert(2, 30): deque([10, 20, 30, 40])

=================================================================
18. REVERSE
=================================================================
After reverse(): deque([40, 30, 20, 10])

=================================================================
19. COPY
=================================================================
Original: deque([10, 20, 30])
Copied: deque([10, 20, 30, 40])

=================================================================
20. MEMBERSHIP AND LENGTH
=================================================================
UART exists: True
I2C exists: False
Queue length: 3

=================================================================
21. CLEAR
=================================================================
After clear(): deque([])

=================================================================
22. EMBEDDED EVENT BUFFER
=================================================================
Received: UART_RX
Current buffer: ['UART_RX']
Received: GPIO_INTERRUPT
Current buffer: ['UART_RX', 'GPIO_INTERRUPT']
Received: SPI_TRANSFER
Current buffer: ['UART_RX', 'GPIO_INTERRUPT', 'SPI_TRANSFER']
Received: TIMER_INTERRUPT
Current buffer: ['UART_RX', 'GPIO_INTERRUPT', 'SPI_TRANSFER', 'TIMER_INTERRUPT']
Received: I2C_ERROR
Current buffer: ['UART_RX', 'GPIO_INTERRUPT', 'SPI_TRANSFER', 'TIMER_INTERRUPT', 'I2C_ERROR']
Received: UART_TX
Current buffer: ['GPIO_INTERRUPT', 'SPI_TRANSFER', 'TIMER_INTERRUPT', 'I2C_ERROR', 'UART_TX']
Received: WATCHDOG_EVENT
Current buffer: ['SPI_TRANSFER', 'TIMER_INTERRUPT', 'I2C_ERROR', 'UART_TX', 'WATCHDOG_EVENT']

Final event buffer:
SPI_TRANSFER
TIMER_INTERRUPT
I2C_ERROR
UART_TX
WATCHDOG_EVENT

=================================================================
23. SLIDING WINDOW
=================================================================
New reading: 28.5 C | Window: [28.5] | Average: 28.50 C
New reading: 29.0 C | Window: [28.5, 29.0] | Average: 28.75 C
New reading: 29.4 C | Window: [28.5, 29.0, 29.4] | Average: 28.97 C
New reading: 30.1 C | Window: [29.0, 29.4, 30.1] | Average: 29.50 C
New reading: 29.8 C | Window: [29.4, 30.1, 29.8] | Average: 29.77 C

=================================================================
24. DEQUE CHARACTERISTICS
=================================================================

1. deque means Double-Ended Queue.
2. It belongs to the collections module.
3. Efficient insertion at both ends.
4. Efficient removal from both ends.
5. Supports FIFO queue operations.
6. Supports LIFO stack operations.
7. Supports indexing, but not slicing.
8. Supports rotation using rotate().
9. Supports bounded storage using maxlen.
10. Useful for event buffers and sliding windows.
11. Implemented using a linked-block data structure.
12. Does not provide the full synchronization guarantees
    of queue.Queue for multi-threaded producer/consumer use.


=================================================================
25. TIME COMPLEXITY
=================================================================

Operation                  Complexity
--------------------------------------
append()                   O(1)
appendleft()               O(1)
pop()                      O(1)
popleft()                  O(1)
extend()                   O(k)
extendleft()               O(k)
Access at either end       O(1)
Middle indexing            O(n)
insert()                   O(n)
remove()                   O(n)
count()                    O(n)
index()                    O(n)
reverse()                  O(n)
copy()                     O(n)
Iteration                  O(n)
rotate()                   O(k)

Note:
    k is the number of elements processed.
    rotate() complexity depends on the effective
    rotation distance.


End of deque demonstration.

'''
