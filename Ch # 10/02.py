
class Calculator:

    def Square_of(self,n):
        print(f"Square of {n} is : {n**2}")

    def Cube_of(self,n):
        print(f"Cube of {n} is : {n**3}")
    
    def SquareRoot_of(self,n):
        if(n>=0):
            print(f"SquareRoot of {n} is : {n**(1/2)}")
        else:
            print(f"SquareRoot of {n} is : {(-((-n )**(1/2)))}")

    @staticmethod
    def Greet():
        print("Hello")
            



# c=Calculator()
# c.Square_of(5)
# c.Cube_of(5)
# c.SquareRoot_of(-36)
# c.Greet()

Calculator.Greet()