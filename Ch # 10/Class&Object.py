class Car:
    def __init__(self,name,color,model,):
        self.name=name
        self.color=color
        self.model=model

    def SetName(self,name):
        self.name=name
    def GetName(self):
        print(self.name)

    def SetColor(self,color):
        self.color=color
    def GetColor(self):
        print(self.color)

    def SetModel(self,model):
        self.model=model
    def GetModel(self):
        print(self.model)

    def Car_Details(self):
            print("\n----Car Details----\n")
            print(f"Car Name : {self.name} \nCar Color : {self.color} \nCar Model : {self.model}\n")




C=Car("Honda","Black",2026,)
# print(C.color)
# C.GetName()

C.Car_Details()