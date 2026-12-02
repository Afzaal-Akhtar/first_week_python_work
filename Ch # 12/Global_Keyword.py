def fun():
    # global a
    a=10
    print(a)

global a
a=20
print(a)
fun()
print(a)