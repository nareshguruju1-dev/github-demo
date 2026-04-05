class inherit:
    def __init__(self):
        print("Class inheritance,instance variable")

    def parent(self):
        print("This is the parent class")

class child(inherit):
    pass

p1=inherit()
p2=child()
p1.parent()
p2.parent()
