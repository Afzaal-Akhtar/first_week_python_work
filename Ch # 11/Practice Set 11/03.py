class Employee:
    def __init__(self):
        self.salary=0

    @property
    def GetSalary(self):
        return self.salary
    @GetSalary.setter
    def SetSalary(self,value):
        self.salary=value
    
    def IncrementPercent(self,value):
        increment=(value/100)*self.salary

        self.salary=increment+self.salary



e=Employee()

e.SetSalary=500
e.IncrementPercent(100)
print(e.GetSalary)