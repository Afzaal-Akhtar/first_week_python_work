
meaning={
    "apple" : "Saib (Aik pal ka name hai)",
    "shopkeeper" : "Donakdar",
    "teacher" : "Ustad",
    "student" : "Shagard",
    "sky" : "Asman",
    "earth" : "Zameen",
}

print("\n\n\t----Dictionary----  ")
a=meaning.keys()
print(a)

count=1
while (count!=0):
    word=input("\nEnter a word : ")
    word=word.lower()
    if not word.isalpha():
        print("Please Enter only alpabits!")
    elif(meaning.get(word)==None):
        print("The word is not in the Dictionary!")
    else:
        print(f"The meaning of {word.title()} is : {meaning.get(word)}")

print(meaning.get("Sky"))