def checkPowerTwo(x):
    if x == 1:
        print("YES it is a power of two")
    elif not x % 2 == 0:
        print("It is NOT a power of two.")
    else:
        checkPowerTwo(x/2)

 # Test it
checkPowerTwo(16)
