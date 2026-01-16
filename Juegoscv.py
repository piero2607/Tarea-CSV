import csv
import os
with open("preguntas.csv", encoding="utf-8") as f:
    lector = csv.reader(f)
    for fila in lector:
        print(fila)

rutaJugadores="jugadores.csv"
rutaPreguntas="Preguntas.csv"
if(os.path.exists(rutaJugadores)):
    print("ya existe")
else:
    with open(rutaJugadores,"w",newline="",encoding="utf-8") as f:
        escritor=csv.writer(f)
        escritor.writerow(["jugadores","aciertos","errores"])
    print("archivo creado correctamente")


def Crear_Jugador():
    nombre=input("Ingresa el jugador que deseas crear:\n")
    if jugadorRepetido(nombre):
        print("El jugador ya existe")
        return
    with open(rutaJugadores,"a",newline="",encoding="utf-8") as j:
        escritor=csv.writer(j)
        escritor.writerow([nombre,0,0])
    print("Jugador creado" ,nombre)


def jugadorRepetido(nombre):
    with open("jugadores.csv",newline="",encoding="utf-8") as jr:
        lector_jugarores=csv.reader(jr)
        next(lector_jugarores)
        for fila in lector_jugarores:
            if fila[0].lower()==nombre.lower():
                return True
        return False



