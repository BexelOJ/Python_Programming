"""
Filename : py_20261127_collections_defaultdict.py
Date     : 2026-11-27
Module   : collections
Topic    : defaultdict

Description:
    Demonstrates Python's defaultdict:
    - Automatic default value creation
    - int, list, and set as default factories
    - Grouping and counting
    - Nested defaultdict
    - Custom default factory
    - Practical embedded-system examples
"""

from collections import defaultdict


def section(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


# ------------------------------------------------------------
# 1. Normal dictionary vs defaultdict
# ------------------------------------------------------------

section("1. NORMAL DICT VS DEFAULTDICT")

normal_dict = {}

# Accessing a missing key raises KeyError.
try:
    print(normal_dict["temperature"])
except KeyError as error:
    print("Normal dict:", error)

# defaultdict automatically creates the missing key.
sensor_data = defaultdict(int)

print("Missing sensor value:", sensor_data["temperature"])
print("Dictionary after access:", dict(sensor_data))


# ------------------------------------------------------------
# 2. defaultdict(int)
# ------------------------------------------------------------

section("2. DEFAULTDICT WITH INT")

interrupt_count = defaultdict(int)

interrupt_count["UART"] += 1
interrupt_count["UART"] += 1
interrupt_count["GPIO"] += 1
interrupt_count["TIMER"] += 1
interrupt_count["UART"] += 1

print("Interrupt counts:")

for interrupt, count in interrupt_count.items():
    print(f"{interrupt}: {count}")


# ------------------------------------------------------------
# 3. defaultdict(list)
# ------------------------------------------------------------

section("3. DEFAULTDICT WITH LIST")

sensor_readings = defaultdict(list)

sensor_readings["temperature"].append(28.5)
sensor_readings["temperature"].append(29.1)
sensor_readings["pressure"].append(1012.4)
sensor_readings["pressure"].append(1013.0)
sensor_readings["humidity"].append(65)

print("Sensor readings:")

for sensor, readings in sensor_readings.items():
    print(f"{sensor}: {readings}")


# ------------------------------------------------------------
# 4. defaultdict(set)
# ------------------------------------------------------------

section("4. DEFAULTDICT WITH SET")

device_events = defaultdict(set)

device_events["CPU"].add("HIGH_LOAD")
device_events["CPU"].add("OVERHEATING")
device_events["CPU"].add("HIGH_LOAD")

device_events["MEMORY"].add("LOW_MEMORY")
device_events["MEMORY"].add("ALLOCATION_FAILURE")

print("Unique device events:")

for device, events in device_events.items():
    print(f"{device}: {events}")


# ------------------------------------------------------------
# 5. Grouping records
# ------------------------------------------------------------

section("5. GROUPING RECORDS")

records = [
    ("UART", "RX"),
    ("GPIO", "INTERRUPT"),
    ("UART", "TX"),
    ("SPI", "TRANSFER"),
    ("GPIO", "INTERRUPT"),
    ("UART", "ERROR"),
]

events_by_module = defaultdict(list)

for module, event in records:
    events_by_module[module].append(event)

for module, events in events_by_module.items():
    print(f"{module}: {events}")


# ------------------------------------------------------------
# 6. Nested defaultdict
# ------------------------------------------------------------

section("6. NESTED DEFAULTDICT")

# Structure:
# device -> sensor -> list of readings

device_readings = defaultdict(lambda: defaultdict(list))

device_readings["DEVICE_1"]["temperature"].append(28.5)
device_readings["DEVICE_1"]["temperature"].append(29.0)
device_readings["DEVICE_1"]["humidity"].append(60)

device_readings["DEVICE_2"]["temperature"].append(31.2)

for device, sensors in device_readings.items():
    print(f"\n{device}")

    for sensor, readings in sensors.items():
        print(f"  {sensor}: {readings}")


# ------------------------------------------------------------
# 7. Custom default factory
# ------------------------------------------------------------

section("7. CUSTOM DEFAULT FACTORY")


def default_status():
    return "NOT_INITIALIZED"


device_status = defaultdict(default_status)

device_status["UART"] = "ACTIVE"

print("UART status:", device_status["UART"])
print("SPI status:", device_status["SPI"])


# ------------------------------------------------------------
# 8. Using a lambda as default factory
# ------------------------------------------------------------

section("8. LAMBDA DEFAULT FACTORY")

registers = defaultdict(lambda: 0x00)

registers["CONTROL"] = 0xA5

print("CONTROL register:", hex(registers["CONTROL"]))
print("STATUS register:", hex(registers["STATUS"]))


# ------------------------------------------------------------
# 9. Important difference: [] vs get()
# ------------------------------------------------------------

section("9. ACCESSING MISSING KEYS")

data = defaultdict(list)

# __getitem__ triggers the default factory.
print("Using []:", data["UART"])
print("After []:", dict(data))

# get() does NOT trigger the default factory.
print("Using get():", data.get("SPI"))
print("After get():", dict(data))


# ------------------------------------------------------------
# 10. Membership testing
# ------------------------------------------------------------

section("10. MEMBERSHIP TESTING")

print("'UART' exists:", "UART" in data)
print("'I2C' exists:", "I2C" in data)

# Membership testing does not create a missing key.
print("After membership tests:", dict(data))


# ------------------------------------------------------------
# 11. Converting defaultdict to dict
# ------------------------------------------------------------

section("11. CONVERT TO NORMAL DICT")

default_data = defaultdict(int)

default_data["UART"] = 5
default_data["GPIO"] = 3

normal_data = dict(default_data)

print("defaultdict:", default_data)
print("normal dict:", normal_data)

print("Original type:", type(default_data))
print("Converted type:", type(normal_data))


# ------------------------------------------------------------
# 12. Practical example: Linux-style log aggregation
# ------------------------------------------------------------

section("12. PRACTICAL LOG AGGREGATION")

kernel_logs = [
    ("INFO", "Driver loaded"),
    ("ERROR", "Device not responding"),
    ("WARNING", "High CPU temperature"),
    ("INFO", "Device initialized"),
    ("ERROR", "I/O failure"),
    ("INFO", "Interrupt received"),
]

log_count = defaultdict(int)

for level, message in kernel_logs:
    log_count[level] += 1

print("Log summary:")

for level, count in log_count.items():
    print(f"{level}: {count}")


# ------------------------------------------------------------
# 13. Practical example: Per-device statistics
# ------------------------------------------------------------

section("13. PER-DEVICE STATISTICS")

device_stats = defaultdict(lambda: {
    "interrupts": 0,
    "errors": 0
})

device_stats["UART"]["interrupts"] += 10
device_stats["UART"]["errors"] += 2

device_stats["GPIO"]["interrupts"] += 15
device_stats["SPI"]["errors"] += 1

for device, stats in device_stats.items():
    print(f"{device}: {stats}")


# ------------------------------------------------------------
# 14. Inspect default_factory
# ------------------------------------------------------------

section("14. INSPECT DEFAULT FACTORY")

counter = defaultdict(int)
grouping = defaultdict(list)

print("Counter factory:", counter.default_factory)
print("Grouping factory:", grouping.default_factory)

# Disable automatic default creation.
counter.default_factory = None

try:
    print(counter["UNKNOWN"])
except KeyError as error:
    print("After disabling factory:", error)


# ------------------------------------------------------------
# 15. Clear dictionary
# ------------------------------------------------------------

section("15. CLEAR DEFAULTDICT")

counter.clear()

print("After clear:", counter)
print("Type:", type(counter))


# ------------------------------------------------------------
# 16. Characteristics
# ------------------------------------------------------------

section("16. DEFAULTDICT CHARACTERISTICS")

print("""
1. defaultdict belongs to the collections module.
2. It is a subclass of dict.
3. It uses a default_factory callable.
4. Missing keys are initialized automatically through [] access.
5. Common factories: int, list, set, dict.
6. get() does not trigger default_factory.
7. Membership testing does not create missing keys.
8. Existing keys behave like normal dictionary keys.
9. It is useful for grouping, counting and aggregation.
10. It uses dictionary/hash-table storage internally.
""")

print("Is defaultdict a dict subclass?",
      issubclass(defaultdict, dict))

print("Is instance of dict?",
      isinstance(defaultdict(int), dict))


# ------------------------------------------------------------
# 17. Complexity
# ------------------------------------------------------------

section("17. TIME COMPLEXITY")

print("""
Operation                 Average Complexity
------------------------------------------------
Access existing key       O(1)
Insert key                O(1)
Update key                O(1)
Delete key                O(1)
Membership test           O(1)
Iteration                 O(n)

Note:
    These are average-case dictionary complexities.
    Hash collisions can affect worst-case performance.
    Creating a missing value also depends on the
    cost of executing default_factory.
""")

print("\nEnd of defaultdict demonstration.")

# ------------------------------------------------------------
# Notes:

'''
The sequence is:
1. Python checks whether "UART" exists.
2. It does not exist.
3. Python calls int(), which returns 0.
4. It inserts "UART": 0.
5. It increments the value to 1.

The three most useful default factories
Factory	Initial value	Typical application
int	0	Counting interrupts or errors
list	[]	Grouping sensor readings
set	set()	Maintaining unique events


# ------------------------------------------------------------
# Output:

=================================================================
1. NORMAL DICT VS DEFAULTDICT
=================================================================
Normal dict: 'temperature'
Missing sensor value: 0
Dictionary after access: {'temperature': 0}

=================================================================
2. DEFAULTDICT WITH INT
=================================================================
Interrupt counts:
UART: 3
GPIO: 1
TIMER: 1

=================================================================
3. DEFAULTDICT WITH LIST
=================================================================
Sensor readings:
temperature: [28.5, 29.1]
pressure: [1012.4, 1013.0]
humidity: [65]

=================================================================
4. DEFAULTDICT WITH SET
=================================================================
Unique device events:
CPU: {'OVERHEATING', 'HIGH_LOAD'}
MEMORY: {'ALLOCATION_FAILURE', 'LOW_MEMORY'}

=================================================================
5. GROUPING RECORDS
=================================================================
UART: ['RX', 'TX', 'ERROR']
GPIO: ['INTERRUPT', 'INTERRUPT']
SPI: ['TRANSFER']

=================================================================
6. NESTED DEFAULTDICT
=================================================================

DEVICE_1
  temperature: [28.5, 29.0]
  humidity: [60]

DEVICE_2
  temperature: [31.2]

=================================================================
7. CUSTOM DEFAULT FACTORY
=================================================================
UART status: ACTIVE
SPI status: NOT_INITIALIZED

=================================================================
8. LAMBDA DEFAULT FACTORY
=================================================================
CONTROL register: 0xa5
STATUS register: 0x0

=================================================================
9. ACCESSING MISSING KEYS
=================================================================
Using []: []
After []: {'UART': []}
Using get(): None
After get(): {'UART': []}

=================================================================
10. MEMBERSHIP TESTING
=================================================================
'UART' exists: True
'I2C' exists: False
After membership tests: {'UART': []}

=================================================================
11. CONVERT TO NORMAL DICT
=================================================================
defaultdict: defaultdict(<class 'int'>, {'UART': 5, 'GPIO': 3})
normal dict: {'UART': 5, 'GPIO': 3}
Original type: <class 'collections.defaultdict'>
Converted type: <class 'dict'>

=================================================================
12. PRACTICAL LOG AGGREGATION
=================================================================
Log summary:
INFO: 3
ERROR: 2
WARNING: 1

=================================================================
13. PER-DEVICE STATISTICS
=================================================================
UART: {'interrupts': 10, 'errors': 2}
GPIO: {'interrupts': 15, 'errors': 0}
SPI: {'interrupts': 0, 'errors': 1}

=================================================================
14. INSPECT DEFAULT FACTORY
=================================================================
Counter factory: <class 'int'>
Grouping factory: <class 'list'>
After disabling factory: 'UNKNOWN'

=================================================================
15. CLEAR DEFAULTDICT
=================================================================
After clear: defaultdict(None, {})
Type: <class 'collections.defaultdict'>

=================================================================
16. DEFAULTDICT CHARACTERISTICS
=================================================================

1. defaultdict belongs to the collections module.
2. It is a subclass of dict.
3. It uses a default_factory callable.
4. Missing keys are initialized automatically through [] access.
5. Common factories: int, list, set, dict.
6. get() does not trigger default_factory.
7. Membership testing does not create missing keys.
8. Existing keys behave like normal dictionary keys.
9. It is useful for grouping, counting and aggregation.
10. It uses dictionary/hash-table storage internally.

Is defaultdict a dict subclass? True
Is instance of dict? True

=================================================================
17. TIME COMPLEXITY
=================================================================

Operation                 Average Complexity
------------------------------------------------
Access existing key       O(1)
Insert key                O(1)
Update key                O(1)
Delete key                O(1)
Membership test           O(1)
Iteration                 O(n)

Note:
    These are average-case dictionary complexities.
    Hash collisions can affect worst-case performance.
    Creating a missing value also depends on the
    cost of executing default_factory.


End of defaultdict demonstration.

'''
