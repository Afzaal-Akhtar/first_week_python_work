
# try:
#     a=int(input("Enter a number : "))
#     print(a)
# except Exception as e:
#     print(e)




# try:
#     age = 16

#     if age < 18:
#         raise ValueError("Age must be 18 or above.")

# except ValueError as e:
#     print("Error:", e)



# try:
#     # a=10/0
#     raise ZeroDivisionError("Pasawa")
# except ZeroDivisionError as e:
#     print(e)
# # except Exception as e:
#     # print(e)



num = int(input("Enter a positive number: "))

if num < 0:
    raise ValueError("Negative numbers are not allowed.")

print("You entered:", num)