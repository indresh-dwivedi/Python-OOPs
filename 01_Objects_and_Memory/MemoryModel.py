# In Python, everything is an object.
# Variable are names that reference objects.
# Objects exists in memory.
# Assignment (=) connects a variable name to an object.
# Reassignment changes the reference, not the original object.
# Multiple variables can reference the same object.

x = 100
print(x) # 100

x = 200
print(x) # 200

# Three properties of every object..

# (1)Identity -> Unique identifier of an object, obtained using id().
# (2)Type -> Defines the object's data type and supported operations, obtained using type().
# (3)Value -> Actual data represented by the object.

# Important Note ->

# An object's identity stays unchanged during its lifetime.
# Variables can reference objects of different types.
# id() returns an identity number, not necessarily a memory address.


course = "OOPs in Python"

print(course)
print(id(course))
print(type(course))

# Shared references (aliasing)..

# Aliasing: Two or more variables can reference the same object.
# Assignment does not automatically copy an object.
# Changes to a shared mutable object are visible through all its references.

a = [10, 20, 30]
b = a

print(a is b) # True

b.append(40)

print(a) # [10, 20, 30, 40]
print(b) # [10, 20, 30, 40]


# Identity vs Equality (is vs ==)

# == compares the value of two objects.
# is checks whether both references point the same object.
# Two objects can have equal values but different identities.
# Use == for value comparison.
# Use is mainly for identity checks, such as x is None.

list_1 = [1, 2, 3]
list_2 = [1, 2, 3]

print(list_1 == list_2) # True
print(list_1 is list_2) # False

# Everything really is an Object..

# Numbers, Strings, lists and dictionaries are objects.
# Functions, classes and modules are also objects.
# Function can be assigned to other variables.
# A function can be called through any name referencing it.
# This enables functional programming.

my_print = print

my_print("Hello Python!")
