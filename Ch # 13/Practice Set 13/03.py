n=int(input("Enter a Number : "))

# for i in range(1,11):
#     print(i*n)


table=[str(i*n) for i in range(1,11)]
a="\n".join(table)
print(a)    