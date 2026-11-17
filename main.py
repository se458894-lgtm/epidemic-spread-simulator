"""
Simulador de Contagio de Virus en una Poblacion

"""Verifica si hay un  archivo de historial antes, genera números al azar y obtiene la fecha y hora exacta del sistema para registrar cuándo se realizó cada simulación en el archivo de texto. """
import os
import random
from datetime import datetime


# --- TEST CASE ---
def probar():
    """Prueba unitaria para validar la logica de contagio."""
    a = evaluar_contagio(1.0, 0.5)
    b = evaluar_contagio(0.0, 0.5)
    if a and not b:
        print("[TEST] Pruebas de contagio: PASADAS")
    else:
        print("[TEST] Pruebas de contagio: ERROR")


# --- FUNCIONES DE LÓGICA Y VALIDACIÓN ---
def evaluar_contagio(probabilidad, azar):
    """Evalua condicion de contagio usando booleanos."""
    if probabilidad > 0 and azar < probabilidad:
        return True
    else:
        return False


def validar(mensaje, minimo, maximo):
    """Valida entrada de usuario dentro de un rango con un ciclo while."""
    n = int(input(mensaje))
    while n < minimo or n > maximo:
        print("Numero fuera del rango.")
        n = int(input(mensaje))
    return n


def simular(lista, prob):
    """Simula los contactos de un dia usando condicionales anidados y listas."""
    nuevos = 0
    total = len(lista)

    for i in range(total):
        if lista[i] == "I":
            azar = random.random()
            if azar < 0.5:
                contacto = random.randint(0, total - 1)
                if lista[contacto] == "S" and prob > 0:
                    lista[contacto] = "I"
                    nuevos += 1
    return nuevos


def contar_estados(lista):
    """Cuenta personas Susceptibles e Infectadas en la lista."""
    s = 0
    i = 0
    for persona in lista:
        if persona == "S":
            s += 1
        elif persona == "I":
            i += 1
    return s, i


# --- MANIPULACIÓN DE STRINGS ---
def formatear_texto(texto):
    """
    Recibe una cadena, elimina espacios sobrantes y la convierte a mayusculas.
    Demuestra: Manipulacion de Strings (.strip(), .upper()).
    """
    return texto.strip().upper()


def validar_respuesta_si_no(mensaje):
    """
    Valida la respuesta del usuario usando metodos de cadenas.
    Demuestra: Strings (.lower(), .strip()).
    """
    resp = input(mensaje).strip().lower()
    while resp not in ["s", "n"]:
        print("Opcion invalida. Ingresa 's' o 'n'.")
        resp = input(mensaje).strip().lower()
    return resp


# --- MANIPULACIÓN DE MATRICES (NESTED LISTS) ---
def crear_matriz_poblacion(filas, columnas, infectados):
    """
    Crea una matriz 2D (lista de listas) para representar la poblacion en cuadricula.
    Demuestra: Uso de Matrices / Nested Lists.
    """
    matriz = []
    cont_infectados = 0

    for r in range(filas):
        fila = []
        for c in range(columnas):
            if cont_infectados < infectados:
                fila.append("I")
                cont_infectados += 1
            else:
                fila.append("S")
        matriz.append(fila)

    return matriz


def mostrar_matriz(matriz):
    """
    Imprime la matriz 2D en consola uniendo elementos con espacios.
    Demuestra: Recorrido de Matrices y formateo de cadenas con .join().
    """
    print("\n--- REPRESENTACION MATRICIAL DE LA POBLACION ---")
    for fila in matriz:
        print(" ".join(fila))


# --- MANEJO DE ARCHIVOS (FILES) Y LIBRERIAS ---
def guardar_historial(historial, poblacion):
    """
    Guarda la matriz de historial de la simulacion en un archivo de texto.
    Usa librerias datetime y os (Python API: https://docs.python.org/3/library/os.path.html).
    """
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    nombre_archivo = "reporte_simulacion.txt"

    # Abrimos el archivo en modo 'a' (append) para agregar sin borrar lo anterior
    with open(nombre_archivo, "a", encoding="utf-8") as archivo:
        archivo.write(f"\n=== SIMULACION DEL {fecha_actual} ===\n")
        archivo.write(f"Poblacion total: {poblacion}\n")
        archivo.write("Dia | Susceptibles | Infectados | % Infectado\n")

        for registro in historial:
            dia = registro[0]
            s = registro[1]
            i = registro[2]
            # Operador aritmetico para calcular el porcentaje de contagio
            porcentaje = (i / poblacion) * 100
            archivo.write(
                f"{dia:02d}  | {s:02d}           | {i:02d}         | {porcentaje:.1f}%\n"
            )

    print(f"\n[ARCHIVO] Resultados guardados exitosamente en '{nombre_archivo}'.")


def leer_historial():
    """
    Lee y muestra en pantalla las simulaciones previas guardadas en el archivo.
    Demuestra: Lectura de archivos ('r') y verificacion de rutas con os.path.exists.
    """
    nombre_archivo = "reporte_simulacion.txt"

    # Verificamos con la libreria os si el archivo existe antes de abrirlo
    if os.path.exists(nombre_archivo):
        print("\n--- HISTORIAL GUARDADO EN ARCHIVO ---")
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
            print(contenido)
    else:
        print("\n[ARCHIVO] Aun no hay simulaciones previas guardadas.")


# --- FLUJO PRINCIPAL ---
def ejecutar_simulacion():
    """Orquesta la configuracion, simulacion diaria, impresion y guardado."""
    print("\n" + "=" * 40)
    print(formatear_texto("    Configuracion de Simulacion    "))
    print("=" * 40)

    poblacion = validar("Poblacion total (10-100): ", 10, 100)
    infectados = validar(f"Infectados iniciales (1-{poblacion}): ", 1, poblacion)
    dias = validar("Dias a simular (1-10): ", 1, 10)

    # 1. Uso de Lista Simple
    lista = []
    for _ in range(infectados):
        lista.append("I")
    for _ in range(poblacion - infectados):
        lista.append("S")

    # 2. Uso de Matriz 2D (Visualizacion)
    matriz_poblacion = crear_matriz_poblacion(5, poblacion // 5, infectados)
    mostrar_matriz(matriz_poblacion)

    # 3. Matriz de Historial [[dia, susceptibles, infectados], ...]
    historial = []

    print("\n--- AVANCE DE SIMULACION ---")
    s, i = contar_estados(lista)
    print(f"Dia 00 | Susceptibles: {s} | Infectados: {i}")

    # Guardar estado inicial en la matriz de historial
    historial.append([0, s, i])

    for dia in range(1, dias + 1):
        if i > 0 and s > 0:
            simular(lista, 0.4)
            s, i = contar_estados(lista)
            print(f"Dia {dia:02d} | Susceptibles: {s} | Infectados: {i}")

            # Guardar reporte del dia en la matriz de historial
            historial.append([dia, s, i])

    # Mostrar reporte acumulado desde la matriz de historial
    print("\n--- REPORTE FINAL DESDE MATRIZ DE HISTORIAL ---")
    print("Dia | S  | I")
    print("-" * 15)
    for registro in historial:
        print(f"{registro[0]:02d}  | {registro[1]:02d} | {registro[2]:02d}")

    # 4. Guardar resultados en archivo
    guardar_historial(historial, poblacion)


if __name__ == "__main__":
    # Ejecutar primero las pruebas
    probar()

    # Consultar historial guardado en archivo si el usuario lo desea
    ver_previos = validar_respuesta_si_no(
        "\n¿Deseas leer el historial guardado en archivo? (s/n): "
    )
    if ver_previos == "s":
        leer_historial()

    # Bucle principal
    continuar = "s"
    while continuar == "s":
        ejecutar_simulacion()
        continuar = validar_respuesta_si_no("\n¿Ejecutar otra simulacion? (s/n): ")

    print("\n" + formatear_texto("Programa terminado. Gracias por usar el simulador."))
