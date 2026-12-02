
f=open("ReadingFile.txt","r")
                                # for every file, "r" is by default mode.
# f=open("ReadingFile.txt","rb")
data=f.read()
print(data)
f.close()