import random
def solicitar_datos():
    print("--- CONFIGURACION DE LA SIMULACION ---")
    poblacion = int(input("Ingresa la poblacion total: "))
    
    infectados = int(input("Ingresa el numero de infectados iniciales: "))
    while infectados > poblacion or infectados < 1:
        print("Error: Los infectados deben ser mayores a 0 y menores que la poblacion.")
        infectados = int(input("Ingresa el numero de infectados iniciales: "))
        
    probabilidad = float(input("Ingresa la probabilidad de contagio (ej. 0.3): "))
    
    return poblacion, infectados, probabilidad


def evaluar_contagio(probabilidad_contagio):
    numero_azar = random.random()  
    
    if numero_azar < probabilidad_contagio:
        return True
    else:
        return False


