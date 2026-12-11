answer = 81
response = input("What is 9x9?")
import time
print ("doing the math...", end="\r")
time.sleep(3)
print ("finished!               ")
if response in ["81", " 81", "eighty-one", " eighty-one"]: print (response + " is correct!")
else: print (response + " is NOT the answer. Ur so stupid!!")
time.sleep(10)