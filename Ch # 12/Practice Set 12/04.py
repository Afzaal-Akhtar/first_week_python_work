
# a=int(input("Enter a num : "))
# b=int(input("Enter a num : "))

# try:
#     if (b==0):
#         print("Infinite....")
#     print(a/b)
#     raise ZeroDivisionError
# except ZeroDivisionError as e:
#     print(e)



try:
    a=int(input("Enter a num : "))
    b=int(input("Enter a num : "))
    print(a/b)
except Exception as e:
    print("INFINITE...")
