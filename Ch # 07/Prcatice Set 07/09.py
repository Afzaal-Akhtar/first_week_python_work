
# n=int(input("Enter Number of lines : "))
# for i in range (1,n+1):
#     print("* "*n)



# n=int(input("Enter Number of lines : "))  # for n=3 only
# for i in range (1,n+1):
#     if(i==1 or i==n):
#         print("* "*n)
#     else:
#         print("*   *")
    

n=int(input("Enter Number of lines : "))  
for i in range (1,n+1):
    if(i==1 or i==n):
        print("* "*n)
    else:
        print("*",end="")
        print(" "*(2*n-3),end="")
        print("*")
    
