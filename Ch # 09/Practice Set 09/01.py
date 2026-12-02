
f = open("poems.txt")
data=f.read()

# if("Twinkle" in data or "twinkle" in data):
#     print("Yes! \nThere is Twinkel word in the file.")
# else:
#     print("No! \nThere is no Twinkel word in the file.")

f.close()


if("Twinkle" in data or "twinkle" in data):
    print("Yes! \nThere is Twinkel word in the file.")
else:
    print("No! \nThere is no Twinkel word in the file.")

