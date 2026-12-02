import random
num=random.randint(0,101)

n=int(input("Guess a Number : "))

Try=0

while n != num:
    if(n>num):
        print(f"{n} is higher!")
        n=int(input("Enter lower Number : "))
        Try+=1
    elif(n<num):
        print(f"{n} is lower!")
        n=int(input("Enter higher Number : "))
        Try+=1


if(Try==0):
    print(f"Congrats! \nYou guessed the correct number, in one Try.")
else:
  print(f"Congrats! \nYou guessed the correct number, after {Try} tries.")