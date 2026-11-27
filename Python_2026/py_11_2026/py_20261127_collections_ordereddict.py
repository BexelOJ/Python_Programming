"""
Filename : py_20261127_collections_ordereddict.py
Date     : 2026-11-27
Module   : collections
Topic    : OrderedDict

Description:
    Demonstrates Python OrderedDict:
    - Creating OrderedDict
    - Insertion order
    - Accessing and updating elements
    - Deleting elements
    - move_to_end()
    - popitem()
    - OrderedDict vs dict
    - Order-sensitive equality
    - Practical LRU cache
    - Embedded-system configuration example
"""

from collections import OrderedDict


def section(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


# ------------------------------------------------------------
# 1. Creating an OrderedDict
# ------------------------------------------------------------

section("1. CREATING ORDEREDDICT")

device_config = OrderedDict()

device_config["UART"] = 115200
device_config["SPI"] = 1000000
device_config["I2C"] = 400000

print("Device configuration:", device_config)
print("Type:", type(device_config))


# ------------------------------------------------------------
# 2. Creating from iterable
# ------------------------------------------------------------

section("2. CREATING FROM ITERABLE")

devices = OrderedDict([
    ("UART", "ACTIVE"),
    ("SPI", "ACTIVE"),
    ("I2C", "INACTIVE"),
])

print("Devices:", devices)


# ------------------------------------------------------------
# 3. Insertion order
# ------------------------------------------------------------

section("3. INSERTION ORDER")

devices = OrderedDict()

devices["DEVICE_A"] = 10
devices["DEVICE_B"] = 20
devices["DEVICE_C"] = 30
devices["DEVICE_D"] = 40

for name, value in devices.items():
    print(name, ":", value)


# ------------------------------------------------------------
# 4. Accessing elements
# ------------------------------------------------------------

section("4. ACCESSING ELEMENTS")

print("DEVICE_A:", devices["DEVICE_A"])
print("DEVICE_C:", devices.get("DEVICE_C"))

print("First key:", next(iter(devices)))
print("Last key:", next(reversed(devices)))


# ------------------------------------------------------------
# 5. Updating an existing key
# ------------------------------------------------------------

section("5. UPDATING EXISTING KEY")

devices["DEVICE_B"] = 200

print("After updating DEVICE_B:", devices)

# Updating an existing key does not move its position.


# ------------------------------------------------------------
# 6. Adding a new key
# ------------------------------------------------------------

section("6. ADDING NEW KEY")

devices["DEVICE_E"] = 50

print("After adding DEVICE_E:", devices)


# ------------------------------------------------------------
# 7. move_to_end()
# ------------------------------------------------------------

section("7. MOVE_TO_END")

devices = OrderedDict([
    ("A", 10),
    ("B", 20),
    ("C", 30),
    ("D", 40),
])

devices.move_to_end("B")

print("Move B to end:", devices)

devices.move_to_end("C", last=False)

print("Move C to beginning:", devices)


# ------------------------------------------------------------
# 8. popitem()
# ------------------------------------------------------------

section("8. POPITEM")

devices = OrderedDict([
    ("UART", 1),
    ("SPI", 2),
    ("I2C", 3),
])

# Remove the last item.
last_item = devices.popitem()

print("Removed last item:", last_item)
print("Remaining:", devices)

# Remove the first item.
first_item = devices.popitem(last=False)

print("Removed first item:", first_item)
print("Remaining:", devices)


# ------------------------------------------------------------
# 9. pop()
# ------------------------------------------------------------

section("9. POP")

devices = OrderedDict([
    ("UART", 115200),
    ("SPI", 1000000),
    ("I2C", 400000),
])

removed = devices.pop("SPI")

print("Removed value:", removed)
print("Remaining:", devices)


# ------------------------------------------------------------
# 10. setdefault()
# ------------------------------------------------------------

section("10. SETDEFAULT")

devices = OrderedDict()

devices.setdefault("UART", 115200)
devices.setdefault("SPI", 1000000)

# Existing key is not overwritten.
devices.setdefault("UART", 9600)

print("Devices:", devices)


# ------------------------------------------------------------
# 11. update()
# ------------------------------------------------------------

section("11. UPDATE")

devices.update({
    "I2C": 400000,
    "CAN": 500000,
})

print("After update:", devices)


# ------------------------------------------------------------
# 12. Equality comparison
# ------------------------------------------------------------

section("12. ORDER-SENSITIVE EQUALITY")

first = OrderedDict([
    ("A", 10),
    ("B", 20),
])

second = OrderedDict([
    ("A", 10),
    ("B", 20),
])

third = OrderedDict([
    ("B", 20),
    ("A", 10),
])

print("First == Second:", first == second)
print("First == Third:", first == third)

# OrderedDict equality considers item order
# when comparing two OrderedDict instances.


# ------------------------------------------------------------
# 13. OrderedDict vs normal dict equality
# ------------------------------------------------------------

section("13. ORDEREDDICT VS NORMAL DICT")

ordered = OrderedDict([
    ("A", 10),
    ("B", 20),
])

normal = {
    "B": 20,
    "A": 10,
}

print("OrderedDict == dict:", ordered == normal)

# Comparison with a regular dict ignores order.


# ------------------------------------------------------------
# 14. Iteration in reverse
# ------------------------------------------------------------

section("14. REVERSE ITERATION")

devices = OrderedDict([
    ("UART", 1),
    ("SPI", 2),
    ("I2C", 3),
])

print("Forward order:")

for device in devices:
    print(device)

print("\nReverse order:")

for device in reversed(devices):
    print(device)


# ------------------------------------------------------------
# 15. keys(), values(), items()
# ------------------------------------------------------------

section("15. KEYS VALUES ITEMS")

devices = OrderedDict([
    ("UART", 115200),
    ("SPI", 1000000),
    ("I2C", 400000),
])

print("Keys:", list(devices.keys()))
print("Values:", list(devices.values()))
print("Items:", list(devices.items()))


# ------------------------------------------------------------
# 16. Copy
# ------------------------------------------------------------

section("16. COPY")

original = OrderedDict([
    ("A", 10),
    ("B", 20),
])

copied = original.copy()

copied["C"] = 30

print("Original:", original)
print("Copied:", copied)


# ------------------------------------------------------------
# 17. Clear
# ------------------------------------------------------------

section("17. CLEAR")

devices = OrderedDict([
    ("UART", 1),
    ("SPI", 2),
])

devices.clear()

print("After clear:", devices)


# ------------------------------------------------------------
# 18. Practical example: Configuration ordering
# ------------------------------------------------------------

section("18. EMBEDDED DEVICE CONFIGURATION")

configuration = OrderedDict([
    ("clock_frequency", 100000000),
    ("uart_baudrate", 115200),
    ("spi_frequency", 1000000),
    ("i2c_frequency", 400000),
    ("watchdog_timeout", 5000),
])

print("Device configuration:")

for parameter, value in configuration.items():
    print(f"{parameter}: {value}")

# Configuration entries retain their insertion order.


# ------------------------------------------------------------
# 19. Practical example: LRU cache
# ------------------------------------------------------------

section("19. LRU CACHE")

class LRUCache:

    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):

        if key not in self.cache:
            return None

        # Recently accessed item becomes most recent.
        self.cache.move_to_end(key)

        return self.cache[key]

    def put(self, key, value):

        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        # Remove least recently used item.
        if len(self.cache) > self.capacity:
            removed = self.cache.popitem(last=False)
            print("Evicted:", removed)

    def display(self):
        print("Cache:", self.cache)


