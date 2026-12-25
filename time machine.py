import time
import random
import math

def timemachine(day, month, year, tm):
    global current_time
    reality = []
    # doing some math to get a reliable seed for every atom ever
    seed = round(((day // month) % (day * 0.1)) + year) + sum((math.sin(math.radians(float(tm[0]))), math.cos(math.radians(float(tm[1])))))
    random.seed(int(seed))
    for atom in range(int(6.8 * (10**27))): # atoms in a standard adult body
        reality.append(random.uniform(int(current_time.split("/")[0]) + int(current_time.split("/")[1]), int(current_time.split("/")[2])))
        print(f"Loading your atoms... ({atom})")
    for atom in range(int(1.3 * (10**50))): # atoms on earth in total
        reality.append(random.uniform(day + month, year))
        print(f"Loading earth's atoms... ({atom})")
    print("You have arrived.")
    print("Was it worth the wait? You get to look at pretty numbers now.")
    input("Press enter to view atoms...")
    print(reality)
    input("")

now = time.localtime()

current_time = time.strftime("%d/%m/%Y", now)

print(f"Present: {current_time}.")

day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))
tm = input("Current time: ").lower().strip()
if tm.endswith("m"):
    tm = tm.split(":")
    thing = []
    if tm[1].endswith("pm"):
        thing.append(int(tm[0]) + 12)
    else:
        if int(tm[0]) % 12 == 0:
            thing.append(0)
        else:
            thing.append(int(tm[0]))
    tm[1] = tm[1].split("p")[0].split("a")[0].strip()
    thing.append(int(tm[1]))

    tm = thing
else:
    tm = tm.split(":")
    
print(f"Set to travel to {day}/{month}/{year} at {str(tm).replace("]", "").replace("[", "").replace(", ", ":").replace("'", "")}")
input("Press enter to continue...")

timemachine(day, month, year, tm)

"""
!DISCLAIMER!
This project is just for fun, I just wanted to see if time travel was theoretically POSSIBLE.

This script assumes every atom ever is a simple list of coords and they
always are in the same place and index depending on the date you give it.
It also assumes that earth is a simple python list that can easily be changed,
and that you can just break the laws of physics, thermodynamics, special relativity,
conservation of energy and mass, quantum mechanics, etc.

This was a project made for fun, and it will never actually do real time travel.
Any coincidences relating to you or others are JUST coincidences, and have nothing
to do with this script.

Thanks for humouring me :)

Fun fact: this will take literally ~4.12 decillion years to complete. Please don't even bother running it. You won't make it to the end.
"""
