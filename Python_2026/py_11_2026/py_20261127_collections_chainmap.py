"""
File    : py_20261127_collections_chainmap.py
Date    : 2026-11-27
Module  : collections
Topic   : ChainMap

Description:
    ChainMap combines multiple dictionaries into one logical mapping.

    Lookup:
        Searches mappings from first to last.

    Update:
        Writes are applied to the first mapping.

    Original dictionaries remain independent.
"""

from collections import ChainMap


# --------------------------------------------------
# 1. ChainMap Creation
# --------------------------------------------------

print("\n1. ChainMap Creation")

defaults = {
    "timeout": 10,
    "debug": False,
    "retry": 3
}

custom = {
    "timeout": 30,
    "debug": True
}

config = ChainMap(custom, defaults)

print("ChainMap:", config)
print("Mappings:", config.maps)


# --------------------------------------------------
# 2. Accessing Elements
# --------------------------------------------------

print("\n2. Accessing Elements")

print("Timeout:", config["timeout"])
print("Debug:", config["debug"])
print("Retry:", config["retry"])

# Lookup searches mappings from left to right.
# custom has higher priority than defaults.


# --------------------------------------------------
# 3. Accessing Missing Keys
# --------------------------------------------------

print("\n3. Accessing Missing Keys")

print("Log level:", config.get("log_level", "INFO"))

# Direct indexing of a missing key raises KeyError.
# print(config["log_level"])


# --------------------------------------------------
# 4. Adding Elements
# --------------------------------------------------

print("\n4. Adding Elements")

config["log_level"] = "DEBUG"

print("Updated ChainMap:", config)
print("Custom dictionary:", custom)
print("Default dictionary:", defaults)

# New elements are inserted into the first mapping.


# --------------------------------------------------
# 5. Updating Elements
# --------------------------------------------------

print("\n5. Updating Elements")

config["timeout"] = 60

print("Updated timeout:", config["timeout"])
print("Custom dictionary:", custom)
print("Default dictionary:", defaults)

# The original defaults dictionary remains unchanged.


# --------------------------------------------------
# 6. Deleting Elements
# --------------------------------------------------

print("\n6. Deleting Elements")

del config["debug"]

print("After deletion:", config)

# Deletion is allowed only if the key exists
# in the first mapping.

# del config["retry"]
# This raises KeyError because retry exists
# only in the second mapping.


# --------------------------------------------------
# 7. Iterating Through ChainMap
# --------------------------------------------------

print("\n7. ChainMap Iteration")

for key, value in config.items():
    print(f"{key} : {value}")


# --------------------------------------------------
# 8. Number of Elements
# --------------------------------------------------

print("\n8. ChainMap Length")

print("Number of unique keys:", len(config))


# --------------------------------------------------
# 9. Creating New Child Mapping
# --------------------------------------------------

print("\n9. Creating Child Mapping")

development = config.new_child()

development["debug"] = True
development["timeout"] = 100

print("Development:", development)
print("Original config:", config)

# new_child() adds a new empty dictionary
# at the beginning of the mapping chain.


# --------------------------------------------------
# 10. Accessing Parent Mapping
# --------------------------------------------------

print("\n10. Parent Mapping")

parent = development.parents

print("Parent ChainMap:", parent)
print("Parent timeout:", parent["timeout"])


# --------------------------------------------------
# 11. Multiple Configuration Layers
# --------------------------------------------------

print("\n11. Multiple Configuration Layers")

system_config = {
    "timeout": 10,
    "retry": 2,
    "log_level": "WARNING"
}

application_config = {
    "timeout": 30,
    "log_level": "INFO"
}

user_config = {
    "timeout": 60
}

runtime_config = {
    "debug": True
}

final_config = ChainMap(
    runtime_config,
    user_config,
    application_config,
    system_config
)

print("Final configuration:")

for key, value in final_config.items():
    print(f"{key}: {value}")


# --------------------------------------------------
# 12. Updating a Lower-Level Dictionary
# --------------------------------------------------

print("\n12. Updating Original Dictionary")

system_config["retry"] = 5

print("Updated retry:", final_config["retry"])

# ChainMap references original dictionaries.
# Changes to those dictionaries are visible.


# --------------------------------------------------
# 13. Maps Attribute
# --------------------------------------------------

print("\n13. Maps Attribute")

for index, mapping in enumerate(final_config.maps):
    print(f"Mapping {index}: {mapping}")


