import random
import math
# print("1 x 9 = 9")
# print("2 x 9 = 18")
# print("3 x 9 = 27")
# print("4 x 9 = 36")
# print("5 x 9 = 54")
# ik ga nu een loop gebruiken:
#print("Geef het getal waar je de tafel van wilt hebben:")
# tafel = int(input("Geef de tafel "))
# teller = 1
# while(teller <= 100):
#     antwoord = teller * tafel
#     print(str(teller) + " x " + str(tafel) + " = " + str(antwoord))
#     teller += 1
teller = 0
while(teller < 20):
    print(math.floor(random.random()*6 + 1))
    teller+=1