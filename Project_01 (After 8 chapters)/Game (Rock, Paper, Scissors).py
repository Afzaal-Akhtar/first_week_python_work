import random

option=["rock","paper","scissors"]
User_Choice=input("choose 'Rock', 'Paper', 'Scissors' : ").lower()
Computer_Choice=random.choice(option)


if(User_Choice not in option):
    print("Invalid Choice!")
else:
    print(f"Computer Choice is '{Computer_Choice}'")
    if(User_Choice==Computer_Choice):
        print("Game Tie...")
    else:
        if((User_Choice=="scissors" and Computer_Choice=="paper") or (User_Choice=="rock" and Computer_Choice=="scissors") or (User_Choice=="paper" and Computer_Choice=="rock") ):
            print("You win...!")
        else:
            print("Computer Wins...!")
