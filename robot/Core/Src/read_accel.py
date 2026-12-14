# programme pour lire les valeurs de l'accelerometre via UART (port USART2 du STM32)

import csv
import serial
from pathlib import Path

num_enreg = 1
ser = serial.Serial('COM3', 115200, timeout=1)

chemin = Path('.')
numfile = 1
for element in chemin.iterdir():
    if element.is_file():
        if "accel_data_" in element.name:
            numfile+=1
filename = "accel_data_" + str(numfile) + ".csv"

while True:
    mouv = input("Mouvement ? (q pour quitter) : ")
    # si mouv == "q", sortir de la boucle
    if mouv == "q" :
        print("Fin")
        break
    if mouv != "immobile" and mouv != "collision" and mouv != "roule" :
        print("Entrée invalide.")
        continue
    ser.reset_input_buffer()
    ser.readline()               # on jette le premier morceau, probablement coupé

    mesures = []
    data_int = []
    while len(mesures) < 200:
        s = ser.readline()
        # decode, strip, split
        data_str = s.decode().strip().split(',')

        # s'il n'y a pas 3 morceaux -> continue
        if (len(data_str) != 3) : 
            continue

        # try: convertir en 3 entiers  except ValueError: continue
        try :
            data_int = [int(k) for k in data_str]
        except ValueError :
            continue

        # ajouter (ax, ay, az) à mesures
        mesures.append(data_int)

    # pour chaque mesure, l'ecrire dans accel_data.csv
    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)
        for ax, ay, az in mesures :
            writer.writerow([ax, ay, az, mouv, num_enreg])

    num_enreg += 1

ser.close()

