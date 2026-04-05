class employee:
    def __init__(self,fname,lname,email):
        self.fname=fname
        self.lname=lname
        self.email=email

    def greet_person(self):
        print(self.email)


emp1=employee("naresh","guruju","naresh.guruju1@gmail.com")

print(emp1.email)
print(emp1.fname)
print(emp1.lname)
emp1.greet_person()

