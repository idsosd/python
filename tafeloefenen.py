# de gebruiker moet aan kunnen geven welke tafel hij wil oefenen
import random
print("Welke tafel wil je oefenen?")
# de input moet opgevraagd worden en in een variabele gezet
tafel = int(input())
#stel hij kiest de tafel van 6, dan wil je een loop hebben met 10 lussen, met bijv. 3 x 6 = ....., 7 x 6 = ......, 5 x 6 = ....
teller = 1
score = 0
while teller < 6:
    keer = random.randint(1, 10)
    goedeantw = keer * tafel
    #gebrantw = int(input(str(keer) + "x " + str(tafel) + " = "))
    gebrantw = int(input(f"{keer} x {tafel} = "))
    if goedeantw == gebrantw:
        score += 1
    #else:
    #    score += 0
    teller += 1
print(f"Je score is: {score}")