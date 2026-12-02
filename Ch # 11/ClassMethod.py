class A:
    name="A"    
    def __init__(self):
        number=1
        print("Constructor of A")

    @classmethod
    def ab(self):
        print("Name : ",self.name)


a=A()
a.name="X"
# print(a.name)
a.ab()