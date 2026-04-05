citys=("Hyderabad","Toronto","Sidney","Amstradam","france")

for city in citys:

    if city.startswith("Amstr"):
        print("I will not print amstradam")
        break

    print(city)



capitals=("Hyderabad","Toronto","Sidney","Amstradam","france")

for capital in capitals:

    if capital.startswith("Amstr"):
        print("skip and continue")
        continue

    print(capital)
