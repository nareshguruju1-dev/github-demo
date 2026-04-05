class house:
    def __init__(self,l,b):
        self.l=l
        self.b=b

    def type_house(self):
        return self.l * self.b

h1=house(4,6)
h2=house(5,7)

print(h1.type_house())
print(h2.type_house())