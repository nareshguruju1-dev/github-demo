"""list.append(x)• Add an item to the end of the list.
list.insert(i, x)• Insert an item at a given position.
list.remove(x)• Remove the first item from the list whose value is equal to x.
list.pop([i])• Remove the item at the given position in the list, and return it.
If no index is specified, a.pop() removes and returns the last item in the list.
list.index(x[, start[, end]])• Return zero-based index in the list of the first item whose value is equal to x.
list.count(x)• Return the number of times x appears in the list.
list.sort(*, key=None, reverse=False)• Sort the items of the list in place.
list.reverse()• Reverse the elements of the list in place.
list.copy()• Return a shallow copy of the list. Equivalent to a[:].
list.clear() • Remove all items from the list. Equivalent to del a[:]."""

cities=["Hydesrbad","Delhi","Banglore","Melborne"]
x=[10,20,30,40,50,60.70]

y="Naresh"

cities.append("Oakville")

print(cities)

cities.insert(3,"Toronto")

print(cities)
cities.remove("Toronto")
print(cities)
cities.pop(2)
print(cities.index("Delhi"))

