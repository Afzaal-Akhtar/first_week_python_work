# A program that store Seven fruites in list entered by the user.
fruites=[]
for i in range(7):
    name=input(f"Enter Fruite {i+1} name : ")
    fruites.append(name)

print(fruites)