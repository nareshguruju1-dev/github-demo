# Dictionaries are used to store data in key:value pairs. They are changeable and do not allow duplicate values.
# Defining dictionaries
# Accessing items from dictionary
# Adding items to dictionary
# Removing items from dictionary


dictonary_demo1={1:20,2:30,3:40}
print(dictonary_demo1[1])

dictonary_demo2={"QA":"Testing Environment","Dev":"Dev Environment","PRD":"Production Environment"}

print(dictonary_demo2["QA"])
print(dictonary_demo2)
dictonary_demo2["prd1"]="Production2 Environment"
print(dictonary_demo2)
dictonary_demo2.pop("prd1")
print(dictonary_demo2)