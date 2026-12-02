with open("python.html") as f:
    lines=f.readlines()

line=1
for i in lines:
    if("python" in i):
        print(f"Python word is in line {line}")
        break
    line+=1
else:
    print("Word is not in the content.")