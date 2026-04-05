class parentclass():
    intrust = 0.09
    def __init__(self,loan):
        print("this is default class")
        self.loan=loan


    def loanamount(self):
        print("The loan amount is", self.loan*self.intrust)


class children(parentclass):    #calling parent class from the child class.
    
    intrust=0.14



c=children(50000)
c.loanamount()

