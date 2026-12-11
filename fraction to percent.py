numertype = input("Numerator: ")
try:
    numer = float(numertype)
except ValueError:
    print("Input a number, you goofball. Now you gotta restart.")
denomtype = input("Denominator: ")
try:
    denom = float(denomtype)
except ValueError:
    print("Input a number, you goofball. Now you gotta restart.")
try:
    div = numer/denom
    ans = div*100
    print (f"That makes {ans}%.")
except ValueError:
    print("Error")
input("Press enter to close this window.")
