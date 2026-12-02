from functools import reduce

def Greater(a,b):
    if(a>b):
        return a
    return b

def Smaller(a,b):
    if(a<b):
        return a
    return b

l=[5,34,54,60,30,25,22,14]

# l2=reduce(Greater,l)
l2=reduce(Smaller,l)
print(l2)