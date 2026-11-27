# ============================================================
# File        : py_20261127_collections_userlist.py
# Date        : 2026-11-27
# Module      : collections
# Topic       : UserList
# Description : Demonstrating Python's UserList wrapper
# ============================================================

from collections import UserList
from copy import copy, deepcopy


def section(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


# ------------------------------------------------------------
# 1. CREATE A USERLIST
# ------------------------------------------------------------

section("1. CREATE A USERLIST")

numbers = UserList([10, 20, 30, 40])

print("UserList:", numbers)
print("Type:", type(numbers))
print("Internal data:", numbers.data)


# ------------------------------------------------------------
# 2. EMPTY USERLIST
# ------------------------------------------------------------

section("2. EMPTY USERLIST")

empty_list = UserList()

print("Empty list:", empty_list)
print("Type:", type(empty_list))


# ------------------------------------------------------------
# 3. ACCESS ELEMENTS
# ------------------------------------------------------------

section("3. ACCESS ELEMENTS")

sensor_values = UserList([25.5, 26.1, 24.8, 27.3])

print("First value:", sensor_values[0])
print("Last value:", sensor_values[-1])
print("Second value:", sensor_values[1])


# ------------------------------------------------------------
# 4. SLICING
# ------------------------------------------------------------

section("4. SLICING")

samples = UserList([100, 200, 300, 400, 500, 600])

print("First three:", samples[:3])
print("Last three:", samples[-3:])
print("Every second element:", samples[::2])
print("Reversed:", samples[::-1])


# ------------------------------------------------------------
# 5. APPEND
# ------------------------------------------------------------

section("5. APPEND")

events = UserList(["BOOT", "INIT"])

events.append("DEVICE_READY")
events.append("INTERRUPT_RECEIVED")

print("Events:", events)


# ------------------------------------------------------------
# 6. EXTEND
# ------------------------------------------------------------

section("6. EXTEND")

device_list = UserList(["UART", "SPI"])

device_list.extend(["I2C", "GPIO", "PWM"])

print("Devices:", device_list)


# ------------------------------------------------------------
# 7. INSERT
# ------------------------------------------------------------

section("7. INSERT")

priorities = UserList(["LOW", "NORMAL", "LOW"])

priorities.insert(0, "CRITICAL")

print("Priorities:", priorities)


# ------------------------------------------------------------
# 8. UPDATE ELEMENTS
# ------------------------------------------------------------

section("8. UPDATE ELEMENTS")

register_values = UserList([0x10, 0x20, 0x30])

register_values[1] = 0xFF

print("Register values:", register_values)


# ------------------------------------------------------------
# 9. REMOVE AND POP
# ------------------------------------------------------------

section("9. REMOVE AND POP")

commands = UserList(["START", "STOP", "RESET", "SLEEP"])

commands.remove("STOP")
print("After remove:", commands)

removed_command = commands.pop()
print("Popped command:", removed_command)
print("Remaining commands:", commands)


# ------------------------------------------------------------
# 10. SEARCH AND COUNT
# ------------------------------------------------------------

section("10. SEARCH AND COUNT")

interrupts = UserList([
    "TIMER",
    "UART",
    "GPIO",
    "UART",
    "SPI"
])

print("UART count:", interrupts.count("UART"))
print("UART index:", interrupts.index("UART"))
print("SPI exists:", "SPI" in interrupts)
print("CAN exists:", "CAN" in interrupts)


# ------------------------------------------------------------
# 11. ITERATION
# ------------------------------------------------------------

section("11. ITERATION")

devices = UserList(["UART", "SPI", "I2C", "CAN"])

for device in devices:
    print("Device:", device)


# ------------------------------------------------------------
# 12. ENUMERATE
# ------------------------------------------------------------

section("12. ENUMERATE")

for index, device in enumerate(devices):
    print(f"Index {index}: {device}")


# ------------------------------------------------------------
# 13. SORT AND REVERSE
# ------------------------------------------------------------

section("13. SORT AND REVERSE")

temperatures = UserList([32.5, 28.1, 35.7, 29.4])

temperatures.sort()

print("Ascending:", temperatures)

temperatures.sort(reverse=True)

print("Descending:", temperatures)

temperatures.reverse()

print("Reversed:", temperatures)


# ------------------------------------------------------------
# 14. LIST CONCATENATION
# ------------------------------------------------------------

section("14. LIST CONCATENATION")

boot_sequence = UserList(["POWER_ON", "CLOCK_INIT"])

device_sequence = UserList(["UART_INIT", "SPI_INIT"])

complete_sequence = boot_sequence + device_sequence

print("Boot sequence:", boot_sequence)
print("Device sequence:", device_sequence)
print("Complete sequence:", complete_sequence)


# ------------------------------------------------------------
# 15. REPETITION
# ------------------------------------------------------------

section("15. REPETITION")

retry_pattern = UserList(["RETRY", "WAIT"])

repeated_pattern = retry_pattern * 3

print("Retry pattern:", repeated_pattern)


# ------------------------------------------------------------
# 16. IN-PLACE ADDITION
# ------------------------------------------------------------

section("16. IN-PLACE ADDITION")

queue = UserList(["TASK_A", "TASK_B"])

queue += ["TASK_C", "TASK_D"]

print("Task queue:", queue)


# ------------------------------------------------------------
# 17. IN-PLACE MULTIPLICATION
# ------------------------------------------------------------

section("17. IN-PLACE MULTIPLICATION")

retry_commands = UserList(["RETRY"])

retry_commands *= 4

print("Retry commands:", retry_commands)


# ------------------------------------------------------------
# 18. COPY AND DEEP COPY
# ------------------------------------------------------------

section("18. COPY AND DEEP COPY")

original = UserList([
    ["UART", 115200],
    ["SPI", 1000000]
])

shallow_copy = copy(original)
deep_copy = deepcopy(original)

original[0][1] = 9600

print("Original:", original)
print("Shallow copy:", shallow_copy)
print("Deep copy:", deep_copy)


# ------------------------------------------------------------
# 19. NESTED USERLIST
# ------------------------------------------------------------

section("19. NESTED USERLIST")

device_groups = UserList([
    UserList(["UART0", "UART1"]),
    UserList(["SPI0", "SPI1"]),
    UserList(["I2C0", "I2C1"])
])

print("Device groups:", device_groups)
print("First group:", device_groups[0])
print("First device in second group:", device_groups[1][0])


# ------------------------------------------------------------
# 20. USERLIST INTERNAL DATA
# ------------------------------------------------------------

section("20. USERLIST INTERNAL DATA")

values = UserList([10, 20, 30])

print("UserList object:", values)
print("Internal data:", values.data)
print("Internal data type:", type(values.data))

values.data.append(40)

print("After direct data modification:", values)


# ------------------------------------------------------------
# 21. CUSTOM USERLIST
# ------------------------------------------------------------

section("21. CUSTOM USERLIST")


class PositiveValues(UserList):

    def append(self, item):

        if item <= 0:
            raise ValueError("Only positive values are allowed")

        super().append(item)


positive_values = PositiveValues([10, 20, 30])

positive_values.append(40)

print("Positive values:", positive_values)

try:
    positive_values.append(-10)
except ValueError as error:
    print("Validation error:", error)


# ------------------------------------------------------------
# 22. CUSTOM USERLIST: TYPE VALIDATION
# ------------------------------------------------------------

section("22. CUSTOM USERLIST: TYPE VALIDATION")


class IntegerList(UserList):

    def append(self, item):

        if not isinstance(item, int) or isinstance(item, bool):
            raise TypeError("Only integers are allowed")

        super().append(item)


integer_values = IntegerList([10, 20])

integer_values.append(30)

print("Integer values:", integer_values)

try:
    integer_values.append(25.5)
except TypeError as error:
    print("Type validation error:", error)


# ------------------------------------------------------------
# 23. CUSTOM USERLIST: PROTECTED ITEMS
# ------------------------------------------------------------

section("23. CUSTOM USERLIST: PROTECTED ITEMS")


class ProtectedList(UserList):

    def __init__(self, initialdata=None, protected=None):

        self.protected = set(protected or [])

        super().__init__(initialdata or [])

    def __setitem__(self, index, value):

        if index in self.protected:
            raise PermissionError("This list position is protected")

        self.data[index] = value

    def __delitem__(self, index):

        if index in self.protected:
            raise PermissionError("This list position is protected")

        del self.data[index]


configuration = ProtectedList(
    ["UART", "SPI", "I2C"],
    protected=[0]
)

print("Configuration:", configuration)

configuration[1] = "CAN"

print("After modification:", configuration)

try:
    configuration[0] = "GPIO"
except PermissionError as error:
    print("Modification blocked:", error)

try:
    del configuration[0]
except PermissionError as error:
    print("Deletion blocked:", error)


# ------------------------------------------------------------
# 24. EMBEDDED SYSTEM: SENSOR BUFFER
# ------------------------------------------------------------

section("24. EMBEDDED SYSTEM: SENSOR BUFFER")

sensor_buffer = UserList([])

sensor_buffer.append(25.2)
sensor_buffer.append(25.4)
sensor_buffer.append(25.1)
sensor_buffer.append(25.8)
sensor_buffer.append(26.0)

print("Sensor samples:", sensor_buffer)

average = sum(sensor_buffer) / len(sensor_buffer)

print("Average temperature:", round(average, 2))


# ------------------------------------------------------------
# 25. EMBEDDED SYSTEM: INTERRUPT LOG
# ------------------------------------------------------------

section("25. EMBEDDED SYSTEM: INTERRUPT LOG")

interrupt_log = UserList([])

interrupt_log.append("TIMER_INTERRUPT")
interrupt_log.append("UART_INTERRUPT")
interrupt_log.append("GPIO_INTERRUPT")
interrupt_log.append("TIMER_INTERRUPT")
interrupt_log.append("SPI_INTERRUPT")

print("Interrupt log:", interrupt_log)

print("Total interrupts:", len(interrupt_log))
print("Timer interrupts:", interrupt_log.count("TIMER_INTERRUPT"))


# ------------------------------------------------------------
# 26. EMBEDDED SYSTEM: TASK SCHEDULER
# ------------------------------------------------------------

section("26. EMBEDDED SYSTEM: TASK SCHEDULER")

tasks = UserList([
    "IDLE_TASK",
    "UART_TASK",
    "SENSOR_TASK"
])

tasks.insert(0, "SAFETY_TASK")

print("Scheduled tasks:", tasks)

completed_task = tasks.pop(0)

print("Completed highest-priority task:", completed_task)
print("Remaining tasks:", tasks)


# ------------------------------------------------------------
# 27. CONVERT USERLIST TO BUILT-IN LIST
# ------------------------------------------------------------

section("27. CONVERT USERLIST TO BUILT-IN LIST")

user_list = UserList([10, 20, 30])

normal_list = list(user_list)

print("UserList:", user_list)
print("Built-in list:", normal_list)
print("UserList type:", type(user_list))
print("Built-in list type:", type(normal_list))


# ------------------------------------------------------------
# 28. CLEAR USERLIST
# ------------------------------------------------------------

section("28. CLEAR USERLIST")

temporary_values = UserList([100, 200, 300])

print("Before clear:", temporary_values)

temporary_values.clear()

print("After clear:", temporary_values)


# ------------------------------------------------------------
# 29. USERLIST VS BUILT-IN LIST
# ------------------------------------------------------------

section("29. USERLIST VS BUILT-IN LIST")

normal_list = [10, 20, 30]
user_list = UserList([10, 20, 30])

print("Built-in list:", normal_list)
print("UserList:", user_list)

print("Built-in list type:", type(normal_list))
print("UserList type:", type(user_list))

print("Built-in list is list:", isinstance(normal_list, list))
print("UserList is list:", isinstance(user_list, list))

print("UserList is UserList:", isinstance(user_list, UserList))


# ------------------------------------------------------------
# 30. USERLIST CHARACTERISTICS
# ------------------------------------------------------------

section("30. USERLIST CHARACTERISTICS")

print("""
UserList characteristics:

1. Provided by the collections module.
2. Acts as a wrapper around a built-in list.
3. Internal storage is available through .data.
4. Supports indexing and slicing.
5. Supports mutable list operations.
6. Can be subclassed for custom behavior.
7. Useful for implementing validation and controlled lists.
8. UserList itself is not a subclass of built-in list.
9. It implements the MutableSequence interface.
10. It is not inherently thread-safe.
""")


# ------------------------------------------------------------
# 31. TIME COMPLEXITY
# ------------------------------------------------------------

section("31. TIME COMPLEXITY")

print("""
Typical underlying list operation complexities:

Operation                    Average time complexity
----------------------------------------------------
Index access                 O(1)
Index assignment             O(1)
Append                       O(1) amortized
Pop from end                 O(1)
Insert at beginning          O(n)
Insert in middle             O(n)
Remove by value              O(n)
Search                       O(n)
Membership test              O(n)
Iteration                    O(n)
Sorting                      O(n log n)
Copy                         O(n)
Slicing                      O(k)

Note:
UserList delegates many operations to its internal list.
The wrapper can add some overhead compared with a built-in list.
""")


# ------------------------------------------------------------
# END OF PROGRAM
# ------------------------------------------------------------

section("PROGRAM COMPLETED")

print("collections.UserList demonstration completed successfully.")

# ------------------------------------------------------------
'''
Output:

=================================================================
1. CREATE A USERLIST
=================================================================
UserList: [10, 20, 30, 40]
Type: <class 'collections.UserList'>
Internal data: [10, 20, 30, 40]

=================================================================
2. EMPTY USERLIST
=================================================================
Empty list: []
Type: <class 'collections.UserList'>

=================================================================
3. ACCESS ELEMENTS
=================================================================
First value: 25.5
Last value: 27.3
Second value: 26.1

=================================================================
4. SLICING
=================================================================
First three: [100, 200, 300]
Last three: [400, 500, 600]
Every second element: [100, 300, 500]
Reversed: [600, 500, 400, 300, 200, 100]

=================================================================
5. APPEND
=================================================================
Events: ['BOOT', 'INIT', 'DEVICE_READY', 'INTERRUPT_RECEIVED']

=================================================================
6. EXTEND
=================================================================
Devices: ['UART', 'SPI', 'I2C', 'GPIO', 'PWM']

=================================================================
7. INSERT
=================================================================
Priorities: ['CRITICAL', 'LOW', 'NORMAL', 'LOW']

=================================================================
8. UPDATE ELEMENTS
=================================================================
Register values: [16, 255, 48]

=================================================================
9. REMOVE AND POP
=================================================================
After remove: ['START', 'RESET', 'SLEEP']
Popped command: SLEEP
Remaining commands: ['START', 'RESET']

=================================================================
10. SEARCH AND COUNT
=================================================================
UART count: 2
UART index: 1
SPI exists: True
CAN exists: False

=================================================================
11. ITERATION
=================================================================
Device: UART
Device: SPI
Device: I2C
Device: CAN

=================================================================
12. ENUMERATE
=================================================================
Index 0: UART
Index 1: SPI
Index 2: I2C
Index 3: CAN

=================================================================
13. SORT AND REVERSE
=================================================================
Ascending: [28.1, 29.4, 32.5, 35.7]
Descending: [35.7, 32.5, 29.4, 28.1]
Reversed: [28.1, 29.4, 32.5, 35.7]

=================================================================
14. LIST CONCATENATION
=================================================================
Boot sequence: ['POWER_ON', 'CLOCK_INIT']
Device sequence: ['UART_INIT', 'SPI_INIT']
Complete sequence: ['POWER_ON', 'CLOCK_INIT', 'UART_INIT', 'SPI_INIT']

=================================================================
15. REPETITION
=================================================================
Retry pattern: ['RETRY', 'WAIT', 'RETRY', 'WAIT', 'RETRY', 'WAIT']

=================================================================
16. IN-PLACE ADDITION
=================================================================
Task queue: ['TASK_A', 'TASK_B', 'TASK_C', 'TASK_D']

=================================================================
17. IN-PLACE MULTIPLICATION
=================================================================
Retry commands: ['RETRY', 'RETRY', 'RETRY', 'RETRY']

=================================================================
18. COPY AND DEEP COPY
=================================================================
Original: [['UART', 9600], ['SPI', 1000000]]
Shallow copy: [['UART', 9600], ['SPI', 1000000]]
Deep copy: [['UART', 115200], ['SPI', 1000000]]

=================================================================
19. NESTED USERLIST
=================================================================
Device groups: [['UART0', 'UART1'], ['SPI0', 'SPI1'], ['I2C0', 'I2C1']]
First group: ['UART0', 'UART1']
First device in second group: SPI0

=================================================================
20. USERLIST INTERNAL DATA
=================================================================
UserList object: [10, 20, 30]
Internal data: [10, 20, 30]
Internal data type: <class 'list'>
After direct data modification: [10, 20, 30, 40]

=================================================================
21. CUSTOM USERLIST
=================================================================
Positive values: [10, 20, 30, 40]
Validation error: Only positive values are allowed

=================================================================
22. CUSTOM USERLIST: TYPE VALIDATION
=================================================================
Integer values: [10, 20, 30]
Type validation error: Only integers are allowed

=================================================================
23. CUSTOM USERLIST: PROTECTED ITEMS
=================================================================
Configuration: ['UART', 'SPI', 'I2C']
After modification: ['UART', 'CAN', 'I2C']
Modification blocked: This list position is protected
Deletion blocked: This list position is protected

=================================================================
24. EMBEDDED SYSTEM: SENSOR BUFFER
=================================================================
Sensor samples: [25.2, 25.4, 25.1, 25.8, 26.0]
Average temperature: 25.5

=================================================================
25. EMBEDDED SYSTEM: INTERRUPT LOG
=================================================================
Interrupt log: ['TIMER_INTERRUPT', 'UART_INTERRUPT', 'GPIO_INTERRUPT', 'TIMER_INTERRUPT', 'SPI_INTERRUPT']
Total interrupts: 5
Timer interrupts: 2

=================================================================
26. EMBEDDED SYSTEM: TASK SCHEDULER
=================================================================
Scheduled tasks: ['SAFETY_TASK', 'IDLE_TASK', 'UART_TASK', 'SENSOR_TASK']
Completed highest-priority task: SAFETY_TASK
Remaining tasks: ['IDLE_TASK', 'UART_TASK', 'SENSOR_TASK']

=================================================================
27. CONVERT USERLIST TO BUILT-IN LIST
=================================================================
UserList: [10, 20, 30]
Built-in list: [10, 20, 30]
UserList type: <class 'collections.UserList'>
Built-in list type: <class 'list'>

=================================================================
28. CLEAR USERLIST
=================================================================
Before clear: [100, 200, 300]
After clear: []

=================================================================
29. USERLIST VS BUILT-IN LIST
=================================================================
Built-in list: [10, 20, 30]
UserList: [10, 20, 30]
Built-in list type: <class 'list'>
UserList type: <class 'collections.UserList'>
Built-in list is list: True
UserList is list: False
UserList is UserList: True

=================================================================
30. USERLIST CHARACTERISTICS
=================================================================

UserList characteristics:

1. Provided by the collections module.
2. Acts as a wrapper around a built-in list.
3. Internal storage is available through .data.
4. Supports indexing and slicing.
5. Supports mutable list operations.
6. Can be subclassed for custom behavior.
7. Useful for implementing validation and controlled lists.
8. UserList itself is not a subclass of built-in list.
9. It implements the MutableSequence interface.
10. It is not inherently thread-safe.


=================================================================
31. TIME COMPLEXITY
=================================================================

Typical underlying list operation complexities:

Operation                    Average time complexity
----------------------------------------------------
Index access                 O(1)
Index assignment             O(1)
Append                       O(1) amortized
Pop from end                 O(1)
Insert at beginning          O(n)
Insert in middle             O(n)
Remove by value              O(n)
Search                       O(n)
Membership test              O(n)
Iteration                    O(n)
Sorting                      O(n log n)
Copy                         O(n)
Slicing                      O(k)

Note:
UserList delegates many operations to its internal list.
The wrapper can add some overhead compared with a built-in list.


=================================================================
PROGRAM COMPLETED
=================================================================
collections.UserList demonstration completed successfully.

'''