cache = LRUCache(capacity=3)

cache.put("UART", 115200)
cache.put("SPI", 1000000)
cache.put("I2C", 400000)

cache.display()

# Access UART. It becomes the most recently used.
print("UART value:", cache.get("UART"))

cache.display()

# Adding CAN exceeds capacity.
# Least recently used item is removed.
cache.put("CAN", 500000)

cache.display()


# ------------------------------------------------------------
# 20. Practical example: Event priority ordering
# ------------------------------------------------------------

section("20. EVENT ORDERING")

event_queue = OrderedDict()

event_queue["WATCHDOG"] = "CRITICAL"
event_queue["UART_RX"] = "NORMAL"
event_queue["GPIO"] = "NORMAL"

print("Initial event order:", event_queue)

# Move watchdog to the beginning.
event_queue.move_to_end("WATCHDOG", last=False)

print("After prioritizing watchdog:", event_queue)


# ------------------------------------------------------------
# 21. Characteristics
# ------------------------------------------------------------

section("21. ORDEREDDICT CHARACTERISTICS")

print("""
1. OrderedDict belongs to the collections module.
2. It is a subclass of dict.
3. It preserves insertion order.
4. It supports move_to_end().
5. It supports popitem(last=False).
6. Equality between OrderedDict objects is order-sensitive.
7. Comparison with a normal dict ignores order.
8. It supports reverse iteration.
9. It is useful for LRU cache implementation.
10. Regular dict also preserves insertion order in modern Python.
11. OrderedDict provides additional ordering operations.
""")


