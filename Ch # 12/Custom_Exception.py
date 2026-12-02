class AgeError(Exception):
    pass

age = 15

if age < 18:
    raise AgeError("You must be at least 18 years old.")

print("Access Granted")