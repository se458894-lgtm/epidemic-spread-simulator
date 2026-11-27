"""
Simulador Estocastico de Contagio de Virus en una Poblacion
Autor: Sebastián Esquivel Feregrino - A01711290

Descripcion general:
Programa modular que simula la propagacion estocastica de un virus en una poblacion
mediante un menu interactivo, parametros configurables, listas, matrices 2D,
manipulacion de cadenas, persistencia en archivos de texto y pruebas unitarias.

Referencias Python API y librerias externas:
- os.path: https://docs.python.org/3/library/os.path.html
- datetime: https://docs.python.org/3/library/datetime.html
- random: https://docs.python.org/3/library/random.html
- colorama (PyPI): https://pypi.org/project/colorama/
"""

import os
import random
from datetime import datetime
from colorama import Fore, Style, init

# Inicializa colorama para que los colores funcionen en cualquier terminal
init(autoreset=True)


# --- CASOS DE PRUEBA (UNIT TESTING) ---
def probar():
    """Prueba unitaria para validar la logica de contagio y calculos."""
    caso_seguro = evaluar_contagio(1.0, 0.5)
    caso_nulo = evaluar_contagio(0.0, 0.5)
    caso_limite = evaluar_contagio(0.5, 0.5)

    if caso_seguro and not caso_nulo and not caso_limite:
        print(Fore.GREEN + "[TEST] Pruebas unitarias de contagio: PASADAS")
    else:
        print(Fore.RED + "[TEST] Pruebas unitarias de contagio: ERROR")


# --- FUNCIONES DE LÓGICA Y VALIDACIÓN ---
def evaluar_contagio(probabilidad, numero_azar):
    """Evalua condicion de contagio usando operadores logicos y relacionales."""
    if probabilidad > 0 and numero_azar < probabilidad:
        return True
    return False


def validar_entero(mensaje, minimo, maximo):
    """Valida entrada entera del usuario dentro de un rango con ciclo while."""
    valor = int(input(mensaje))
    while valor < minimo or valor > maximo:
        print(Fore.YELLOW + f"Error: El valor debe estar entre {minimo} y {maximo}.")
        valor = int(input(mensaje))
    return valor


def validar_flotante(mensaje, minimo, maximo):
    """Valida entrada decimal (como probabilidad) dentro de un rango."""
    valor = float(input(mensaje))
    while valor < minimo or valor > maximo:
        print(Fore.YELLOW + f"Error: El valor debe estar entre {minimo} y {maximo}.")
        valor = float(input(mensaje))
    return valor


def simular_dia(poblacion_estados, prob_contagio, prob_contacto):
    """
    Simula las interacciones de un dia usando condicionales anidados y listas.
    Input: Lista de estados ('S'/'I'), probabilidad de contagio y de contacto.
    Process:
        1. Recorrer la lista buscando personas infectadas ('I').
        2. Generar azar de contacto; si ocurre, elegir una persona aleatoria.
        3. Si el contacto es 'S' y pasa evaluar_contagio(), cambiar a 'I' y contar.
    Output: Entero con el total de nuevos contagios del dia.
    """
    nuevos_contagios = 0
    total_personas = len(poblacion_estados)

    for indice in range(total_personas):
        if poblacion_estados[indice] == "I":
            azar_interaccion = random.random()
            if azar_interaccion < prob_contacto:
                indice_contacto = random.randint(0, total_personas - 1)
                if poblacion_estados[indice_contacto] == "S":
                    azar_transmision = random.random()
                    if evaluar_contagio(prob_contagio, azar_transmision):
                        poblacion_estados[indice_contacto] = "I"
                        nuevos_contagios += 1

    return nuevos_contagios


def contar_estados(poblacion_estados):
    """Cuenta personas Susceptibles ('S') e Infectadas ('I') en la poblacion."""
    susceptibles = 0
    infectados = 0
    for estado_persona in poblacion_estados:
        if estado_persona == "S":
            susceptibles += 1
        elif estado_persona == "I":
            infectados += 1
    return susceptibles, infectados


# --- MANIPULACIÓN DE STRINGS ---
def formatear_titulo(texto):
    """Elimina espacios extra y convierte el texto a mayusculas."""
    return texto.strip().upper()


