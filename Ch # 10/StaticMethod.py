

# class Student:
#     # name="Afzaal"
#     def __init__(self):
#         self.name = "Khan"

#     @staticmethod
#     def show_name():
#         print(Student.name)   

# s=Student()
# s.show_name()




class Student:
    def __init__(self):
        self.name = "Khan"

    @staticmethod
    def show_name(seld):
        print(seld.name)

s = Student()
s.show_name(s)