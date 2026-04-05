class AreaRect:

  def __init__(self,l,b):
    self.l=l
    self.b=b

  def calculater_area(self):
      return self.l * self.b


area1 = AreaRect(10,20)

print(area1)
