
# try:
#     a=10/2
# except Exception as e:
#     print(e)
# else:
#     print("Run Successfully!")




# try:
#     a=10/0
# except ZeroDivisionError as e:
#     print("1 : ",e)
# except Exception as e:
#     print("2 : ",e)
# else:
#     print("Try Block Runs Successfully!")
# finally:
#     print("GOOD BYE!")



def ab():
    try:
        a=10/2
        # return
    except ZeroDivisionError as e:
        print("1 : ",e)
        return
    except Exception as e:
        print("2 : ",e)
        return
    else:
        print("Try Block Runs Successfully!")
    finally:
        print("GOOD BYE!")


ab()