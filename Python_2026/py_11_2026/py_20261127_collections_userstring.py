# ============================================================
# File        : py_20261127_collections_userstring.py
# Date        : 2026-11-27
# Module      : collections
# Topic       : UserString
# Description : Demonstrating Python's UserString wrapper
# ============================================================

from collections import UserString
from copy import copy, deepcopy


def section(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


# ------------------------------------------------------------
# 1. CREATE A USERSTRING
# ------------------------------------------------------------

section("1. CREATE A USERSTRING")

message = UserString("Hello Python")

print("UserString:", message)
print("Type:", type(message))
print("Internal data:", message.data)


# ------------------------------------------------------------
# 2. CREATE AN EMPTY USERSTRING
# ------------------------------------------------------------

section("2. CREATE AN EMPTY USERSTRING")

empty_string = UserString("")

print("Empty string:", repr(empty_string))
print("Type:", type(empty_string))
print("Length:", len(empty_string))
print("Is empty:", len(empty_string) == 0)



# ------------------------------------------------------------
# 3. STRING LENGTH
# ------------------------------------------------------------

section("3. STRING LENGTH")

device_name = UserString("Raspberry Pi")

print("String:", device_name)
print("Length:", len(device_name))


# ------------------------------------------------------------
# 4. INDEXING
# ------------------------------------------------------------

section("4. INDEXING")

message = UserString("EMBEDDED")

print("First character:", message[0])
print("Last character:", message[-1])
print("Third character:", message[2])


# ------------------------------------------------------------
# 5. SLICING
# ------------------------------------------------------------

section("5. SLICING")

message = UserString("LINUX KERNEL")

print("First five:", message[:5])
print("Last six:", message[-6:])
print("Every second character:", message[::2])
print("Reversed:", message[::-1])


# ------------------------------------------------------------
# 6. STRING CONCATENATION
# ------------------------------------------------------------

section("6. STRING CONCATENATION")

first = UserString("Linux")
second = UserString("Kernel")

combined = first + " " + second

print("First:", first)
print("Second:", second)
print("Combined:", combined)
print("Combined type:", type(combined))


# ------------------------------------------------------------
# 7. STRING REPETITION
# ------------------------------------------------------------

section("7. STRING REPETITION")

separator = UserString("-")

print("Repeated:", separator * 20)


# ------------------------------------------------------------
# 8. IMMUTABILITY
# ------------------------------------------------------------

section("8. IMMUTABILITY")

original = UserString("UART")

print("Original:", original)

try:
    original[0] = "S"
except TypeError as error:
    print("Modification blocked:", error)

print("Original remains:", original)


# ------------------------------------------------------------
# 9. UPPERCASE AND LOWERCASE
# ------------------------------------------------------------

section("9. UPPERCASE AND LOWERCASE")

message = UserString("Linux Device Driver")

print("Original:", message)
print("Uppercase:", message.upper())
print("Lowercase:", message.lower())
print("Title case:", message.title())
print("Capitalized:", message.capitalize())


# ------------------------------------------------------------
# 10. STRIP OPERATIONS
# ------------------------------------------------------------

section("10. STRIP OPERATIONS")

message = UserString("   UART DRIVER   ")

print("Original:", repr(message))
print("Strip:", repr(message.strip()))
print("Left strip:", repr(message.lstrip()))
print("Right strip:", repr(message.rstrip()))


# ------------------------------------------------------------
# 11. REPLACE
# ------------------------------------------------------------

section("11. REPLACE")

message = UserString("UART communication")

updated = message.replace("UART", "SPI")

print("Original:", message)
print("Updated:", updated)


# ------------------------------------------------------------
# 12. SPLIT
# ------------------------------------------------------------

section("12. SPLIT")

device_names = UserString("UART,SPI,I2C,CAN")

devices = device_names.split(",")

print("Original:", device_names)
print("Split result:", devices)
print("Result type:", type(devices))


# ------------------------------------------------------------
# 13. JOIN
# ------------------------------------------------------------

section("13. JOIN")

devices = ["UART", "SPI", "I2C", "CAN"]

separator = UserString(" | ")

result = separator.join(devices)

print("Devices:", devices)
print("Joined string:", result)
print("Result type:", type(result))


# ------------------------------------------------------------
# 14. FIND AND INDEX
# ------------------------------------------------------------

section("14. FIND AND INDEX")

message = UserString("Linux kernel development")

print("Find kernel:", message.find("kernel"))
print("Index kernel:", message.index("kernel"))
print("Find RTOS:", message.find("RTOS"))

try:
    print("Index RTOS:", message.index("RTOS"))
except ValueError as error:
    print("Index error:", error)


# ------------------------------------------------------------
# 15. COUNT AND MEMBERSHIP
# ------------------------------------------------------------

section("15. COUNT AND MEMBERSHIP")

message = UserString("UART SPI UART I2C UART")

print("UART count:", message.count("UART"))
print("Contains SPI:", "SPI" in message)
print("Contains CAN:", "CAN" in message)


# ------------------------------------------------------------
# 16. STARTSWITH AND ENDSWITH
# ------------------------------------------------------------

section("16. STARTSWITH AND ENDSWITH")

filename = UserString("uart_driver.c")

print("Starts with uart:", filename.startswith("uart"))
print("Ends with .c:", filename.endswith(".c"))
print("Ends with .h:", filename.endswith(".h"))


# ------------------------------------------------------------
# 17. STRING VALIDATION
# ------------------------------------------------------------

section("17. STRING VALIDATION")

value = UserString("12345")

print("Is numeric:", value.isnumeric())
print("Is digit:", value.isdigit())
print("Is alphabetic:", value.isalpha())
print("Is alphanumeric:", value.isalnum())

value = UserString("EMBEDDED")

print("Is uppercase:", value.isupper())
print("Is lowercase:", value.islower())


# ------------------------------------------------------------
# 18. STRING FORMATTING
# ------------------------------------------------------------

section("18. STRING FORMATTING")

device = UserString("UART")
baudrate = 115200

configuration = UserString(
    f"Device: {device}, Baudrate: {baudrate}"
)

print(configuration)


# ------------------------------------------------------------
# 19. STRING COMPARISON
# ------------------------------------------------------------

section("19. STRING COMPARISON")

first = UserString("UART")
second = UserString("UART")
third = UserString("SPI")

print("First == second:", first == second)
print("First == third:", first == third)
print("First != third:", first != third)


# ------------------------------------------------------------
# 20. ITERATION
# ------------------------------------------------------------

section("20. ITERATION")

message = UserString("GPIO")

for character in message:
    print("Character:", character)


# ------------------------------------------------------------
# 21. ENUMERATE
# ------------------------------------------------------------

section("21. ENUMERATE")

message = UserString("SPI")

for index, character in enumerate(message):
    print(f"Index {index}: {character}")


# ------------------------------------------------------------
# 22. COPY AND DEEP COPY
# ------------------------------------------------------------

section("22. COPY AND DEEP COPY")

original = UserString("LINUX")

shallow_copy = copy(original)
deep_copy = deepcopy(original)

print("Original:", original)
print("Shallow copy:", shallow_copy)
print("Deep copy:", deep_copy)

print("Shallow copy type:", type(shallow_copy))
print("Deep copy type:", type(deep_copy))


# ------------------------------------------------------------
# 23. ACCESS INTERNAL DATA
# ------------------------------------------------------------

section("23. ACCESS INTERNAL DATA")

message = UserString("DEVICE DRIVER")

print("UserString:", message)
print("Internal data:", message.data)
print("Internal data type:", type(message.data))


# ------------------------------------------------------------
# 24. CUSTOM USERSTRING: UPPERCASE
# ------------------------------------------------------------

section("24. CUSTOM USERSTRING: UPPERCASE")


class UppercaseString(UserString):

    def __init__(self, seq=""):
        super().__init__(str(seq).upper())


device_name = UppercaseString("uart driver")

print("Original input: uart driver")
print("Stored value:", device_name)

another_name = UppercaseString("spi controller")

print("Another value:", another_name)


# ------------------------------------------------------------
# 25. CUSTOM USERSTRING: VALIDATED DEVICE NAME
# ------------------------------------------------------------

section("25. CUSTOM USERSTRING: VALIDATED DEVICE NAME")


class DeviceName(UserString):

    def __init__(self, seq=""):

        value = str(seq)

        if not value:
            raise ValueError("Device name cannot be empty")

        if not value.isalnum():
            raise ValueError("Device name must be alphanumeric")

        super().__init__(value.upper())


valid_device = DeviceName("uart0")

print("Valid device:", valid_device)

try:
    invalid_device = DeviceName("uart-0")
except ValueError as error:
    print("Validation error:", error)


# ------------------------------------------------------------
# 26. CUSTOM USERSTRING: PROTECTED STRING
# ------------------------------------------------------------

section("26. CUSTOM USERSTRING: PROTECTED STRING")


class ProtectedString(UserString):

    def __init__(self, seq=""):
        self._locked = False
        super().__init__(seq)
        self._locked = True

    def __setattr__(self, name, value):

        if getattr(self, "_locked", False) and name == "data":
            raise AttributeError("String data is protected")

        super().__setattr__(name, value)


protected_message = ProtectedString("KERNEL CONFIGURATION")

print("Protected message:", protected_message)

try:
    protected_message.data = "MODIFIED"
except AttributeError as error:
    print("Modification blocked:", error)


# ------------------------------------------------------------
# 27. EMBEDDED SYSTEM: UART LOG MESSAGE
# ------------------------------------------------------------

section("27. EMBEDDED SYSTEM: UART LOG MESSAGE")

uart_log = UserString("UART: Device initialized successfully")

print("Log:", uart_log)
print("Contains UART:", "UART" in uart_log)
print("Contains ERROR:", "ERROR" in uart_log)

print("Uppercase log:", uart_log.upper())


# ------------------------------------------------------------
# 28. EMBEDDED SYSTEM: KERNEL LOG FILTER
# ------------------------------------------------------------

section("28. EMBEDDED SYSTEM: KERNEL LOG FILTER")

kernel_log = UserString(
    "INFO: Boot complete | ERROR: UART timeout | INFO: SPI ready"
)

print("Kernel log:", kernel_log)

if "ERROR" in kernel_log:
    print("Error detected in kernel log")

error_position = kernel_log.find("ERROR")

print("Error position:", error_position)


# ------------------------------------------------------------
# 29. EMBEDDED SYSTEM: DEVICE CONFIGURATION
# ------------------------------------------------------------

section("29. EMBEDDED SYSTEM: DEVICE CONFIGURATION")

configuration = UserString(
    "DEVICE=UART;BAUDRATE=115200;PARITY=NONE"
)

print("Configuration:", configuration)

parameters = configuration.split(";")

for parameter in parameters:
    key, value = parameter.split("=")
    print(f"{key} = {value}")


# ------------------------------------------------------------
# 30. CONVERT USERSTRING TO BUILT-IN STRING
# ------------------------------------------------------------

section("30. CONVERT USERSTRING TO BUILT-IN STRING")

user_string = UserString("Linux Kernel")

normal_string = str(user_string)

print("UserString:", user_string)
print("Built-in string:", normal_string)

print("UserString type:", type(user_string))
print("Built-in string type:", type(normal_string))


# ------------------------------------------------------------
# 31. USERSTRING VS BUILT-IN STRING
# ------------------------------------------------------------

section("31. USERSTRING VS BUILT-IN STRING")

normal_string = "UART"
user_string = UserString("UART")

print("Built-in string:", normal_string)
print("UserString:", user_string)

print("Built-in type:", type(normal_string))
print("UserString type:", type(user_string))

print("Same value:", normal_string == user_string)
print("UserString is str:", isinstance(user_string, str))
print("UserString is UserString:", isinstance(user_string, UserString))


# ------------------------------------------------------------
# 32. USERSTRING CHARACTERISTICS
# ------------------------------------------------------------

section("32. USERSTRING CHARACTERISTICS")

print("""
UserString characteristics:

1. Provided by the collections module.
2. Acts as a wrapper around a built-in string.
3. Internal string is available through .data.
4. Supports indexing and slicing.
5. Strings are immutable.
6. Supports string operations and methods.
7. Can be subclassed for custom behavior.
8. UserString is not a subclass of built-in str.
9. Useful for validation and custom string handling.
10. Not inherently thread-safe.
""")


# ------------------------------------------------------------
# 33. TIME COMPLEXITY
# ------------------------------------------------------------

section("33. TIME COMPLEXITY")

print("""
Typical underlying string operation complexities:

Operation                    Typical time complexity
----------------------------------------------------
Length                       O(1)
Index access                 O(1)
Membership test              O(n)
Find                         O(n)
Count                        O(n)
Concatenation                O(n + m)
Slicing                      O(k)
Replace                      O(n) or more
Split                        O(n)
Join                         O(total output length)
Uppercase/lowercase          O(n)
Iteration                    O(n)

n = original string length
m = second string length
k = resulting slice length

Note:
UserString delegates many operations to its internal string.
The wrapper may introduce additional overhead.
""")


# ------------------------------------------------------------
# END OF PROGRAM
# ------------------------------------------------------------

section("PROGRAM COMPLETED")

print("collections.UserString demonstration completed successfully.")

# ------------------------------------------------------------
'''
Notes:

Important distinction
Type	Mutable?	Purpose
str	No	Normal strings
UserString	No, underlying string is immutable	Custom string behaviour
UserList	Yes	Custom list behaviour
UserDict	Yes	Custom dictionary behaviour

# ------------------------------------------------------------
Embedded Linux applications:

- UART command validation.
- Device-name validation.
- Kernel log filtering.
- Bootloader configuration parsing.
- Register and peripheral configuration handling.

# ------------------------------------------------------------
Output:

=================================================================
1. CREATE A USERSTRING
=================================================================
UserString: Hello Python
Type: <class 'collections.UserString'>
Internal data: Hello Python

=================================================================
2. CREATE AN EMPTY USERSTRING
=================================================================
Empty string: ''
Type: <class 'collections.UserString'>
Length: 0
Is empty: True

=================================================================
3. STRING LENGTH
=================================================================
String: Raspberry Pi
Length: 12

=================================================================
4. INDEXING
=================================================================
First character: E
Last character: D
Third character: B

=================================================================
5. SLICING
=================================================================
First five: LINUX
Last six: KERNEL
Every second character: LNXKRE
Reversed: LENREK XUNIL

=================================================================
6. STRING CONCATENATION
=================================================================
First: Linux
Second: Kernel
Combined: Linux Kernel
Combined type: <class 'collections.UserString'>

=================================================================
7. STRING REPETITION
=================================================================
Repeated: --------------------

=================================================================
8. IMMUTABILITY
=================================================================
Original: UART
Modification blocked: 'UserString' object does not support item assignment
Original remains: UART

=================================================================
9. UPPERCASE AND LOWERCASE
=================================================================
Original: Linux Device Driver
Uppercase: LINUX DEVICE DRIVER
Lowercase: linux device driver
Title case: Linux Device Driver
Capitalized: Linux device driver

=================================================================
10. STRIP OPERATIONS
=================================================================
Original: '   UART DRIVER   '
Strip: 'UART DRIVER'
Left strip: 'UART DRIVER   '
Right strip: '   UART DRIVER'

=================================================================
11. REPLACE
=================================================================
Original: UART communication
Updated: SPI communication

=================================================================
12. SPLIT
=================================================================
Original: UART,SPI,I2C,CAN
Split result: ['UART', 'SPI', 'I2C', 'CAN']
Result type: <class 'list'>

=================================================================
13. JOIN
=================================================================
Devices: ['UART', 'SPI', 'I2C', 'CAN']
Joined string: UART | SPI | I2C | CAN
Result type: <class 'str'>

=================================================================
14. FIND AND INDEX
=================================================================
Find kernel: 6
Index kernel: 6
Find RTOS: -1
Index error: substring not found

=================================================================
15. COUNT AND MEMBERSHIP
=================================================================
UART count: 3
Contains SPI: True
Contains CAN: False

=================================================================
16. STARTSWITH AND ENDSWITH
=================================================================
Starts with uart: True
Ends with .c: True
Ends with .h: False

=================================================================
17. STRING VALIDATION
=================================================================
Is numeric: True
Is digit: True
Is alphabetic: False
Is alphanumeric: True
Is uppercase: True
Is lowercase: False

=================================================================
18. STRING FORMATTING
=================================================================
Device: UART, Baudrate: 115200

=================================================================
19. STRING COMPARISON
=================================================================
First == second: True
First == third: False
First != third: True

=================================================================
20. ITERATION
=================================================================
Character: G
Character: P
Character: I
Character: O

=================================================================
21. ENUMERATE
=================================================================
Index 0: S
Index 1: P
Index 2: I

=================================================================
22. COPY AND DEEP COPY
=================================================================
Original: LINUX
Shallow copy: LINUX
Deep copy: LINUX
Shallow copy type: <class 'collections.UserString'>
Deep copy type: <class 'collections.UserString'>

=================================================================
23. ACCESS INTERNAL DATA
=================================================================
UserString: DEVICE DRIVER
Internal data: DEVICE DRIVER
Internal data type: <class 'str'>

=================================================================
24. CUSTOM USERSTRING: UPPERCASE
=================================================================
Original input: uart driver
Stored value: UART DRIVER
Another value: SPI CONTROLLER

=================================================================
25. CUSTOM USERSTRING: VALIDATED DEVICE NAME
=================================================================
Valid device: UART0
Validation error: Device name must be alphanumeric

=================================================================
26. CUSTOM USERSTRING: PROTECTED STRING
=================================================================
Protected message: KERNEL CONFIGURATION
Modification blocked: String data is protected

=================================================================
27. EMBEDDED SYSTEM: UART LOG MESSAGE
=================================================================
Log: UART: Device initialized successfully
Contains UART: True
Contains ERROR: False
Uppercase log: UART: DEVICE INITIALIZED SUCCESSFULLY

=================================================================
28. EMBEDDED SYSTEM: KERNEL LOG FILTER
=================================================================
Kernel log: INFO: Boot complete | ERROR: UART timeout | INFO: SPI ready
Error detected in kernel log
Error position: 22

=================================================================
29. EMBEDDED SYSTEM: DEVICE CONFIGURATION
=================================================================
Configuration: DEVICE=UART;BAUDRATE=115200;PARITY=NONE
DEVICE = UART
BAUDRATE = 115200
PARITY = NONE

=================================================================
30. CONVERT USERSTRING TO BUILT-IN STRING
=================================================================
UserString: Linux Kernel
Built-in string: Linux Kernel
UserString type: <class 'collections.UserString'>
Built-in string type: <class 'str'>

=================================================================
31. USERSTRING VS BUILT-IN STRING
=================================================================
Built-in string: UART
UserString: UART
Built-in type: <class 'str'>
UserString type: <class 'collections.UserString'>
Same value: True
UserString is str: False
UserString is UserString: True

=================================================================
32. USERSTRING CHARACTERISTICS
=================================================================

UserString characteristics:

1. Provided by the collections module.
2. Acts as a wrapper around a built-in string.
3. Internal string is available through .data.
4. Supports indexing and slicing.
5. Strings are immutable.
6. Supports string operations and methods.
7. Can be subclassed for custom behavior.
8. UserString is not a subclass of built-in str.
9. Useful for validation and custom string handling.
10. Not inherently thread-safe.


=================================================================
33. TIME COMPLEXITY
=================================================================

Typical underlying string operation complexities:

Operation                    Typical time complexity
----------------------------------------------------
Length                       O(1)
Index access                 O(1)
Membership test              O(n)
Find                         O(n)
Count                        O(n)
Concatenation                O(n + m)
Slicing                      O(k)
Replace                      O(n) or more
Split                        O(n)
Join                         O(total output length)
Uppercase/lowercase          O(n)
Iteration                    O(n)

n = original string length
m = second string length
k = resulting slice length

Note:
UserString delegates many operations to its internal string.
The wrapper may introduce additional overhead.


=================================================================
PROGRAM COMPLETED
=================================================================
collections.UserString demonstration completed successfully.

'''