def validar_opcion_menu(mensaje, opciones_validas):
    """Valida que la opcion elegida por el usuario exista en la lista permitida."""
    eleccion = input(mensaje).strip().lower()
    while eleccion not in opciones_validas:
        print(Fore.YELLOW + "Opcion invalida. Intenta nuevamente.")
        eleccion = input(mensaje).strip().lower()
    return eleccion


# --- MANIPULACIÓN DE MATRICES (NESTED LISTS) ---
def crear_cuadricula_poblacion(filas, columnas, infectados_iniciales):
    """
    Crea una matriz 2D (lista de listas) para representar la poblacion en cuadricula.
    Input: Numero de filas, columnas y cantidad de infectados iniciales.
    Process:
        1. Crear matriz vacia y contador de infectados en 0.
        2. Recorrer filas y columnas asignando 'I' hasta cubrir infectados_iniciales.
        3. Rellenar celdas restantes con 'S' y agregar cada fila a la matriz.
    Output: Matriz 2D de cadenas ('I' y 'S').
    """
    cuadricula_poblacion = []
    contador_infectados = 0

    for _ in range(filas):
        fila_actual = []
        for _ in range(columnas):
            if contador_infectados < infectados_iniciales:
                fila_actual.append("I")
                contador_infectados += 1
            else:
                fila_actual.append("S")
        cuadricula_poblacion.append(fila_actual)

    return cuadricula_poblacion


def mostrar_cuadricula(cuadricula_poblacion):
    """Imprime la matriz 2D en consola usando colores y .join()."""
    print("\n--- REPRESENTACION MATRICIAL DE LA POBLACION ---")
    for fila_actual in cuadricula_poblacion:
        fila_coloreada = []
        for celda in fila_actual:
            if celda == "I":
                fila_coloreada.append(Fore.RED + celda + Style.RESET_ALL)
            else:
                fila_coloreada.append(Fore.GREEN + celda + Style.RESET_ALL)
        print(" ".join(fila_coloreada))


# --- MANEJO DE ARCHIVOS (FILES) ---
def guardar_historial(historial_simulacion, total_poblacion, prob_contagio):
    """
    Guarda la matriz de historial de la simulacion en un archivo de texto.
    Input: Matriz historial_simulacion, total_poblacion y prob_contagio.
    Process:
        1. Obtener fecha/hora actual con datetime y abrir archivo en modo 'a'.
        2. Escribir encabezado con parametros y recorrer cada registro diario.
        3. Calcular porcentaje de infectados y escribir fila formateada.
    Output: Archivo 'reporte_simulacion.txt' actualizado en disco.
    """
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    nombre_archivo = "reporte_simulacion.txt"

    with open(nombre_archivo, "a", encoding="utf-8") as archivo:
        archivo.write(f"\n=== SIMULACION DEL {fecha_actual} ===\n")
        archivo.write(
            f"Poblacion total: {total_poblacion} | Prob. Contagio: {prob_contagio}\n"
        )
        archivo.write("Dia | Susceptibles | Infectados | % Infectado\n")

        for registro in historial_simulacion:
            dia = registro[0]
            susceptibles = registro[1]
            infectados = registro[2]
            porcentaje_infectado = (infectados / total_poblacion) * 100
            archivo.write(
                f"{dia:02d}  | {susceptibles:02d}           | "
                f"{infectados:02d}         | {porcentaje_infectado:.1f}%\n"
            )

    print(Fore.CYAN + f"\n[ARCHIVO] Guardado exitosamente en '{nombre_archivo}'.")


def leer_historial():
    """Lee y muestra en pantalla las simulaciones previas guardadas."""
    nombre_archivo = "reporte_simulacion.txt"

    if os.path.exists(nombre_archivo):
        print("\n--- HISTORIAL GUARDADO EN ARCHIVO ---")
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            print(archivo.read())
    else:
        print(Fore.YELLOW + "\n[ARCHIVO] Aun no hay simulaciones previas guardadas.")


