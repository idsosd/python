import random
teller = 0
worp = 0
while(worp != 12):
    dobbelst1 = random.randint(1,6)
    dobbelst2 = random.randint(1,6)
    worp = dobbelst1 + dobbelst2
    teller += 1
#print(str(worp) + " poging " + str(teller))
print(f"{worp} poging {teller}")
