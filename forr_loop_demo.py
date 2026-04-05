

citys_list=["hyderabad","Chennai","Banglore","Pune","Delhi"]

#for x in citys_list:
    #print(x)

citys_tuple=("hyderabad","Chennai","Banglore","Pune","Delhi")
citys_set=[["Telangane","Hyderabad"],["Tamilnadu","Chennai"],["Karnataka","Banglore"]]

citys_dict=dict(citys_set)
print(citys_dict)

#for z,y in citys_set:
    #print("The state name is  "+z ,"and the capital of " +z , "is "  +y)

#for z, y in citys_dict.items():
       # print("The state name is  " + z, "and the capital of " + z, "is " + y)

# nested for loop
for z, y in citys_dict.items():
       print("The state name is  " + z, "and the capital of " + z, "is " + y)
       for k in citys_dict.items():
        print(" the only city is " +k)



cityss=["Hyderabad","delh","mumbai","Calcutta"]

for x in cityss:
    print(x)