import random

def Game():
    return random.randint(1,100)
     

score=Game()

with open("Hi_Score.txt","w") as f:
    f.write("")

with open("Hi_Score.txt") as f:
    HighScore=f.read()

if(HighScore!=""):
    HighScore=int(HighScore)
else:
    HighScore=0

if(score>HighScore):
    print(f"\nCongratulations! \nNew high Score : {score}\n")
    with open("Hi_Score.txt","w") as f:
        score=str(score)
        f.write(score)

else:
    print(f"\nYour Score is : {score}\n")