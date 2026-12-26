# Everything in Python is an object.
# Built-in objects have meaningful representations.
# Custom objects do not automatically behave the same way.
# Dunder methods allow us to customize object behaviour.

# Three special methods:

# (i) __str__ - Human-readable represenation.
# (ii) __repr__ - Developer-friendly representation.
# (iii) __eq__ - Logical equality between objects.


# Default Behaviour of Objects...

# Default object representation contains the class name and an identity related address.
# Two objects can contains exactly the same data.
# By default, custom classes compare objects based on identity.
# Same data does not necessarily mean same object.

class Course:
    def __init__(self, name, price):
        self.name = name
        self.price = price

c1 = Course("Python", 999)
c2 = Course("Python", 999)

print(c1)
print(c1 == c2)
print(c1 is c2)

# User friendly representation (__str__)...

# Defines how an object is displayed to users.
# Must return a string.
# Automatically called by str() and print().
# Makes object output meaningful and readable.

class Course1:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} course - Rs. {self.price}"

c1 = Course1("Python", 500)

print(c1)
print(str(c1))

# Developer friendly representation (__repr__)...

# Provides a precise representation of an object.
# Mainly intended for developers.
# Useful for debugging and inspecting objects.
# Ideally resembles code that can recreate the object.
# Must return a string.
# Automatically used by __repr__().
# Containers use __repr__ to display their elements.

class Course2:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} course - Rs. {self.price}"

    def __repr__(self):
        return f"Course2({self.name!r}, {self.price!r})"

c1 = Course2("Python", 999)
c2 = Course2("DSA", 1999)

print(c1)
print(repr(c1))
print([c1])

l = [c1, c2]
print(l)

# Customizing equality (__eq__ )...

# Defines how objects are compared using ==.
# Accepts self and other as parameters.
# Allows equality based on object data.
# We decide which attributes determinte equality.
# Check the type before accessing attributes.
# Return NotImplemented for unsupported comparisons.

# What is NotImplemented ?

# A special built-in Python value.
# Indicates that a comparison is unsupported.
# Allows python to try the other object's comparison method.
# If neither supports equality, python falls back to identity.
# Different from NotImplementedError, which is an exception.

class Course3:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __eq__(self, other):
        if not isinstance(other, Course3):
            return NotImplemented

        return (self.name == other.name and self.price == other.price)

c1 = Course3("Python", 444)
c2 = Course3("Python", 444)
c3 = Course3("DSA", 1444)

print(c1 == c2)
print(c2 == c3)
print(c1 == c3)
print(c1 is c2)
