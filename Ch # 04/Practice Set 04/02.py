# A program that accept marks of 6 students and display them in a sorted manner

Marks=[]
for i in range (6):
    m=float(input(f"Enter Student {i+1} Marks : "))
    Marks.append(m)

Marks.sort()
print(Marks)