"""
Filename : py_20261127_collections_userdict.py
Date     : 2026-11-27
Module   : collections
Topic    : UserDict

Description:
    Demonstrates Python UserDict:
    - Creating UserDict
    - Accessing and modifying elements
    - Internal data attribute
    - Iteration and dictionary operations
    - Custom dictionary classes
    - Key and value validation
    - Read-only dictionary
    - Embedded-system configuration example
"""

from collections import UserDict


def section(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


# ------------------------------------------------------------
# 1. Creating a UserDict
# ------------------------------------------------------------

section("1. CREATING USERDICT")

devices = UserDict()

devices["UART"] = 115200
devices["SPI"] = 1000000
devices["I2C"] = 400000

print("Devices:", devices)
print("Type:", type(devices))


# ------------------------------------------------------------
# 2. Creating from an existing dictionary
# ------------------------------------------------------------

section("2. USERDICT FROM NORMAL DICT")

initial_data = {
    "CPU": "ARM",
    "RAM": "4GB",
    "OS": "Ubuntu"
}

system_info = UserDict(initial_data)

print("System information:", system_info)


# ------------------------------------------------------------
# 3. Accessing elements
# ------------------------------------------------------------

section("3. ACCESSING ELEMENTS")

print("CPU:", system_info["CPU"])
print("RAM:", system_info.get("RAM"))
print("Storage:", system_info.get("STORAGE", "UNKNOWN"))


# ------------------------------------------------------------
# 4. Adding and updating elements
# ------------------------------------------------------------

section("4. ADDING AND UPDATING")

system_info["STORAGE"] = "64GB"
system_info["RAM"] = "8GB"

print("Updated information:", system_info)


# ------------------------------------------------------------
# 5. Deleting elements
# ------------------------------------------------------------

section("5. DELETING ELEMENTS")

del system_info["STORAGE"]

print("After deletion:", system_info)

removed = system_info.pop("OS")

print("Removed OS:", removed)
print("Remaining:", system_info)


# ------------------------------------------------------------
# 6. Internal data attribute
# ------------------------------------------------------------

section("6. INTERNAL DATA ATTRIBUTE")

data = UserDict({
    "UART": 115200,
    "SPI": 1000000
})

print("UserDict:", data)
print("Internal data:", data.data)
print("Internal data type:", type(data.data))


# ------------------------------------------------------------
# 7. Iteration
# ------------------------------------------------------------

section("7. ITERATION")

for key, value in data.items():
    print(key, ":", value)


# ------------------------------------------------------------
# 8. Keys, values and items
# ------------------------------------------------------------

section("8. KEYS VALUES ITEMS")

print("Keys:", list(data.keys()))
print("Values:", list(data.values()))
print("Items:", list(data.items()))


# ------------------------------------------------------------
# 9. Membership and length
# ------------------------------------------------------------

section("9. MEMBERSHIP AND LENGTH")

print("UART exists:", "UART" in data)
print("I2C exists:", "I2C" in data)

print("Number of entries:", len(data))


# ------------------------------------------------------------
# 10. Update
# ------------------------------------------------------------

section("10. UPDATE")

data.update({
    "I2C": 400000,
    "CAN": 500000
})

print("After update:", data)


# ------------------------------------------------------------
# 11. Copy
# ------------------------------------------------------------

section("11. COPY")

original = UserDict({
    "A": 10,
    "B": 20
})

copied = original.copy()

copied["C"] = 30

print("Original:", original)
print("Copied:", copied)


# ------------------------------------------------------------
# 12. Clear
# ------------------------------------------------------------

section("12. CLEAR")

data.clear()

print("After clear:", data)


# ------------------------------------------------------------
# 13. Custom dictionary: uppercase keys
# ------------------------------------------------------------

section("13. CUSTOM DICTIONARY - UPPERCASE KEYS")


class UppercaseDict(UserDict):

    def __setitem__(self, key, value):
        key = str(key).upper()
        self.data[key] = value

    def __getitem__(self, key):
        key = str(key).upper()
        return self.data[key]

    def __contains__(self, key):
        key = str(key).upper()
        return key in self.data


config = UppercaseDict()

config["uart"] = 115200
config["spi"] = 1000000

print("Configuration:", config)
print("UART:", config["uart"])
print("Contains SPI:", "spi" in config)


# ------------------------------------------------------------
# 14. Custom dictionary: validate values
# ------------------------------------------------------------

section("14. CUSTOM DICTIONARY - VALUE VALIDATION")


class PositiveValueDict(UserDict):

    def __setitem__(self, key, value):

        if not isinstance(value, (int, float)):
            raise TypeError("Value must be numeric")

        if value < 0:
            raise ValueError("Value cannot be negative")

        self.data[key] = value


register_values = PositiveValueDict()

register_values["CONTROL"] = 100
register_values["STATUS"] = 25

print("Register values:", register_values)

try:
    register_values["ERROR"] = -10
except ValueError as error:
    print("Validation error:", error)

try:
    register_values["DATA"] = "INVALID"
except TypeError as error:
    print("Type error:", error)


# ------------------------------------------------------------
# 15. Custom dictionary: protected keys
# ------------------------------------------------------------

section("15. PROTECTED CONFIGURATION KEYS")


class ProtectedConfig(UserDict):

    def __init__(self, initialdata=None, protected=None):

        # Initialize protected keys FIRST.
        self.protected = set(protected or [])

        # Initialize UserDict AFTER protected is available.
        super().__init__(initialdata or {})

    def __setitem__(self, key, value):

        if key in self.protected and key in self.data:
            raise PermissionError(
                f"{key} is protected and cannot be changed"
            )

        self.data[key] = value

    def __delitem__(self, key):

        if key in self.protected:
            raise PermissionError(
                f"{key} is protected and cannot be deleted"
            )

        del self.data[key]


config = ProtectedConfig(
    {"CPU": "ARM", "RAM": "4GB"},
    protected={"CPU"}
)

print("Initial config:", config)

config["RAM"] = "8GB"

try:
    config["CPU"] = "x86"
except PermissionError as error:
    print("Modification blocked:", error)

try:
    del config["CPU"]
except PermissionError as error:
    print("Deletion blocked:", error)

print("Final config:", config)


# ------------------------------------------------------------
# 16. Custom dictionary: read-only
# ------------------------------------------------------------

section("16. READ-ONLY DICTIONARY")


class ReadOnlyDict(UserDict):

    def __init__(self, initialdata=None):

        # Allow modifications during initialization.
        self._readonly = False

        # Load initial dictionary data.
        super().__init__(initialdata or {})

        # Enable read-only protection after initialization.
        self._readonly = True

    def __setitem__(self, key, value):

        if self._readonly:
            raise TypeError("Dictionary is read-only")

        self.data[key] = value

    def __delitem__(self, key):

        if self._readonly:
            raise TypeError("Dictionary is read-only")

        del self.data[key]

    def clear(self):

        if self._readonly:
            raise TypeError("Dictionary is read-only")

        self.data.clear()

    def pop(self, key, *args):

        if self._readonly:
            raise TypeError("Dictionary is read-only")

        return self.data.pop(key, *args)

    def popitem(self):

        if self._readonly:
            raise TypeError("Dictionary is read-only")

        return self.data.popitem()

    def update(self, *args, **kwargs):

        if self._readonly:
            raise TypeError("Dictionary is read-only")

        return super().update(*args, **kwargs)

    def setdefault(self, key, default=None):

        if key in self.data:
            return self.data[key]

        if self._readonly:
            raise TypeError("Dictionary is read-only")

        return self.data.setdefault(key, default)


readonly = ReadOnlyDict({
    "DEVICE": "UART",
    "BAUDRATE": 115200
})

print("Read-only config:", readonly)
print("Device:", readonly["DEVICE"])

try:
    readonly["BAUDRATE"] = 9600
except TypeError as error:
    print("Modification blocked:", error)

try:
    readonly.update({"DEVICE": "SPI"})
except TypeError as error:
    print("Update blocked:", error)

try:
    del readonly["DEVICE"]
except TypeError as error:
    print("Deletion blocked:", error)

try:
    readonly.clear()
except TypeError as error:
    print("Clear blocked:", error)


# ------------------------------------------------------------
# 17. Practical example: Embedded configuration
# ------------------------------------------------------------

section("17. EMBEDDED DEVICE CONFIGURATION")


class DeviceConfig(UserDict):

    def __setitem__(self, key, value):

        key = key.upper()

        if key == "BAUDRATE":
            if not isinstance(value, int):
                raise TypeError("Baudrate must be an integer")

            if value <= 0:
                raise ValueError("Baudrate must be positive")

        if key == "CLOCK":
            if not isinstance(value, int) or value <= 0:
                raise ValueError("Clock must be a positive integer")

        self.data[key] = value


device = DeviceConfig()

device["baudrate"] = 115200
device["clock"] = 100000000
device["interface"] = "UART"

print("Device configuration:", device)

try:
    device["baudrate"] = -9600
except ValueError as error:
    print("Configuration error:", error)


# ------------------------------------------------------------
# 18. UserDict vs dict
# ------------------------------------------------------------

section("18. USERDICT VS DICT")

normal = {
    "UART": 115200
}

custom = UserDict({
    "UART": 115200
})

print("Normal dictionary:", normal)
print("UserDict:", custom)

print("Normal type:", type(normal))
print("UserDict type:", type(custom))

print("UserDict is dict subclass:",
      issubclass(UserDict, dict))

print("UserDict is MutableMapping subclass:",
      issubclass(UserDict, __import__(
          "collections.abc",
          fromlist=["MutableMapping"]
      ).MutableMapping))


# ------------------------------------------------------------
# 19. Characteristics
# ------------------------------------------------------------

section("19. USERDICT CHARACTERISTICS")

print("""
1. UserDict belongs to the collections module.
2. It is a wrapper around a normal dictionary.
3. Its internal dictionary is accessible through .data.
4. It is designed for dictionary customization.
5. It supports normal dictionary-like operations.
6. Custom behaviour can be implemented by overriding methods.
7. It is useful for validation and access control.
8. It is a MutableMapping implementation.
9. UserDict is not a subclass of the built-in dict.
10. It adds a wrapper layer around the underlying dictionary.
""")


# ------------------------------------------------------------
# 20. Time complexity
# ------------------------------------------------------------

section("20. TIME COMPLEXITY")

print("""
Operation                 Average Complexity
------------------------------------------------
Access by key             O(1)
Insert                    O(1)
Update                    O(1)
Delete                    O(1)
Membership test           O(1)
Iteration                 O(n)
Copy                      O(n)

Note:
    UserDict delegates most storage operations to
    its internal dictionary.

    Custom validation and overridden methods can
    introduce additional processing costs.
""")

print("\nEnd of UserDict demonstration.")

# ------------------------------------------------------------
'''
Notes:

UserDict is a wrapper around a normal Python dictionary. It is useful when you want to create your own dictionary class and customize its behaviour without directly inheriting from the built-in dict.

For example, we can create:
- A dictionary that converts all keys to uppercase.
- A dictionary that prevents modification of protected keys.
- A dictionary that validates values.
- A configuration dictionary for embedded devices.


dict vs UserDict
Feature	dict	UserDict
Built-in container	Yes	No
Wraps an internal dictionary	No	Yes (.data)
Direct inheritance customization	Yes	Yes
Convenient customization	Requires care	Designed for it
Underlying storage	Hash table	Wrapped dictionary

# ------------------------------------------------------------
Output:

=================================================================
1. CREATING USERDICT
=================================================================
Devices: {'UART': 115200, 'SPI': 1000000, 'I2C': 400000}
Type: <class 'collections.UserDict'>

=================================================================
2. USERDICT FROM NORMAL DICT
=================================================================
System information: {'CPU': 'ARM', 'RAM': '4GB', 'OS': 'Ubuntu'}

=================================================================
3. ACCESSING ELEMENTS
=================================================================
CPU: ARM
RAM: 4GB
Storage: UNKNOWN

=================================================================
4. ADDING AND UPDATING
=================================================================
Updated information: {'CPU': 'ARM', 'RAM': '8GB', 'OS': 'Ubuntu', 'STORAGE': '64GB'}

=================================================================
5. DELETING ELEMENTS
=================================================================
After deletion: {'CPU': 'ARM', 'RAM': '8GB', 'OS': 'Ubuntu'}
Removed OS: Ubuntu
Remaining: {'CPU': 'ARM', 'RAM': '8GB'}

=================================================================
6. INTERNAL DATA ATTRIBUTE
=================================================================
UserDict: {'UART': 115200, 'SPI': 1000000}
Internal data: {'UART': 115200, 'SPI': 1000000}
Internal data type: <class 'dict'>

=================================================================
7. ITERATION
=================================================================
UART : 115200
SPI : 1000000

=================================================================
8. KEYS VALUES ITEMS
=================================================================
Keys: ['UART', 'SPI']
Values: [115200, 1000000]
Items: [('UART', 115200), ('SPI', 1000000)]

=================================================================
9. MEMBERSHIP AND LENGTH
=================================================================
UART exists: True
I2C exists: False
Number of entries: 2

=================================================================
10. UPDATE
=================================================================
After update: {'UART': 115200, 'SPI': 1000000, 'I2C': 400000, 'CAN': 500000}

=================================================================
11. COPY
=================================================================
Original: {'A': 10, 'B': 20}
Copied: {'A': 10, 'B': 20, 'C': 30}

=================================================================
12. CLEAR
=================================================================
After clear: {}

=================================================================
13. CUSTOM DICTIONARY - UPPERCASE KEYS
=================================================================
Configuration: {'UART': 115200, 'SPI': 1000000}
UART: 115200
Contains SPI: True

=================================================================
14. CUSTOM DICTIONARY - VALUE VALIDATION
=================================================================
Register values: {'CONTROL': 100, 'STATUS': 25}
Validation error: Value cannot be negative
Type error: Value must be numeric

=================================================================
15. PROTECTED CONFIGURATION KEYS
=================================================================
Initial config: {'CPU': 'ARM', 'RAM': '4GB'}
Modification blocked: CPU is protected and cannot be changed
Deletion blocked: CPU is protected and cannot be deleted
Final config: {'CPU': 'ARM', 'RAM': '8GB'}

=================================================================
16. READ-ONLY DICTIONARY
=================================================================
Read-only config: {'DEVICE': 'UART', 'BAUDRATE': 115200}
Device: UART
Modification blocked: Dictionary is read-only
Update blocked: Dictionary is read-only
Deletion blocked: Dictionary is read-only
Clear blocked: Dictionary is read-only

=================================================================
17. EMBEDDED DEVICE CONFIGURATION
=================================================================
Device configuration: {'BAUDRATE': 115200, 'CLOCK': 100000000, 'INTERFACE': 'UART'}
Configuration error: Baudrate must be positive

=================================================================
18. USERDICT VS DICT
=================================================================
Normal dictionary: {'UART': 115200}
UserDict: {'UART': 115200}
Normal type: <class 'dict'>
UserDict type: <class 'collections.UserDict'>
UserDict is dict subclass: False
UserDict is MutableMapping subclass: True

=================================================================
19. USERDICT CHARACTERISTICS
=================================================================

1. UserDict belongs to the collections module.
2. It is a wrapper around a normal dictionary.
3. Its internal dictionary is accessible through .data.
4. It is designed for dictionary customization.
5. It supports normal dictionary-like operations.
6. Custom behaviour can be implemented by overriding methods.
7. It is useful for validation and access control.
8. It is a MutableMapping implementation.
9. UserDict is not a subclass of the built-in dict.
10. It adds a wrapper layer around the underlying dictionary.


=================================================================
20. TIME COMPLEXITY
=================================================================

Operation                 Average Complexity
------------------------------------------------
Access by key             O(1)
Insert                    O(1)
Update                    O(1)
Delete                    O(1)
Membership test           O(1)
Iteration                 O(n)
Copy                      O(n)

Note:
    UserDict delegates most storage operations to
    its internal dictionary.

    Custom validation and overridden methods can
    introduce additional processing costs.


End of UserDict demonstration.


'''

