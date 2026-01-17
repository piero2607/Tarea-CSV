import csv
import os
with open("Preguntas.csv", encoding="utf-8") as f:
    lector = csv.reader(f)
    for fila in lector:
        pass

rutaJugadores="jugadores.csv"
rutaPreguntas="Preguntas.csv"
if(os.path.exists(rutaJugadores)):
    print("ya existe")
else:
    with open(rutaJugadores,"w",newline="",encoding="utf-8") as f:
        escritor=csv.writer(f)
        escritor.writerow(["jugadores","pregunta_actual","aciertos","errores","terminado"])
    print("archivo creado correctamente")


def Crear_Jugador():
    nombre=input("Ingresa el jugador que deseas crear:\n")
    if jugadorRepetido(nombre):
        print("El jugador ya existe")
        return
    with open(rutaJugadores,"a",newline="",encoding="utf-8") as j:
        escritor=csv.writer(j)
        escritor.writerow([nombre,0,0,0,"no"])
    print("Jugador creado" ,nombre)


def jugadorRepetido(nombre):
    with open("jugadores.csv",newline="",encoding="utf-8") as jr:
        lector_jugarores=csv.reader(jr)
        next(lector_jugarores)
        for fila in lector_jugarores:
            if fila[0].lower()==nombre.lower():
                return True
        return False

def cargarJugador(nombre):
    with open(rutaJugadores,newline="",encoding="utf-8") as f:
        lector=csv.reader(f)
        for fila in lector:
            if fila[0].lower()==nombre.lower():
                return fila
    return None

def ranking():
    with open(rutaJugadores,newline="",encoding="utf-8") as f:
        lector=csv.reader(f)
        next(lector)
        for fila in lector:
            print("Jugador:", fila[0]," Aciertos:", fila[2],"Errores:", fila[3])
def guardarJugador(datos):
    filas = []
    with open(rutaJugadores, newline="", encoding="utf-8") as f:
        lector = csv.reader(f)
        filas = list(lector)
    for i in range(1, len(filas)):
        if filas[i][0].lower() == datos[0].lower():
            filas[i] = datos
    with open(rutaJugadores, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerows(filas)


def jugar(nombre):
    jugador = cargarJugador(nombre)
    aciertos = int(jugador[2])
    errores = int(jugador[3])

    with open(rutaPreguntas, newline="", encoding="utf-8") as p:
        lector = csv.reader(p)
        next(lector)
        for fila in lector:
            print("\n", fila[0])
            print("1)", fila[1])
            print("2)", fila[2])
            print("3)", fila[3])
            print("4)", fila[4])
            respuesta = input("respuesta del 1 al 4:\n")
            if respuesta == fila[5]:
                aciertos += 1
            else:
                errores += 1
    guardarJugador([nombre, 20, aciertos, errores, "si"])
    print("terminaste")
    print("Aciertos:", aciertos)
    print("Errores:", errores)
    ranking()

def main():
    nombre = input("ingresa tu nombre o escribe ranking para ver todo y terminar:\n ")
    if nombre.lower() == "ranking":
        ranking()
        return
    if not jugadorRepetido(nombre):
        Crear_Jugador()
    jugar(nombre)
main()
