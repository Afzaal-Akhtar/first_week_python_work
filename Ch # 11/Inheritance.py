
class Employee:
    def __init__(self):
        pass

    def Show_Status(self):
        print("I am Employee.")

class Coder():
    def Show_Status(self):
        print("I am Coder.")

class Manager(Employee,Coder):
    def Show_Status(self):
        print("I am Manager.")




# E=Employee()
# E.Show_Status()

# C=Coder()
# C.Show_Status()

M=Manager()
# M.Show_Status()

# print(M.__mro__)
print(M.mro())