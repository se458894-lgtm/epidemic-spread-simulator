import random
def solicitar_datos():
    
    print("--- CONFIGURACIÓN DE LA SIMULACIÓN ---")
    poblacion = int(input("Ingresa la población total: "))
    infectados = int(input("Ingresa el número de infectados iniciales: "))
    probabilidad = float(input("Ingresa la probabilidad de contagio (ej. 0.3): "))
    return poblacion, infectados, probabilidad

def evaluar_contagio(probabilidad_contagio):
