import numpy as np
import matplotlib.pyplot as plt
from bdm import BDM
from kmp import search_KMP
from bm import search_BSM
import time

# generar una cadena ADN aleatoria
# retorna un string de longitud n 
# () -> str
def genera_adn():
    n = 2**20 #longitud de la cadena
    ADN = ["A", "C", "G", "T"] #Alfabeto ADN
    return ''.join(np.random.choice(ADN, n))


# extraer un patrón de longitud 2**j de la cadena ADN
# recibe un entero j y un string ADN
# (int, str) -> str
def pattern_extract(j,ADN):
    i = np.random.randint(0,len(ADN)-2**j+1)
    p = ADN[i:i+2**j]
    return p

#genera extractos de la cadena ADN de manera aleatoria en funcion de j
#recibe un string ADN y una lista de enteros j
# (str, list) -> list
def patrones(ADN, j):
    return [pattern_extract(k, ADN) for k in j]

# medir el tiempo de ejecución de un algoritmo
# recibe un algoritmo, un string ADN y un patrón
# (function, str, str) -> float
def medir_tiempo(algoritmo, texto, patron):
    inicio = time.time()
    algoritmo(patron, texto)
    fin = time.time()
    return fin - inicio

# funcion para evaluar los algoritmos de búsqueda para n repeticiones
def evaluar_algoritmos():
    ADN = genera_adn()
    j = [6, 7, 8, 9, 10]
    patrones = []
    for k in j:
        patrones.append(pattern_extract(k, ADN))

    tiempos_BDM = []
    tiempos_BSM = []
    tiempos_KMP = []

    for i in range(len(j)):
        tiempo_BDM = medir_tiempo(BDM, ADN, patrones[i])
        tiempo_BSM = medir_tiempo(search_BSM, ADN, patrones[i])
        tiempo_KMP = medir_tiempo(search_KMP, ADN, patrones[i])

        tiempos_BDM.append(tiempo_BDM)
        tiempos_BSM.append(tiempo_BSM)
        tiempos_KMP.append(tiempo_KMP)

    return tiempos_BDM, tiempos_BSM, tiempos_KMP

def n_evaluaciones(n):
    n_repeticiones_bdm = []
    n_repeticiones_bsm = []
    n_repeticiones_kmp = []

    for i in range(n):
        tiempos_BDM, tiempos_BSM, tiempos_KMP = evaluar_algoritmos()
        print(f"Evaluación {i+1}:")
        print(f"BDM: {tiempos_BDM}")
        print(f"BSM: {tiempos_BSM}")
        print(f"KMP: {tiempos_KMP}")
        n_repeticiones_bdm.append(tiempos_BDM)
        n_repeticiones_bsm.append(tiempos_BSM)
        n_repeticiones_kmp.append(tiempos_KMP)

    m1 = np.array(n_repeticiones_bdm)
    m2 = np.array(n_repeticiones_bsm)
    m3 = np.array(n_repeticiones_kmp)

    x = np.arange(5)
    z = np.arange(n)
    
    fig = plt.figure(figsize=(10, 6))
    ax = fig.add_subplot(111, projection='3d')
    X, Z = np.meshgrid(x, z)
    
    ax.plot_surface(X, Z, m1, label='BDM', color='blue', alpha=0.6)
    ax.plot_surface(X, Z, m2, label='BSM', color='red', alpha=0.6)
    ax.plot_surface(X, Z, m3, label='KMP', color='green', alpha=0.6)

    ax.set_xlabel('Tamaño del patrón')
    ax.set_ylabel('Repeticiones')
    ax.set_zlabel('Tiempo de ejecución (segundos)')
    ax.set_title('Comparación de algoritmos de búsqueda')

    ax.legend()

    plt.tight_layout()
    plt.show()

    plt.tight_layout()
    plt.show()
