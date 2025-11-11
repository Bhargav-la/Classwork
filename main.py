def power2(numebr):
    if (numebr == 0):
        return 0 
    if ((numebr & (~(numebr - 1))) == numebr):
        return 1
    return 0
number = int(input("Enter a numebr: "))
if power2(number):
    print("\nThe number is power fo 2")
else:
    print("\nThe number is not power of 2")