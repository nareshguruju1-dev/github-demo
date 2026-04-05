class jump:
   def jump1(self):
        print("This is move method")

class move:
    def move1(self):
        print("Move up")



class pokemon(jump,move):
    pass

p1=pokemon()
p1.jump1()
p1.move1()


