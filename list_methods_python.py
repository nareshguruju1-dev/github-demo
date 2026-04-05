#List Methods

'''PYTHON LIST METHODS

list.append(x)
Add an item to the end of the list.

list.insert(i, x)
Insert an item at a given position.

list.remove(x)
Remove the first item from the list whose value is equal to x.

list.pop([i])
Remove the item at the given position in the list, and return it. If no index is specified, a.pop() removes and returns the last item in the list.

list.index(x[, start[, end]])
Return zero-based index in the list of the first item whose value is equal to x.

list.count(x)
Return the number of times x appears in the list.

list.sort(*, key=None, reverse=False)
Sort the items of the list in place.

list.reverse()
Reverse the elements of the list in place.

list.copy()
Return a shallow copy of the list. Equivalent to a[:].

list.clear()
Remove all items from the list. Equivalent to del a[:].'''



alist=[10,20,30,40,50,60,70,80,50]
btuple=("srikanth","ravinder",'pavan',"santosh")
cset={10,20,30,"Srikanth","kiran"}
ddictonary={"naresh":10,"Kiran":20,"srikanth":50}

#ListMethods

alist.append(90)# add the number to the list
#print(alist)
alist.insert(3,100)   # adding the number based on the index
#print(alist)
alist.remove(10) # remove the number based on the value
#print(alist)
alist.pop(3)# remove the number based on the index
#print(alist)
#print(alist.index(60))  # give the details of index of position based on the value
print(alist.count(50)) # Count the number present in the list ex: 50 numbers are in2 in the list.
alist.sort()
print(alist)
alist.reverse()
print(alist)
newlist=alist.copy()
print(newlist)
new2list=alist.clear()
print(new2list)


