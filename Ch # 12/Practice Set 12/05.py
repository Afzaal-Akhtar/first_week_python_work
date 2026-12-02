n=int(input("Enter a num : "))

table=[n*i for i in range(1,11)]

f=open("Tables.txt","a")
f.write(f"Table of {n} : {str(table)} \n")
f.close()