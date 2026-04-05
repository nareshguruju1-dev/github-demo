class areaoftriangle:
  def __init__(self,x,y,z):
      self.x=x
      self.y=y
      self.z=z
  def findingaresofrec(self):
      return self.x*self.y*self.z

area1=areaoftriangle(10,20,30)
area2=areaoftriangle(30,40,50)

print(area1.findingaresofrec())
print(area2.findingaresofrec())


