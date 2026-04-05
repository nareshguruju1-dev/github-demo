try:
    print("Enter the value of x")
    x=int(input())
    print("Enter the value of y")
    y=int(input())
    if y==0:
        print("The decimal value should not be zero")
    print(x/y)

except Exception as e:
    print("It is exception block")
else:
    print(" This is in else block")

finally:
    print("This is displayed every time ")