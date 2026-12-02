with open("monkeyfile.txt") as f:
    st=f.read()

st=st.lower().replace("monkey","#####")

with open("monkeyfile.txt","w") as f:
    f.write(st)
