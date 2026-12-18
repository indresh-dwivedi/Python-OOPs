# Understanding Python Objects...

# Everything in python is an object and has three important properties - id, type, value.
# Objects can also expose attributes and methods.
# Attributes provide access to data or other properties.
# Methods define actions that an object can perform.


# Accessing data with attributes...

# Attributes are properties associated with an object.
# Use the dot(.) operator to access them.
# Syntax: obj.attribute
# Available attributes depend on object's type.
# Accessing an unavailable attribute raises AttributeError.

z = 3 + 4j

print(z.real)
print(z.imag)
print(type(z))

# Methods are attributes too...

# A method is a callable attribute associated with an object.
# Accessing a method without returns a method object.
# Adding () calls the method.
# A bound method remembers the object it belongs to.
# Methods can be stored in variables and called later.

data = [10, 20]

action = data.append

print(action)
print(callable(action))

action(30)
print(data)

# Modifying attributes...

# Some python objects allow attributes to be added or changed.
# Most built-in types do not allow arbitrary new attributes.
# User-defined functions can store custom attributes. These attributes can hold extra information about the function.
# Custom attributes remain attached to the function object until changed or deleted.


def course_handler():
    print("Watching Python OOPs Course")

course_handler.status = "In Progress"
course_handler.is_watching = True

course_handler()
print(course_handler.status)
print(course_handler.is_watching)
