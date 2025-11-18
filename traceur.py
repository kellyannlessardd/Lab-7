from machine import Pin, PWM
from traducteur_servo import traduit
import time

servo_epaule = PWM(Pin(0))
servo_coude = PWM(Pin(1))
servo_poignet = PWM(Pin(2))

servo_epaule.freq(50)
servo_coude.freq(50)
servo_poignet.freq(50)

def bouger_servo(servo, angle):
    servo.duty_u16(traduit(angle))
    time.sleep(0.02)

def analyse_ligne(ligne):
    ligne = ligne.strip()
    parties = ligne.split()

    if len(parties) == 0:
        return None

    commande = parties[0]
    params = {}

    for p in parties[1:]:
        lettre = p[0]
        valeur = float(p[1:])
        params[lettre] = valeur

    return (commande, params)

def interpreter(commande, params):
    if commande.startswith("G1"):
        if "S" in params:
            bouger_servo(servo_epaule, params["S"])
        if "E" in params:
            bouger_servo(servo_coude, params["E"])

    elif commande.startswith("M3"):
        bouger_servo(servo_poignet, 30)

    elif commande.startswith("M5"):
        bouger_servo(servo_poignet, 0)

    elif commande.startswith("M18"):
        servo_epaule.deinit()
        servo_coude.deinit()
        servo_poignet.deinit()

def lire_gcode(nom_fichier):
    with open(nom_fichier, "r") as f:
        for ligne in f:
            print(ligne.strip())
            resultat = analyse_ligne(ligne)

            if resultat is None:
                continue

            commande, params = resultat
            interpreter(commande, params)

def main():
    lire_gcode("forme.gcode")

main()
