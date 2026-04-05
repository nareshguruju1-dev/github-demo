class bankloan:
    class_intrust_variable=0.05 # declaring the class variable.
    def __init__(self,lname,fname,loan):
        self.lname=lname
        self.fname = fname
        self.loan=loan


    def calcualteintrsut(self):
        print("The total intrsut amount is",self.loan*self.class_intrust_variable)

    def combiningfullname(self):
        print("The full name is ", self.fname + self.lname)  #"+" can be used only for the string variables.


Customer1=bankloan("Naresh","guruju",50000)
Customer1.class_intrust_variable=0.12
Customer1.calcualteintrsut()


Customer2=bankloan("Srikanth","chimuk",50000)
Customer2.calcualteintrsut()
#Customer1.combiningfullname()
