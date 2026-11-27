"""
Filename : py_20261127_collections_namedtuple.py
Date     : 2026-11-27
Module   : collections
Topic    : namedtuple

Description:
    Demonstrates Python namedtuple:
    - Creating namedtuple types
    - Accessing fields by name and index
    - Immutability
    - Unpacking
    - Defaults
    - _make(), _asdict(), _replace()
    - Nested namedtuples
    - Practical embedded-system examples
"""

from collections import namedtuple


def section(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


# ------------------------------------------------------------
# 1. Creating a namedtuple
# ------------------------------------------------------------

section("1. CREATING A NAMEDTUPLE")

Sensor = namedtuple(
    "Sensor",
    ["temperature", "pressure", "humidity"]
)

sensor = Sensor(28.5, 1012.4, 65)

print("Sensor:", sensor)
print("Type:", type(sensor))


# ------------------------------------------------------------
# 2. Accessing fields by name
# ------------------------------------------------------------

section("2. ACCESSING FIELDS BY NAME")

print("Temperature:", sensor.temperature)
print("Pressure:", sensor.pressure)
print("Humidity:", sensor.humidity)


# ------------------------------------------------------------
# 3. Accessing fields by index
# ------------------------------------------------------------

section("3. ACCESSING FIELDS BY INDEX")

print("Field 0:", sensor[0])
print("Field 1:", sensor[1])
print("Field 2:", sensor[2])


# ------------------------------------------------------------
# 4. Iteration
# ------------------------------------------------------------

section("4. ITERATION")

for value in sensor:
    print(value)


# ------------------------------------------------------------
# 5. Unpacking
# ------------------------------------------------------------

section("5. UNPACKING")

temperature, pressure, humidity = sensor

print("Temperature:", temperature)
print("Pressure:", pressure)
print("Humidity:", humidity)


# ------------------------------------------------------------
# 6. Immutability
# ------------------------------------------------------------

section("6. IMMUTABILITY")

try:
    sensor.temperature = 30.0
except AttributeError as error:
    print("Cannot modify namedtuple:", error)

# namedtuple fields cannot be reassigned.


# ------------------------------------------------------------
# 7. Creating another namedtuple
# ------------------------------------------------------------

section("7. ANOTHER NAMEDTUPLE")

Employee = namedtuple(
    "Employee",
    "employee_id name department salary"
)

employee = Employee(
    101,
    "Arun",
    "Embedded Systems",
    85000
)

print("Employee:", employee)
print("ID:", employee.employee_id)
print("Name:", employee.name)
print("Department:", employee.department)
print("Salary:", employee.salary)


# ------------------------------------------------------------
# 8. _fields
# ------------------------------------------------------------

section("8. _fields")

print("Sensor fields:", Sensor._fields)
print("Employee fields:", Employee._fields)


# ------------------------------------------------------------
# 9. _asdict()
# ------------------------------------------------------------

section("9. _asdict()")

sensor_dict = sensor._asdict()

print("As dictionary:", sensor_dict)
print("Dictionary type:", type(sensor_dict))

print("Temperature from dictionary:",
      sensor_dict["temperature"])


# ------------------------------------------------------------
# 10. _replace()
# ------------------------------------------------------------

section("10. _replace()")

updated_sensor = sensor._replace(temperature=30.2)

print("Original:", sensor)
print("Updated:", updated_sensor)

# _replace() returns a new namedtuple.
# It does not modify the original.


# ------------------------------------------------------------
# 11. _make()
# ------------------------------------------------------------

section("11. _make()")

raw_data = [32.5, 1008.2, 70]

sensor_from_list = Sensor._make(raw_data)

print("Created using _make():", sensor_from_list)


# ------------------------------------------------------------
# 12. Default values
# ------------------------------------------------------------

section("12. DEFAULT VALUES")

Device = namedtuple(
    "Device",
    ["device_id", "name", "status", "temperature"],
    defaults=["UNKNOWN", 0.0]
)

device1 = Device(101, "UART", "ACTIVE", 45.5)
device2 = Device(102, "SPI")

print("Device 1:", device1)
print("Device 2:", device2)

# Defaults apply to the rightmost fields.
# Here:
# status = "UNKNOWN"
# temperature = 0.0


# ------------------------------------------------------------
# 13. _field_defaults
# ------------------------------------------------------------

section("13. _field_defaults")

print("Device defaults:", Device._field_defaults)


# ------------------------------------------------------------
# 14. rename=True
# ------------------------------------------------------------

section("14. RENAME INVALID FIELD NAMES")

# Field names must normally be valid Python identifiers.
# rename=True automatically renames invalid or duplicate names.

Record = namedtuple(
    "Record",
    ["name", "class", "name"],
    rename=True
)

record = Record("Sensor A", "Class 1", "Sensor B")

print("Record:", record)
print("Fields:", Record._fields)


# ------------------------------------------------------------
# 15. Nested namedtuple
# ------------------------------------------------------------

section("15. NESTED NAMEDTUPLE")

Location = namedtuple("Location", ["latitude", "longitude"])

DeviceInfo = namedtuple(
    "DeviceInfo",
    ["device_id", "name", "location"]
)

location = Location(12.9716, 77.5946)

device = DeviceInfo(
    101,
    "GPS_MODULE",
    location
)

print("Device:", device)
print("Device name:", device.name)
print("Latitude:", device.location.latitude)
print("Longitude:", device.location.longitude)


# ------------------------------------------------------------
# 16. Namedtuple inside a list
# ------------------------------------------------------------

section("16. LIST OF NAMEDTUPLES")

SensorReading = namedtuple(
    "SensorReading",
    ["sensor_id", "temperature"]
)

readings = [
    SensorReading(1, 28.5),
    SensorReading(2, 30.1),
    SensorReading(3, 29.4),
]

for reading in readings:
    print(
        f"Sensor {reading.sensor_id}: "
        f"{reading.temperature} C"
    )


# ------------------------------------------------------------
# 17. Namedtuple in a dictionary
# ------------------------------------------------------------

section("17. NAMEDTUPLE IN DICTIONARY")

DeviceStatus = namedtuple(
    "DeviceStatus",
    ["state", "error_count"]
)

device_status = {
    "UART": DeviceStatus("ACTIVE", 0),
    "SPI": DeviceStatus("ERROR", 3),
    "GPIO": DeviceStatus("ACTIVE", 1),
}

for device_name, status in device_status.items():
    print(
        f"{device_name}: "
        f"State={status.state}, "
        f"Errors={status.error_count}"
    )


# ------------------------------------------------------------
# 18. Namedtuple is a tuple subclass
# ------------------------------------------------------------

section("18. TUPLE SUBCLASS")

print("Is tuple subclass?",
      issubclass(Sensor, tuple))

print("Is instance of tuple?",
      isinstance(sensor, tuple))

print("Length:", len(sensor))

print("Index of 65:", sensor.index(65))
print("Count of 28.5:", sensor.count(28.5))


# ------------------------------------------------------------
# 19. Equality and comparison
# ------------------------------------------------------------

section("19. EQUALITY AND COMPARISON")

sensor_a = Sensor(28.5, 1012.4, 65)
sensor_b = Sensor(28.5, 1012.4, 65)
sensor_c = Sensor(30.0, 1012.4, 65)

print("A == B:", sensor_a == sensor_b)
print("A == C:", sensor_a == sensor_c)

# Namedtuple instances of the same type can be compared
# using normal tuple comparison behaviour.


# ------------------------------------------------------------
# 20. Practical example: Hardware register information
# ------------------------------------------------------------

section("20. HARDWARE REGISTER INFORMATION")

Register = namedtuple(
    "Register",
    ["name", "address", "value", "access"]
)

registers = [
    Register("CONTROL", 0x40000000, 0xA5, "RW"),
    Register("STATUS", 0x40000004, 0x01, "RO"),
    Register("DATA", 0x40000008, 0xFF, "RW"),
]

for register in registers:
    print(
        f"{register.name}: "
        f"Address={hex(register.address)}, "
        f"Value={hex(register.value)}, "
        f"Access={register.access}"
    )


# ------------------------------------------------------------
# 21. Practical example: Interrupt information
# ------------------------------------------------------------

section("21. INTERRUPT INFORMATION")

Interrupt = namedtuple(
    "Interrupt",
    ["irq_number", "device", "priority", "count"]
)

interrupts = [
    Interrupt(32, "UART", 2, 150),
    Interrupt(33, "GPIO", 3, 75),
    Interrupt(34, "TIMER", 1, 500),
]

for irq in interrupts:
    print(
        f"IRQ={irq.irq_number}, "
        f"Device={irq.device}, "
        f"Priority={irq.priority}, "
        f"Count={irq.count}"
    )


# ------------------------------------------------------------
# 22. Characteristics
# ------------------------------------------------------------

section("22. NAMEDTUPLE CHARACTERISTICS")

print("""
1. namedtuple is a factory function in collections.
2. It creates a tuple subclass.
3. Fields can be accessed by name or index.
4. Namedtuple instances are immutable.
5. Supports iteration and unpacking.
6. Supports tuple operations.
7. _fields provides field names.
8. _asdict() converts an instance to a dictionary.
9. _replace() creates a modified copy.
10. _make() creates an instance from an iterable.
11. Defaults can be assigned to rightmost fields.
12. It is useful for lightweight structured records.
13. It does not provide mutable field assignment.
""")


# ------------------------------------------------------------
# 23. Complexity
# ------------------------------------------------------------

section("23. TIME COMPLEXITY")

print("""
Operation                 Complexity
------------------------------------
Field access by name      O(1)
Index access              O(1)
Iteration                 O(n)
Unpacking                 O(n)
Length                    O(1)
_count()                  O(n)
_index()                  O(n)
_asdict()                 O(n)
_replace()                O(n)

Note:
    n is the number of fields.
""")

print("\nEnd of namedtuple demonstration.")


# ------------------------------------------------------------

'''
Notes:

Namedtuple vs tuple vs dictionary
Feature	Tuple	Namedtuple	Dictionary
Access by index	Yes	Yes	No
Access by field name	No	Yes	Yes
Mutable	No	No	Yes
Memory efficiency	High	High	Generally lower
Custom field structure	No	Yes	Flexible


# ------------------------------------------------------------

Output:

=================================================================
1. CREATING A NAMEDTUPLE
=================================================================
Sensor: Sensor(temperature=28.5, pressure=1012.4, humidity=65)
Type: <class '__main__.Sensor'>

=================================================================
2. ACCESSING FIELDS BY NAME
=================================================================
Temperature: 28.5
Pressure: 1012.4
Humidity: 65

=================================================================
3. ACCESSING FIELDS BY INDEX
=================================================================
Field 0: 28.5
Field 1: 1012.4
Field 2: 65

=================================================================
4. ITERATION
=================================================================
28.5
1012.4
65

=================================================================
5. UNPACKING
=================================================================
Temperature: 28.5
Pressure: 1012.4
Humidity: 65

=================================================================
6. IMMUTABILITY
=================================================================
Cannot modify namedtuple: can't set attribute

=================================================================
7. ANOTHER NAMEDTUPLE
=================================================================
Employee: Employee(employee_id=101, name='Arun', department='Embedded Systems', salary=85000)
ID: 101
Name: Arun
Department: Embedded Systems
Salary: 85000

=================================================================
8. _fields
=================================================================
Sensor fields: ('temperature', 'pressure', 'humidity')
Employee fields: ('employee_id', 'name', 'department', 'salary')

=================================================================
9. _asdict()
=================================================================
As dictionary: {'temperature': 28.5, 'pressure': 1012.4, 'humidity': 65}
Dictionary type: <class 'dict'>
Temperature from dictionary: 28.5

=================================================================
10. _replace()
=================================================================
Original: Sensor(temperature=28.5, pressure=1012.4, humidity=65)
Updated: Sensor(temperature=30.2, pressure=1012.4, humidity=65)

=================================================================
11. _make()
=================================================================
Created using _make(): Sensor(temperature=32.5, pressure=1008.2, humidity=70)

=================================================================
12. DEFAULT VALUES
=================================================================
Device 1: Device(device_id=101, name='UART', status='ACTIVE', temperature=45.5)
Device 2: Device(device_id=102, name='SPI', status='UNKNOWN', temperature=0.0)

=================================================================
13. _field_defaults
=================================================================
Device defaults: {'status': 'UNKNOWN', 'temperature': 0.0}

=================================================================
14. RENAME INVALID FIELD NAMES
=================================================================
Record: Record(name='Sensor A', _1='Class 1', _2='Sensor B')
Fields: ('name', '_1', '_2')

=================================================================
15. NESTED NAMEDTUPLE
=================================================================
Device: DeviceInfo(device_id=101, name='GPS_MODULE', location=Location(latitude=12.9716, longitude=77.5946))
Device name: GPS_MODULE
Latitude: 12.9716
Longitude: 77.5946

=================================================================
16. LIST OF NAMEDTUPLES
=================================================================
Sensor 1: 28.5 C
Sensor 2: 30.1 C
Sensor 3: 29.4 C

=================================================================
17. NAMEDTUPLE IN DICTIONARY
=================================================================
UART: State=ACTIVE, Errors=0
SPI: State=ERROR, Errors=3
GPIO: State=ACTIVE, Errors=1

=================================================================
18. TUPLE SUBCLASS
=================================================================
Is tuple subclass? True
Is instance of tuple? True
Length: 3
Index of 65: 2
Count of 28.5: 1

=================================================================
19. EQUALITY AND COMPARISON
=================================================================
A == B: True
A == C: False

=================================================================
20. HARDWARE REGISTER INFORMATION
=================================================================
CONTROL: Address=0x40000000, Value=0xa5, Access=RW
STATUS: Address=0x40000004, Value=0x1, Access=RO
DATA: Address=0x40000008, Value=0xff, Access=RW

=================================================================
21. INTERRUPT INFORMATION
=================================================================
IRQ=32, Device=UART, Priority=2, Count=150
IRQ=33, Device=GPIO, Priority=3, Count=75
IRQ=34, Device=TIMER, Priority=1, Count=500

=================================================================
22. NAMEDTUPLE CHARACTERISTICS
=================================================================

1. namedtuple is a factory function in collections.
2. It creates a tuple subclass.
3. Fields can be accessed by name or index.
4. Namedtuple instances are immutable.
5. Supports iteration and unpacking.
6. Supports tuple operations.
7. _fields provides field names.
8. _asdict() converts an instance to a dictionary.
9. _replace() creates a modified copy.
10. _make() creates an instance from an iterable.
11. Defaults can be assigned to rightmost fields.
12. It is useful for lightweight structured records.
13. It does not provide mutable field assignment.


=================================================================
23. TIME COMPLEXITY
=================================================================

Operation                 Complexity
------------------------------------
Field access by name      O(1)
Index access              O(1)
Iteration                 O(n)
Unpacking                 O(n)
Length                    O(1)
_count()                  O(n)
_index()                  O(n)
_asdict()                 O(n)
_replace()                O(n)

Note:
    n is the number of fields.


End of namedtuple demonstration.

'''
