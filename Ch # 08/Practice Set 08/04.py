# Write a recursive funnction to calculate the sum of "n" natural numbers   

def Sum_Natural_Numbers(n):
    if(n==1):
        return 1
    return n+Sum_Natural_Numbers(n-1)

n=int(input("Enter a number : "))
print(Sum_Natural_Numbers(n))