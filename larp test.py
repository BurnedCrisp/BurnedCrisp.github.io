print("LARP TEST!!")
import random
pers1 = input("Person 1 name.").strip().capitalize()
pers2 = input("Person 2 name.").strip().capitalize()
theolist = ["Theo", "Mogger monk", "Cheeto"]
if pers1 in theolist and pers2 in theolist:
    input("Both people tie for most larp.")
elif pers1 in theolist  or pers2 in theolist:
    input("Theo has more larp")
else:
    ppllist = [pers1, pers2]
    input(f"{random.choice(ppllist)} has more larp")
