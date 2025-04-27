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