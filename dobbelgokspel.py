import random
#er moet een random getal komen tussen 1 en 6: dit getal zet ik in worp
worp = random.randint(1,6)
#de gebruiker moet een gok in kunnen voeren
#het ingevoerde getal door de gebruiker moet opgepakt worden: dit getal zet ik in gok
gok = int(input("Gok het getal"))
#worp en gok moeten met elkaar vergeleken worden: als gok = worp dan 'hoera', anders 'duimpje omlaag'
if (worp == gok):
    print("Goed gegokt!")
else:
    print("Fout gegokt!")    