with open("python.html") as f:
    content=f.read()

if("python" in content):
    print("Python word is in the content.")
else:
    print("Word is not in the content.")