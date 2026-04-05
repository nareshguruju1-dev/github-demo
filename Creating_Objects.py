class employee:
    def __init__(self,fname,flname,faage):
        self.fname=fname
        self.flname=flname
        self.faage=faage

    def greeting(self):
        print("Welcome dear"+self.fname)

emp1=employee('naresh','guruju',25)
emp2=employee('sravya','kadiri',35)

emp1.greeting()
emp2.greeting()
