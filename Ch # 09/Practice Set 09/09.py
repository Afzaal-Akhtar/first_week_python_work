
with open("This.txt") as f:
    content_1=f.read()

with open("CopyOfThis.txt") as f:
    content_2=f.read()

if(content_1==content_2):
    print("Both files are identical.")
else:
    print("Files are not identical.")
