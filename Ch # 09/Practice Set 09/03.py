
def table(n):
    table=""
    for i in range(1,11):
        table+=f"{n} X {i} = {i*n}\n"

    with open(f"Tables/Table of {n}.txt","w") as f:
        f.write(table)


for i in range(2,21):
    table(i)




# for i in range(2,21):
    # for j in range(1,11):
        # if(i==2):
            # with open("Table of 2.txt","a") as f:
                # f.write(f"{i} X {j} = {i*j}\n")
        # elif(i==3):
        #     with open("Table of 3.txt","a") as f:
        #         f.write(f"{i} X {j} = {i*j}\n")
        # elif(i==4):
        #     with open("Table of 4.txt","a") as f:
        #         f.write(f"{i} X {j} = {i*j}\n")
        # elif(i==5):
        #     with open("Table of 5.txt","a") as f:
        #         f.write(f"{i} X {j} = {i*j}\n")
        # elif(i==6):
        #     with open("Table of 6.txt","a") as f:
        #         f.write(f"{i} X {j} = {i*j}\n")
        # elif(i==7):
        #     with open("Table of 7.txt","a") as f:
        #         f.write(f"{i} X {j} = {i*j}\n")
        # elif(i==8):
        #     with open("Table of 8.txt","a") as f:
        #         f.write(f"{i} X {j} = {i*j}\n")
        # elif(i==9):
        #     with open("Table of 9.txt","a") as f:
        #         f.write(f"{i} X {j} = {i*j}\n")
        # elif(i==10):
        #     with open("Table of 10.txt","a") as f:
        #         f.write(f"{i} X {j} = {i*j}\n")
        