# What is Encapsulation ?

# It is one of the fundamental principle of OOP.
# Bundles data and related methods inside a class.
# Controls how external code interacts with data.
# Helps prevent invalid object states.
# Hides internal implementation details.
# Improves maintainability and reliability.

# Why do we need controlled access ?

# Python attributes are public by default.
# External code can modify them directly.
# Direct modification bypasses validation.
# Invalid values can break business logic.
# Controlled access helps maintain valid states.

# Single Underscore(_)...

# Indicates an attribute is meant for internal use.
# A naming convention, not an access restriction.
# External code can still read and modify it.
# Often referred to as a protected attribute, informally.

class Student:
    def __init__(self):
        self._progress = 0

student = Student()
print(student._progress)
# student._progress = 150 # discouraged to do this
# print(student._progress)

# Getters and Setters...

# Getters provide controlled read access.
# Setters provide controlled write access.
# Getters can format or transform data.
# Setters can validate incoming values.
# Invalid updates can be rejected.
# Validation logic stays inside the class.

class Student1:
    def __init__(self):
        self._progress = 0

    def get_progress(self):
        return str(self._progress) + "%"

    def set_progress(self, val):
        if val >= 0 and val <= 100:
            self._progress = val
        else:
            raise ValueError("Value must be between 0 and 100")

student = Student1()
print(student.get_progress())
print(student.set_progress(18))
print(student.get_progress())
# print(student.set_progress(118)) # ValueError


# Double Underscore(__) - Name mangling

# Indicates an attribute intended for internal use.
# Python automatically transform its name.
# This transform is called name mangling.
# Prevents accidental access using the original name.
# Avoids naming conflicts in subclasses.
# Does not provide true privacy or security.

class Student2:
    def __init__(self):
        self.__progress = 0

    def get_progress(self):
        return str(self.__progress) + "%"
    
student = Student2()   
#print(student.__progress) # AttributeError
#print(student._Student2__progress)
print(student.get_progress())
print(dir(student))
print(student.__dict__)
