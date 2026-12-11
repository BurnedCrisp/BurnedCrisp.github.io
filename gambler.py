rolls = (0)
list = [1, 2, 3, 4, 5]
import random
list = [1, 2, 3, 5, 4]
while not list == [1, 2, 3, 4, 5]:
    random.shuffle(list)
    print(list)
    rolls = (rolls + 1)
import time
print (rolls)
time.sleep(30)