import random

#TEST CASE
def probar():
    """Prueba unitaria para validar la logica de contagio."""
    a = evaluar_contagio(1.0, 0.5)
    b = evaluar_contagio(0.0, 0.5)
    if a and not b:
        print("[TEST] Pruebas de contagio: PASADAS")
    else:
        print("[TEST] Pruebas de contagio: ERROR")
#FUNCIONES DE LÓGICA Y VALIDACIÓN 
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
#FLUJO PRINCIPAL
def ejecutar_simulacion():
    print("\n--- CONFIGURACION DE SIMULACION ---")
    poblacion = validar("Poblacion total (10-100): ", 10, 100)
    infectados = validar(f"Infectados iniciales (1-{poblacion}): ", 1, poblacion)
    dias = validar("Dias a simular (1-10): ", 1, 10)

    #lista inicial
    lista = []
    for _ in range(infectados):
        lista.append("I")
    for _ in range(poblacion - infectados):
        lista.append("S")
    print("\n--- AVANCE DE SIMULACION ---")
    s, i = contar_estados(lista)
    print(f"Dia 00 | Susceptibles: {s} | Infectados: {i}")
    for dia in range(1, dias + 1):
        if i > 0 and s > 0:
            simular(lista, 0.4)
            s, i = contar_estados(lista)
            print(f"Dia {dia:02d} | Susceptibles: {s} | Infectados: {i}")
if __name__ == "__main__":
    # Ejecutar primero las pruebas
    probar()
    # Bucle principal
    continuar = "s"
    while continuar.lower() == "s":
        ejecutar_simulacion()
        continuar = input("\n¿Ejecutar otra simulacion? (s/n): ")
    print("\nPrograma terminado.")
