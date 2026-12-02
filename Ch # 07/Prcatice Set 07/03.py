# Attempt Question-2 using while loop

l=["Harry","Sachin","Soham", "Rahul"]
i=0
while(i<len(l)):
    if (l[i].startswith("S") or l[i].startswith("s")):
        print(f"Hello {l[i]}")

    i+=1