# Object Introspection...

# Everything in python is an object.
# Objects expose information about themselves.
# Inspecting objects at runtime is called introspection.
# It helps us discover types, attributes and methods.
# Useful for debugging and exploring unfamiliar objects.

# Python Provides three important introspection tools :
# (1) type() - what kind of object is it.
# (2) dir() - what attributes and methods does it have.
# (3) help() - how do we use it.

x = "Hello Python"

# print(type(x))
# print(dir(x))
# help(str)

# Identifying Objects with type()...

# Returns the class of an object.
# Helps verify the actual data type at runtime.
# Useful when a variable contains an unexpected type.
# Allows type-based decision making.

x = 100
y = "Python"
z = [10, 20, 30]

print(type(x))
print(type(y))
print(type(z))
#.....
data = "100"

if type(data) is str:
    data = int(data)

print(f"Total: {data + 50}")

# Exploring attributes with dir()...

# Returns a list of attributes and method names.
# Helps discover available operations.
# Includes both public and special methods.
# Does not execute any of these methods.
# Particularly useful when exploring unfamiliar objects.

numbers = [1, 2, 3]
name = "Python"

# print(dir(numbers))
# print(dir(name))

# ['__add__', '__class__', '__contains__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mod__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__rmod__', '__rmul__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', 'capitalize', 'casefold', 'center', 'count', 'encode', 'endswith', 'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum', 'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier', 'islower', 'isnumeric', 'isprintable', 'isspace', 'istitle', 'isupper', 'join', 'ljust', 'lower', 'lstrip', 'maketrans', 'partition', 'removeprefix', 'removesuffix', 'replace', 'rfind', 'rindex', 'rjust', 'rpartition', 'rsplit', 'rstrip', 'split', 'splitlines', 'startswith', 'strip', 'swapcase', 'title', 'translate', 'upper', 'zfill']

public_attrs = []

for attr in dir(name):
    if not attr.startswith("__"):
        public_attrs.append(attr)

# print(public_attrs)

# Reading documentation with help()...

# Displays documentation about an object.
# Explains what a method does.
# Shows parameters and usage information.
# Often uses the object's docstring.
# Can inspect classes, functions, methods and modules.

help(str.upper)

# The introspection workflow...
# - Identify the object using type()
# - Discover its capabilities using dir()
# - Understand their usage using help()
# - Perform the required operation.

import math

print(type(math))
# print(dir(math))

help(math.trunc)
print(math.trunc(5.9))

# Introspecting in debugging...

# Detect unexpected data types.
# Check whether an attribute exists.
# Discovered supported methods.
# Understand unfamiliar APIs.
# Verify assumption at runtime.

data = (1, 2, 3)
print(type(data))
print('append' in dir(data))
# data.append(4)
