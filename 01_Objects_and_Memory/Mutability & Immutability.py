import copy
# Immutable Objects...

# Immutable objects cannot be changed after creation (Ex: int, float, str, tuple).
# Updating a variable can make it reference to a new object.
# The original object remains unchanged.
# Modifying an immutable object directly raises an error.

x = 100
print(id(x))

x = x + 50
print(id(x))

# Mutable Objects...

# Mutable objects can be modified after creation (Ex: list, dict, set).
# Elements can be added, removed, or updated.
# The object's identity remains the same during in-place changes.
# Useful for frequent updates without copying the entire collection.

colors = ["red", "blue"]
print(id(colors))

colors.append("green")
print(id(colors))

# Shared References (Aliasing)...

# Assignment does not copy an object.
# Multiple variables can point to the same object(this is called aliasing).
# Changing a shared mutable object affects all its references.
# Reassigning a variable does not modify the original object.

list_a = [1, 2, 3]
list_b = list_a

list_b.append(18)

print(list_a)
print(list_b)

# Breaking the link (copying)..

# Copying creates a separate list object.
# Use .copy or [:] to copy a list.
# Both create a shallow copy.
# The outer list is independent.
# Nested mutable objects are still shared.
# Use copy.deepcopy() when nested objects also need independent copies.

original = [1, 2, 3, 4]

copy1 = original.copy()
copy2 = original[:]

copy1.append(5)
copy2.append(6)

print(original)
print(copy1)
print(copy2)

# Shallow Copy...

l1 = [1, 2, 3]
l2 = l1.copy()

print(l1)
print(l2)
l1.append(10)
print(l1)
print(l2)


l3 = [1, 2, [3, 4]]
l4 = l3.copy()

print(l3)
print(l4)
l3.append(10)
print(l3)
print(l4)

l3[2].append(5)
print(l3) # [1, 2, [3, 4, 5], 10]
print(l4) # [1, 2, [3, 4, 5]]

# Deep Copy..
l5 = [1, 2, [3, 4]]
l6 = copy.deepcopy(l5)

print(l5)
print(l6)
l5.append(10)
print(l5)
print(l6)

l5[2].append(5)
print(l5) # [1, 2, [3, 4, 5], 10]
print(l6) # [1, 2, [3, 4]]