# --- FLUJO PRINCIPAL Y MENÚ ---
def ejecutar_simulacion(parametros):
    """Ejecuta la simulacion completa usando el diccionario de parametros."""
    print("\n" + "=" * 45)
    print(formatear_titulo("    Ejecutando Simulacion de Contagio    "))
    print("=" * 45)

    total_poblacion = validar_entero("Poblacion total (10-100): ", 10, 100)
    infectados_ini = validar_entero(
        f"Infectados iniciales (1-{total_poblacion}): ", 1, total_poblacion
    )
    dias_simular = validar_entero("Dias a simular (1-15): ", 1, 15)

    # 1. Lista unidimensional con estados de la poblacion
    poblacion_estados = ["I"] * infectados_ini + ["S"] * (
        total_poblacion - infectados_ini
    )
    random.shuffle(poblacion_estados)

    # 2. Matriz 2D calculando filas y columnas dinamicamente
    columnas = parametros["columnas_matriz"]
    filas = total_poblacion // columnas
    if total_poblacion % columnas != 0:
        filas += 1

    cuadricula = crear_cuadricula_poblacion(filas, columnas, infectados_ini)
    mostrar_cuadricula(cuadricula)

    # 3. Matriz de historial [[dia, susceptibles, infectados], ...]
    historial_simulacion = []

    print("\n--- AVANCE DIARIO DE SIMULACION ---")
    susceptibles, infectados = contar_estados(poblacion_estados)
    print(f"Dia 00 | Susceptibles: {susceptibles:02d} | Infectados: {infectados:02d}")
    historial_simulacion.append([0, susceptibles, infectados])

    for dia in range(1, dias_simular + 1):
        if infectados > 0 and susceptibles > 0:
            simular_dia(
                poblacion_estados,
                parametros["prob_contagio"],
                parametros["prob_contacto"],
            )
            susceptibles, infectados = contar_estados(poblacion_estados)
            print(
                f"Dia {dia:02d} | Susceptibles: {susceptibles:02d} | "
                f"Infectados: {infectados:02d}"
            )
            historial_simulacion.append([dia, susceptibles, infectados])

    # Reporte final desde la matriz de historial
    print("\n--- REPORTE FINAL DE LA SIMULACION ---")
    print("Dia | S  | I")
    print("-" * 15)
    for registro in historial_simulacion:
        print(f"{registro[0]:02d}  | {registro[1]:02d} | {registro[2]:02d}")

    guardar_historial(
        historial_simulacion, total_poblacion, parametros["prob_contagio"]
    )


def configurar_parametros(parametros):
    """Permite al usuario modificar las probabilidades y tamano de cuadricula."""
    print("\n--- CONFIGURACION DE PARAMETROS ---")
    parametros["prob_contagio"] = validar_flotante(
        "Nueva probabilidad de contagio (0.1 a 1.0): ", 0.1, 1.0
    )
    parametros["prob_contacto"] = validar_flotante(
        "Nueva probabilidad de contacto diario (0.1 a 1.0): ", 0.1, 1.0
    )
    parametros["columnas_matriz"] = validar_entero(
        "Numero de columnas para la matriz visual (5 a 20): ", 5, 20
    )
    print(Fore.GREEN + "Parametros actualizados correctamente.")


def menu_principal():
    """
    Muestra el menu principal interactivo para controlar el programa.
    Input: Opcion del menu ingresada por el usuario (1-4).
    Process: Ejecuta pruebas iniciales y dirige el flujo mediante while True.
    Output: Llama a la funcion seleccionada o finaliza la ejecucion.
    """
    probar()

    parametros_actuales = {
        "prob_contagio": 0.4,
        "prob_contacto": 0.5,
        "columnas_matriz": 10,
    }

    while True:
        print("\n" + "=" * 45)
        print(formatear_titulo("   MENU PRINCIPAL - SIMULADOR VIRAL   "))
        print("=" * 45)
        print("1. Ejecutar nueva simulacion")
        print(
            f"2. Configurar parametros (Contagio: {parametros_actuales['prob_contagio']}, "
            f"Contacto: {parametros_actuales['prob_contacto']}, "
            f"Cols: {parametros_actuales['columnas_matriz']})"
        )
        print("3. Leer historial de simulaciones guardadas")
        print("4. Salir")

        opcion = validar_opcion_menu("Selecciona una opcion (1-4): ", ["1", "2", "3", "4"])

        if opcion == "1":
            ejecutar_simulacion(parametros_actuales)
        elif opcion == "2":
            configurar_parametros(parametros_actuales)
        elif opcion == "3":
            leer_historial()
        elif opcion == "4":
            print("\n" + formatear_titulo("Programa terminado. Hasta pronto."))
            break


if __name__ == "__main__":
    menu_principal()
