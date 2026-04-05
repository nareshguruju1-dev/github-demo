list1=["India","pakisthan","russia","china","Canada"]
list2=["Delhi","karachi","mascow","beiging","Ottawa"]


# s= zip(list1,list2)
#
# print(s)

for x,y in zip(list1,list2):
    print(x,y)

# example 2

buying_price=[45,50,60,70,80,100]
selling_price=[60,80,90,100,120]

for x,y in zip(buying_price,selling_price):
    print("The profit is",y-x)

    # example 3

buying_price_tuple = (45, 50, 60, 70, 80, 100)
selling_price = ([60, 80, 90, 100, 120])

for k, z in zip(buying_price, selling_price):
    print("The tuple profit is", z - k)


    # example 4

buying_price_set = {45, 50, 60, 70, 80, 100}
selling_set = {60, 80, 90, 100, 120}

for a, b in zip(buying_price_set, selling_set):
    print("The tuple profit is", a - b)