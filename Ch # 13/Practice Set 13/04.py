def divisible(x):
    if(x/5==0):
        return True
    return False

l=[5,34,54,60,30,25,22,14]

l2=filter(divisible, l)
print(list(l2))