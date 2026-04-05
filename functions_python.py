


# max()      Returns the largest item in an iterable
# min()      Returns the smallest item in an iterable
# iter()     Returns an iterator object
# reversed() Returns a reversed iterator
# next()     Returns the next item in an iterable
# slice()    Returns a slice object
# sorted()   Returns a sorted list
# sum()      Sums the items of an iterator
# input()    Allows user to input value


tuples=(3,4,5,6,4,3,5,7)
x=max(tuples) # max()      Returns the largest item in an iterable
y=min(tuples) # min()      Returns the smallest item in an iterable

z=iter(tuples)   #Returns an iterator object
k=reversed(tuples) #Returns a reversed iterator
print(x)
print(y)
print(next(z))
print(next(k))
print(next(z))
print(next(k))
print(next(z))
print(next(k))
print(next(z))

#Slice     Returns a slice object
x=slice(2,5,1)
print(tuples[x])

#sorted

print(sorted(tuples))

#sum

print(sum(tuples))

t=input("What is your name darling") # input()    Allows user to input value

print("oooooh"+t ,"Nice name")