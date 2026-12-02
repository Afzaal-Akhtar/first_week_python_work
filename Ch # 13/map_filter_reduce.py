from functools import reduce

# Map Example (Agr ham saro elements k liye aik function chalana chahte hai to ham map ka use krte hai)
l1=[1, 4, 9, 16, 25]
square=lambda x:x*x

# l2=list()
# for i in l1:
#     l2.append(square(i))

# print(l2) 

l2=map(square,l1)
print(list(l2))



# Filter Example
def even(n):
    if(n%2==0):
        return True
    return False

EvenNumbers=filter(even,l1)
print(list(EvenNumbers))



# Reduce Example
def add(a,b):
    return a+b

sum=reduce(add,l1)
print(sum)     # (No need to convert it into list before printing, unlike map and filter)