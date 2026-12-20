# Object Behaviour...
# Python objects contain both data and behaviour.
# Built-in functions and operators work differently depending on the object.
# Python uses special methods to define these behaviours.
# These methods are called dunder methods (double underscore).
# Ex: __len__(), __str__(), __add__().

nums = [1, 2, 3, 4]
print(len(nums))

# Python uses the list's __len__() method to get its length.


# The length protocol - __len__()...

# len() returns the number of items in an object.
# Internally, python invokes the object's __len__() special method.
# Lists, Strings, tuples and dictionaries implement this method.
# Custom objects can also support len() by defining __len__().

numbers = [10, 20, 30]
name = "Python"

print(len(numbers))
print(numbers.__len__())

print(len(name))
print(name.__len__())

# String representation: __str__()

# __str__() defines how an object appears as text.
# str() uses this method to get a string representation.
# print() use string conversion when displaying objects.
# Each data type controls it's own text representation.

number = 18
items = [1, 2, 3]

print(str(number))
print(number.__str__())

print(str(items))
print(items.__str__())

# Operators are methods too - __add__()

# Operators like +, -, * use special methods.
# + typically invokes __add__().
# The object's type determines the operation.
# Integers perform addition, strings perform concantenation.
# This is an example of operator overloading.

a = 18
b = 45

print(a + b)
print(a.__add__(b))

x = "Hello"
y = " Python"

print(x + y)
print(x.__add__(y))

# Why dunder methods matter...

# Provides a consistent interface across different types.
# Allow custom objects to support built-in functions.
# Make code easier to read and extend.
# Enable custom behaviour for operators.
# Form the foundation of Python's object-oriented model.

class ShoppingCart:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

cart = ShoppingCart(["Laptop", "Keyboard"])
print(len(cart))

# Note -->> Python provides common syntax for operations, while objects define how those operations behave through special methods.
