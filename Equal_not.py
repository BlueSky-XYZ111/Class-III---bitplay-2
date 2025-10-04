def equal_not(a , b ):
    if(a ^ b == 0):
        return "equal"
    else:
        return "not equal"

a = int(input("Enter the 1st number: "))
b = int(input("Enter the 2nd number: "))
print(equal_not(a,b))