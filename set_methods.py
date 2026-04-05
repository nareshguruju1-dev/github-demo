# add(elem) - Add element elem to the set.
# remove(elem) - Remove element elem from the set. Raises KeyError if elem is not present.
# discard(elem) - Remove element from the set if it is present.
# pop() - Remove and return an arbitrary element from the set. Raises KeyError if the set is empty.
# clear() - Remove all elements from the set.

# Joining two sets
# union()
# update()

# Keep only duplicates
# intersection()
# intersection_update()

# Keep all excluding duplicates
# symmetric_difference()
# symmetric_difference_update()

# Returns set containing difference between two or more sets
# difference()
# difference_update()

# issubset()
# issuperset()

x={10,20,30,40,40}
y=[10,20,30,40,40]

print(x)
print(y)
y.clear()
print(y)


a={"Hyderabad","Banglore","pune","Kashmir"}
b={"Srinagar","Mombay","Shima","ArunachalPradesh","Kashmir"}


k=a.difference(b)

print(k)


