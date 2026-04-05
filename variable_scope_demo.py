
y=10    #Global Variable Can bee access from any where
def demo1():
    z=20 #local variable cann be accessed from only function.
    global x  #declared as global varible can be accessed from any where.
    x=10 #Globle variable cab accesse only in the function
    print(x)
    def demo2():
        print(x)  #Enclosing variable in the functions.Variable defined in the Parent can be accessed by the child.

    demo2()

def demo3():
    print(z)  #Cant be access as this is the local variable of Demo1.


def demo4():
    print(x)



demo1()

#demo4()

#Local variable cab accesse only in the function