# --------------------------------------------------
# 14. Copying ChainMap
# --------------------------------------------------

print("\n14. ChainMap Copy")

copied_config = final_config.new_child()

print("Original:", final_config)
print("Child:", copied_config)

# new_child() creates a new leading dictionary,
# while retaining references to the parent mappings.


# --------------------------------------------------
# 15. ChainMap Characteristics
# --------------------------------------------------

print("\n15. ChainMap Characteristics")

print("Combines multiple mappings : Yes")
print("Copies original dictionaries: No")
print("Lookup priority             : Left to right")
print("Writes                      : First mapping")
print("Deletes                     : First mapping only")
print("Original dictionaries       : Remain independent")
print("Nested dictionaries         : Not merged recursively")


# --------------------------------------------------
# 16. Time Complexity
# --------------------------------------------------

print("\n16. Approximate Time Complexity")

print("Lookup       : O(k) worst case")
print("Write        : O(1) average")
print("Delete       : O(1) average")
print("Iteration    : O(n + k) approximate")

# k = number of mappings
# n = number of unique keys

print("\nChainMap practice completed.")

# --------------------------------------------------
# Output:

'''
1. ChainMap Creation
ChainMap: ChainMap({'timeout': 30, 'debug': True}, {'timeout': 10, 'debug': False, 'retry': 3})
Mappings: [{'timeout': 30, 'debug': True}, {'timeout': 10, 'debug': False, 'retry': 3}]

2. Accessing Elements
Timeout: 30
Debug: True
Retry: 3

3. Accessing Missing Keys
Log level: INFO

4. Adding Elements
Updated ChainMap: ChainMap({'timeout': 30, 'debug': True, 'log_level': 'DEBUG'}, {'timeout': 10, 'debug': False, 'retry': 3})
Custom dictionary: {'timeout': 30, 'debug': True, 'log_level': 'DEBUG'}
Default dictionary: {'timeout': 10, 'debug': False, 'retry': 3}

5. Updating Elements
Updated timeout: 60
Custom dictionary: {'timeout': 60, 'debug': True, 'log_level': 'DEBUG'}
Default dictionary: {'timeout': 10, 'debug': False, 'retry': 3}

6. Deleting Elements
After deletion: ChainMap({'timeout': 60, 'log_level': 'DEBUG'}, {'timeout': 10, 'debug': False, 'retry': 3})

7. ChainMap Iteration
timeout : 60
debug : False
retry : 3
log_level : DEBUG

8. ChainMap Length
Number of unique keys: 4

9. Creating Child Mapping
Development: ChainMap({'debug': True, 'timeout': 100}, {'timeout': 60, 'log_level': 'DEBUG'}, {'timeout': 10, 'debug': False, 'retry': 3})
Original config: ChainMap({'timeout': 60, 'log_level': 'DEBUG'}, {'timeout': 10, 'debug': False, 'retry': 3})

10. Parent Mapping
Parent ChainMap: ChainMap({'timeout': 60, 'log_level': 'DEBUG'}, {'timeout': 10, 'debug': False, 'retry': 3})
Parent timeout: 60

11. Multiple Configuration Layers
Final configuration:
timeout: 60
retry: 2
log_level: INFO
debug: True

12. Updating Original Dictionary
Updated retry: 5

13. Maps Attribute
Mapping 0: {'debug': True}
Mapping 1: {'timeout': 60}
Mapping 2: {'timeout': 30, 'log_level': 'INFO'}
Mapping 3: {'timeout': 10, 'retry': 5, 'log_level': 'WARNING'}

14. ChainMap Copy
Original: ChainMap({'debug': True}, {'timeout': 60}, {'timeout': 30, 'log_level': 'INFO'}, {'timeout': 10, 'retry': 5, 'log_level': 'WARNING'})
Child: ChainMap({}, {'debug': True}, {'timeout': 60}, {'timeout': 30, 'log_level': 'INFO'}, {'timeout': 10, 'retry': 5, 'log_level': 'WARNING'})

15. ChainMap Characteristics
Combines multiple mappings : Yes
Copies original dictionaries: No
Lookup priority             : Left to right
Writes                      : First mapping
Deletes                     : First mapping only
Original dictionaries       : Remain independent
Nested dictionaries         : Not merged recursively

16. Approximate Time Complexity
Lookup       : O(k) worst case
Write        : O(1) average
Delete       : O(1) average
Iteration    : O(n + k) approximate

ChainMap practice completed.

'''

