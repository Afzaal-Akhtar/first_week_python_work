class Complex:
    def __init__(self,r,i):
        self.r=r
        self.i=i
    
    def __add__(self, other):
        return f"{self.r+other.r}+{self.i+other.i}i"
    
    def __mul__(self, other):
        real=self.r*other.r - self.i*other.i
        imaginary=self.r*other.i + self.i*other.r
        return f"{real}+{imaginary}i"
    


c1=Complex(2,3)
c2=Complex(2,3)

print(c1+c2)
print(c1*c2)