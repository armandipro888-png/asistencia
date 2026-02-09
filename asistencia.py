import serial
import csv
import os
from datetime import datetime

PUERTO = '/dev/ttyACM0'
BAUDIOS = 9600

ser = serial.Serial(PUERTO, BAUDIOS, timeout=1)

archivo = 'asistencia.csv'

# Base de datos simple ID -> Nombre
estudiantes = {
    "1": "Jose Alvear",
    "2": "Angel Cuenca",
    "3": "Luis Campoverde",
    "4": "Ana Lucia"
}

print("Esperando huellas...")

while True:
    linea = ser.readline().decode('utf-8').strip()

    if linea.startswith("ID:"):
        id_huella = linea.replace("ID:", "")
        fecha = datetime.now().strftime("%Y-%m-%d")
        hora = datetime.now().strftime("%H:%M:%S")

        nombre = estudiantes.get(id_huella, "Desconocido")

        # Verificar si ya marcó hoy
        ya_registrado = False

        if os.path.exists(archivo):
            with open(archivo, mode='r') as f:
                reader = csv.reader(f)
                for row in reader:
                    if row[0] == id_huella and row[2] == fecha:
                        ya_registrado = True
                        break

        if not ya_registrado:
            with open(archivo, mode='a', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([id_huella, nombre, fecha, hora])

            print(f"Asistencia registrada -> {nombre}")
        else:
            print(f"{nombre} ya registró asistencia hoy")
