# get()        Returns the value for specified key in the dictionary
# keys()       Returns a copy of dictionary's keys
# items()      Returns a copy for dictionary's key value pair
# values()     Returns a copy of the values in the dictionary
# pop()        Removes the item with the specified key
# popitem()    Removes the arbitrary key:value pair
# update()     Adds the specified key-value pairs to dictionary
# copy()       Returns a copy of the dictionary
# clear()      Removes all the elements from the dictionary



dict_methods={1:20,2:30,3:40,4:50}

print(dict_methods[1])

dict_strings={'qa':"QA unvironment","Dev":"development","Prd":"production"}

print(dict_strings.keys())
print(dict_strings.values())
print(dict_strings.items())
dict_strings.update({"qa":"Testing"})
print(dict_strings.get('qa'))

