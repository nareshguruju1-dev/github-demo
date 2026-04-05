#get() returns the value of specified key in the dictonary
#keys() returns the copys of dictonary keys
#items() returns the key and values in the dictonarys
#value() returns the values in the dcitionarys
#pop() removes the key and value of specified keys
#popitems() removes the orbitory value of the dictionatys
#update() Add the specfied key_values pairs to dictonarys
#copy() create copy of the dictonary
#clear() remove all elements from the dictionary.



dicturl={"qa":"https://qa.com","stg":"https://stg.com","preprd":"https://preprd.com","preprd":"https://preprd.com"}

# print(dicturl.get("qa"))

#print(dicturl.keys()) #returns all the keys in the dictionarys

#print(dicturl.values()) #gives all the values from the dictionary

#dicturl.pop("qa")  #remove the key and value based on the key provided.

#dicturl.popitem()

#print(dicturl.items()) #remove the key and value of last item in the dictonary.

#dicturl.update({"prepreprd":"https://prepreprd.com"})  #can add the new key value pair using the update method.

dicturl2=dicturl.copy()  # using the copy method we can copy the existing dictionary to the new one


dicturl2.clear()  #using this method we can clear the keys and values from the dictonary.

print(dicturl2)





