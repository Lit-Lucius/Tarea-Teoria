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
def evaluar_algoritmos(n):
    js = [6, 7, 8, 9, 10]
    repeticiones = n

    tiempos_kmp = []
    tiempos_bm = []
    tiempos_bdm = []

    for j in js:

        tiempos_j_kmp = []
        tiempos_j_bm = []
        tiempos_j_bdm = []

        for _ in range(repeticiones):
            texto = genera_adn()
            patron = pattern_extract(j, texto)

            tiempos_j_kmp.append(medir_tiempo(BDM, texto, patron))
            tiempos_j_bm.append(medir_tiempo(search_BSM, texto, patron))
            tiempos_j_bdm.append(medir_tiempo(search_KMP, texto, patron))

        tiempos_kmp.append(sum(tiempos_j_bdm)/repeticiones)
        tiempos_bm.append(sum(tiempos_j_bm)/repeticiones)
        tiempos_bdm.append(sum(tiempos_j_kmp)/repeticiones)

    # Graficar
    plt.plot(js, tiempos_kmp, label='KMP')
    plt.plot(js, tiempos_bm, label='Boyer-Moore')
    plt.plot(js, tiempos_bdm, label='BDM')
    plt.xlabel('j (longitud del patrón)')
    plt.ylabel('Tiempo promedio (segundos)')
    plt.title('Comparación de algoritmos de búsqueda')
    plt.legend()
    plt.grid(True)
    plt.show()