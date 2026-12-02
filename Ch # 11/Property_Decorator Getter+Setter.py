class A:
    # ename="A"    
    def __init__(self):
        number=1
        print("Constructor of A")

    @property
    def name(self):
        print(self.ename)

    @name.setter
    def name(self,value):
        self.ename=value



a=A()
a.name="khan"
a.name

