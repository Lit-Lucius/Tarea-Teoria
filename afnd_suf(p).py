#Implementamos afnd de suf(p)

#(estado,string) -> estado
def afnd_suf(p):
    delta = {}
    delta[0,""] = []
    for i in range(len(p),0,-1):
        q_i = i
        delta[q_i,p[i-1]] = q_i + 1
    for j in range(1,len(p)+2):
        delta[0,""].append(j)
    return delta

print(afnd_suf("banana"))

#Ahora necesitamos crear la transición de AFND a AFD mediante det(M), para esto usaremos el algoritmo visto en clases

#Primero creamos la matriz de 2^{largo_palabra}x|sigma| con la librería numpy

import numpy as np

def matrix_creation(p):
    sigma = list(set(p))
    matrix = np.zeros(2^len(p)+1,len(sigma)) #La matriz va a tener estas dimensiones predefinidas y va a estar llena de 0 en un principio

#Además de la matriz necesitamos crear una forma de generar el conjunto potencia de estados provenientes del AFND

def power_set(p):
    lst = []
    for i in range (1,len(p)+2):
        lst.append(i)
    result = [[]]
    for elem in lst:
        new_subsets = []
        for subset in result:
            new_subsets.append(subset + [elem])
        result.extend(new_subsets)
    return result
print(power_set("ho"))

    