class Employee:
    def __init__ (self,id1,name1,sal1):
     self.id=id1
     self.name=name1
     self.sal=sal1

    def display(self):
       print(f"Id={self.id} Name={self.name} sal={self.sal}")
e1=Employee(1,"sachin",456789)
#Employee.display(e1)
e1.display()
print("............................")
e2=Employee(2,"diksha",456738)
#print(id(e2))
Employee.display(e2)




