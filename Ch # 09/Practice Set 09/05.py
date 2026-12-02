
words=["monkey","fruit","loud","tried"]

with open("monkeyfile.txt") as f:
    st=f.read()
for word in words:
    st=st.lower().replace(word,"#"*len(word))

with open("monkeyfile.txt","w") as f:
    f.write(st)
