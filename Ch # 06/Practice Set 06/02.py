# Write a program to find out wheather a student is passed or failed, if it requires a total of 40% and 33% in each subject to pass. Assume 3 subject and take marks as input from the user.

T_Marks=0 
S_Marks=[]
for i in range(0,3):
    marks=int(input(f"Enter Subject {i+1} Marks : "))
    S_Marks.append(marks)
    T_Marks+=marks


T_Percentage=(T_Marks/300)*100

if(T_Percentage<40):
    print("\nYou are failed! \nBecause Your Total Marks is less than 40%.")
elif(S_Marks[0]<33 or S_Marks[1]<33 or S_Marks[2]<33):
    print(f"\nYou are faild! \nBecause one Subject Marks is less than 33%.")
else:
    print(f"\nCongratulations You are passed! \nYour have got {T_Percentage}% Marks")
