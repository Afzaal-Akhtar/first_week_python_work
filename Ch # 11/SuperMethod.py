class A:
    name="A"    
    def __init__(self):
        number=1
        print("Constructor of A")

    def ab(self):
        print("This is A")


class B(A):
    def __init__(self):
        super().__init__()
        print("Constructor of B")

    # def ab(self):
    #     print("This is B")


class C(B):
    def __init__(self):
        # super().__init__()
        print("Constructor of C")

    def ab(self):
        print(f"This is C, and I am child of Class : {super().name}")


c=C()
c.ab()

# b=B()
# b.ab()

