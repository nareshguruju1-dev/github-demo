# Variable scope in Python - boundary of variables within a program
# Local Scope
# Global Scope
# global keyword
# LEGB rule: Local -> Enclosing -> Global -> Built-in

def sum():
    global x
    x=10
    print(x)   #print is the Built in key word.
    def varscobe_child():
        x = 20
        print(x)
        def grand_child():
            x = 30
            print(x)


        grand_child()
    varscobe_child()

sum()
print(x)

