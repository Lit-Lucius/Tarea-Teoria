import numpy as np

#Implementamos afnd de suf(p)

#(estado,string) -> estado
def afnd_suf(p):
    delta = {}
    delta[0,""] = []
    for i in range(len(p),0,-1):
        q_i = i
        delta[q_i,p[i-1]] = [q_i + 1]
    for j in range(1, len(p) + 2):
        delta[0,""].append(j)
    return delta


#Ahora necesitamos crear la transición de AFND a AFD mediante det(M), para esto usaremos el algoritmo visto en clases

#Primero creamos la matriz de 2^{largo_palabra}x|sigma| con la librería numpy


def matrix_creation(p):
    sigma = list(set(p))
    matrix = np.empty((2**(len(p)+1),len(sigma)+1),dtype=object) #La matriz va a tener estas dimensiones predefinidas y va a estar llena de 0 en un principio
    #necesitamos rellenar la matriz con listas vacías
    for i in range(2**(len(p)+1)):
        for j in range(len(sigma)+1):
            matrix[i,j] = []
    return matrix #Además la matriz retornada debe aceptar objetos dentro de cada tupla (i,j) pues ahora los estados pueden ser conjuntos de estados

#Además de la matriz necesitamos crear una forma de generar el conjunto potencia de estados provenientes del AFND


def power_set_creation(p):
    lst = []
    for i in range (len(p)+2):
        lst.append(i)
    result = [[]]
    for elem in lst:
        new_subsets = []
        for subset in result:
            new_subsets.append(subset + [elem])
        result.extend(new_subsets)
    return result

def DAWG(p):
#La idea es rellenar para todo i (filas) con los elementos de las partes de los estados matrix[i,0] y para todo j con sigma matrix[0,j]
    matrix = matrix_creation(p)
    sigma = [[]] + list(set(p)) #Se deja un espacio vacío en la matriz pues 0,0 no significa nada
    power_set = power_set_creation(p)
    for i in range(len(power_set)):
        matrix[i,0] = power_set[i]
    for j in range(len(sigma)):
        matrix[0,j] = sigma[j]
#Una vez tenemos esto, debemos ir rellenando la matriz según el delta de AFND de los sufijos que construimos antes
    delta = afnd_suf(p)
    for i,subset in enumerate(power_set[1:],start=1): #recorremos con un for las tuplas i,subconjunto de P(estados), partimos de 1 pues 0 contiene una lista vacia
        for j,letter in enumerate(sigma[1:],start=1): #recorremos con otro for las tuplas j, letras de sigma, partimos de 1 pues el 0 contiene una lista vacia
            for state in subset: #recorremos con otro for cada estado dentro de los subconjuntos de estados en P(estados)
                if (state,letter) in delta:
                    matrix[i,j].append(delta[state,letter])
            if matrix[i, j]:
                matrix[i, j] = list(set(matrix[i, j]))
#A forma de tratamiento de datos que posee la matriz y con le objetivo de optimizar la búsqueda de (estado,string) = estado posteriormente,
#debemos trasladar los datos a un diccionario ignorando las transiciones vacías
    dic = {}
    for i,subset in enumerate(power_set[1:],start=1):
        for j,letter in enumerate(sigma[1:],start=1):
            if matrix[i,j] != []:
                key = (tuple(matrix[i,0]),matrix[0,j])
                dic[key] = matrix[i,j]
    return dic

print(DAWG("banana"))
#Necesitamos una forma de que, una vez construido DAWG(p), obtener el conjunto de estados finales F y q_0
def F_obtain(p):
    result = []
    l = len(p) + 1
    power_set = power_set_creation(p)
    for subset in power_set:
        if l in subset:
            result.append(tuple(subset))
    return result


#De la misma forma hacemos un método que nos retorne el estado inicial del nuevo afd generado por DAWG(p)
def q0_obtain(p):
    power_set = power_set_creation(p)
    return power_set[len(power_set)-1]

""" def dead_state(p):
    sumidero = set()
    power_set = power_set_creation(p)
    D = DAWG(p)
    sigma = list(set(p))
    for estado in power_set[1:]:
        es_sumidero = all(D[tuple(estado),letter] == estado for letter in sigma)
        if es_sumidero:
            sumidero.add(estado)

dead_state("banana") """


"""
#En base a todos estos elementos tenemos que construir el algoritmo BDM
def BDM(p,T):
    #Preprocesamiento
    m = len(p)
    n = len(T)
    p_reversed = p[::-1] #Generamos la palabra en reversa
    D = DAWG(p_reversed) #La pasamos por el algoritmo DAWG
    
    #Búsqueda
    pos = 0
    while pos <= n-m:
        j = m-1
        last = m
        estado = tuple(q0_obtain(p_reversed))
        while any(key[0] == estado for key in D):
            estado = tuple(D[estado, T[pos+j]])
            j-=1
            if estado in F_obtain(p_reversed):
                if j>0:
                    last = j
                else:
                    print(f"Ocurrencia de p en {pos + 1}")
        pos = pos + last 
    return 
print(BDM("banana","xbanana"))
"""

"""BDM"""
def bdm(p, T):
    n = len(T)
    m = len(p)
    p_reversed = p[::-1]  # Generamos la palabra en reversa
    D = DAWG(p_reversed)
    F = F_obtain(p_reversed)
    pos = 0
    while pos < n - m:
        j = m
        last = m
        estado = q0_obtain(p_reversed)
        while j >= 0:
            key = (estado, T[pos + j])
            if key in D:
                estado = D[key]
            else:
                break

            estado = tuple(D[key])

            if estado in F:
                if j > 0:
                    last = j
                else:
                    print(f"Ocurrencia de p en {pos + 1}")
                    break
            j -= 1
        if j < 0:
            pos += 1
        else:
            pos += max(1, last)
    return


""""
        while estado != []:
            estado = D[estado][T[pos + j]]
            j -= 1

            if estado in F:
                if j > 0:
                    last = j
                else:
                    pos += 1
    pos += pos + last
"""



'''EXPERIMENTO CON LA GENERACION DE CADENAS ADN'''
n = 2**20 #longitud de la cadena
j= [6, 7, 8, 9, 10] #indice para substrings de longitud 2**j
ADN = ["A", "C", "G", "T"] #Alfabeto ADN
def genera_adn(n, ADN):
    return ''.join(np.random.choice(ADN, n)) #Genera una cadena de longitud n con letras elegidas al azar del alfabeto ADN
