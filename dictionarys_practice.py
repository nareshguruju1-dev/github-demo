newdict={"naresh":10,"srikanth":20,"ravinder":30}

new2dict={1:10,2:20,3:30,4:40}

urls={"qa":"https://qa.com","stg":"https://stg","prd":"https://prd"}
print(type(newdict))

print(urls["prd"])

urls["preprd"]="https://preprd"  # adding the key value to the dictionary

urls.pop("stg")


print(urls["preprd"])
for x in newdict:
    print(x)


for y in new2dict:
    print(y)