# ------------------------------------------------------------
# 22. Time complexity
# ------------------------------------------------------------

section("22. TIME COMPLEXITY")

print("""
Operation                   Average Complexity
------------------------------------------------
Access by key               O(1)
Insert                      O(1)
Update                      O(1)
Delete                      O(1)
Membership test             O(1)
move_to_end()               O(1)
popitem()                   O(1)
Iteration                   O(n)
Reverse iteration           O(n)
Copy                        O(n)
Equality comparison         O(n)

Note:
    These are average-case dictionary-like complexities.
""")

print("\nEnd of OrderedDict demonstration.")


# ------------------------------------------------------------
'''
Notes:

A normal Python dict preserves insertion order since Python 3.7. So why does OrderedDict still exist?

Its important additional capabilities include:
- Moving elements to the beginning or end.
- Removing the first or last inserted element.
- Order-sensitive equality comparisons between OrderedDict objects.
- Implementing LRU-style caches.


dict vs OrderedDict
Feature	dict	OrderedDict
Preserves insertion order	Yes	Yes
Move item to end	No dedicated method	move_to_end()
Move item to beginning	No dedicated method	move_to_end(last=False)
Remove newest item	popitem()	popitem()
Remove oldest item	No direct equivalent	popitem(last=False)
Order-sensitive equality	No	Yes, against another OrderedDict

# ------------------------------------------------------------
Output:

=================================================================
1. CREATING ORDEREDDICT
=================================================================
Device configuration: OrderedDict({'UART': 115200, 'SPI': 1000000, 'I2C': 400000})
Type: <class 'collections.OrderedDict'>

=================================================================
2. CREATING FROM ITERABLE
=================================================================
Devices: OrderedDict({'UART': 'ACTIVE', 'SPI': 'ACTIVE', 'I2C': 'INACTIVE'})

=================================================================
3. INSERTION ORDER
=================================================================
DEVICE_A : 10
DEVICE_B : 20
DEVICE_C : 30
DEVICE_D : 40

=================================================================
4. ACCESSING ELEMENTS
=================================================================
DEVICE_A: 10
DEVICE_C: 30
First key: DEVICE_A
Last key: DEVICE_D

=================================================================
5. UPDATING EXISTING KEY
=================================================================
After updating DEVICE_B: OrderedDict({'DEVICE_A': 10, 'DEVICE_B': 200, 'DEVICE_C': 30, 'DEVICE_D': 40})

=================================================================
6. ADDING NEW KEY
=================================================================
After adding DEVICE_E: OrderedDict({'DEVICE_A': 10, 'DEVICE_B': 200, 'DEVICE_C': 30, 'DEVICE_D': 40, 'DEVICE_E': 50})

=================================================================
7. MOVE_TO_END
=================================================================
Move B to end: OrderedDict({'A': 10, 'C': 30, 'D': 40, 'B': 20})
Move C to beginning: OrderedDict({'C': 30, 'A': 10, 'D': 40, 'B': 20})

=================================================================
8. POPITEM
=================================================================
Removed last item: ('I2C', 3)
Remaining: OrderedDict({'UART': 1, 'SPI': 2})
Removed first item: ('UART', 1)
Remaining: OrderedDict({'SPI': 2})

=================================================================
9. POP
=================================================================
Removed value: 1000000
Remaining: OrderedDict({'UART': 115200, 'I2C': 400000})

=================================================================
10. SETDEFAULT
=================================================================
Devices: OrderedDict({'UART': 115200, 'SPI': 1000000})

=================================================================
11. UPDATE
=================================================================
After update: OrderedDict({'UART': 115200, 'SPI': 1000000, 'I2C': 400000, 'CAN': 500000})

=================================================================
12. ORDER-SENSITIVE EQUALITY
=================================================================
First == Second: True
First == Third: False

=================================================================
13. ORDEREDDICT VS NORMAL DICT
=================================================================
OrderedDict == dict: True

=================================================================
14. REVERSE ITERATION
=================================================================
Forward order:
UART
SPI
I2C

Reverse order:
I2C
SPI
UART

=================================================================
15. KEYS VALUES ITEMS
=================================================================
Keys: ['UART', 'SPI', 'I2C']
Values: [115200, 1000000, 400000]
Items: [('UART', 115200), ('SPI', 1000000), ('I2C', 400000)]

=================================================================
16. COPY
=================================================================
Original: OrderedDict({'A': 10, 'B': 20})
Copied: OrderedDict({'A': 10, 'B': 20, 'C': 30})

=================================================================
17. CLEAR
=================================================================
After clear: OrderedDict()

=================================================================
18. EMBEDDED DEVICE CONFIGURATION
=================================================================
Device configuration:
clock_frequency: 100000000
uart_baudrate: 115200
spi_frequency: 1000000
i2c_frequency: 400000
watchdog_timeout: 5000

=================================================================
19. LRU CACHE
=================================================================
Cache: OrderedDict({'UART': 115200, 'SPI': 1000000, 'I2C': 400000})
UART value: 115200
Cache: OrderedDict({'SPI': 1000000, 'I2C': 400000, 'UART': 115200})
Evicted: ('SPI', 1000000)
Cache: OrderedDict({'I2C': 400000, 'UART': 115200, 'CAN': 500000})

=================================================================
20. EVENT ORDERING
=================================================================
Initial event order: OrderedDict({'WATCHDOG': 'CRITICAL', 'UART_RX': 'NORMAL', 'GPIO': 'NORMAL'})
After prioritizing watchdog: OrderedDict({'WATCHDOG': 'CRITICAL', 'UART_RX': 'NORMAL', 'GPIO': 'NORMAL'})

=================================================================
21. ORDEREDDICT CHARACTERISTICS
=================================================================

1. OrderedDict belongs to the collections module.
2. It is a subclass of dict.
3. It preserves insertion order.
4. It supports move_to_end().
5. It supports popitem(last=False).
6. Equality between OrderedDict objects is order-sensitive.
7. Comparison with a normal dict ignores order.
8. It supports reverse iteration.
9. It is useful for LRU cache implementation.
10. Regular dict also preserves insertion order in modern Python.
11. OrderedDict provides additional ordering operations.


=================================================================
22. TIME COMPLEXITY
=================================================================

Operation                   Average Complexity
------------------------------------------------
Access by key               O(1)
Insert                      O(1)
Update                      O(1)
Delete                      O(1)
Membership test             O(1)
move_to_end()               O(1)
popitem()                   O(1)
Iteration                   O(n)
Reverse iteration           O(n)
Copy                        O(n)
Equality comparison         O(n)

Note:
    These are average-case dictionary-like complexities.


End of OrderedDict demonstration.

'''
