# write a program to print a table of n in reverse order.

# n=int(input("Enter a Number : "))
# print("Table of ",n)
# for i in range (10,0,-1):
#     print(f"{n} X {i} = {i*n}")






list=[]

n=int(input("Enter a Number : "))
for i in range (1,11):
    a=i*n
    list.append(a)

list.reverse()
print(list)