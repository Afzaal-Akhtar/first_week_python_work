
with open("This.txt") as f:
    content=f.read()

with open("CopyOfThis.txt","w") as f:
    f.write(content)
