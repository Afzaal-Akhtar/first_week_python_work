
def Hello():                # No Parameter
    print("Hello!")


def add(a,b):             # Parameterize
    return a+b


def add_all(*numbers):
    return sum(numbers)


def HBD(name , greet="Happy Birthday"):    # There is no limit for Default parameters, but it must be at the end of other parameters.
    print(f"{name}! {greet}")




print(add_all(5, 10, 15, 20))  # Output: 50

HBD("Afzaal")
