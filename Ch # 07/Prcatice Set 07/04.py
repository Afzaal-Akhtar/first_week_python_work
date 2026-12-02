# write a program to find out wheather a given number is prime or not.

prime=True

num=int(input("Enter a Number to check wheather it is prime or not : "))

if(num==0 or num==1):
    prime=False
elif(num==2):
    prime=True
else:
    i=2
    while (i<num):
        if(num%i==0):
            prime=False
            break
        i+=1



if(prime is True):
    print(f"{num} is Prime.")
elif(prime is False):
    print(f"{num} is Not-Prime.")