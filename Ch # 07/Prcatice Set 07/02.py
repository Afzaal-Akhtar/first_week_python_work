# Write a program to greet all the person names stored in a list "l", and which starts with "S"
# l=["Harry","Sachin","Soham", "Rahul"]

l=["Harry","Sachin","Soham", "Rahul"]
for i in l:
    if (i.startswith("S") or i.startswith("s")):
        print(f"Hello {i}")