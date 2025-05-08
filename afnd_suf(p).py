import numpy as np

#Implementamos afnd de suf(p)

#(estado,string) -> estado
def afnd_suf(p):
    delta = {}
    delta[0,""] = []
    for i in range(len(p),0,-1):
        q_i = i
        delta[q_i,p[i-1]] = q_i + 1
    for j in range(1, len(p) + 2):
        delta[0,""].append(j)
    return delta


#Ahora necesitamos crear la transición de AFND a AFD mediante det(M), para esto usaremos el algoritmo visto en clases

#Primero creamos la matriz de 2^{largo_palabra}x|sigma| con la librería numpy


def matrix_creation(p):
    sigma = list(set(p))
    matrix = np.empty((2**(len(p)+1),len(sigma)+1),dtype=object) #La matriz va a tener estas dimensiones predefinidas y va a estar llena de 0 en un principio
    #necesitamos rellenar la matriz con listas vacías
    for i in range(1,2**(len(p)+1)):
        for j in range(1,len(sigma)+1):
            matrix[i,j] = []
    return matrix #Además la matriz retornada debe aceptar objetos dentro de cada tupla (i,j) pues ahora los estados pueden ser conjuntos de estados

#Además de la matriz necesitamos crear una forma de generar el conjunto potencia de estados provenientes del AFND


def power_set_creation(p):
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

def DAWG(p):
#La idea es rellenar para todo i (filas) con los elementos de las partes de los estados matrix[i,0] y para todo j con sigma matrix[0,j]
    matrix = matrix_creation(p)
    sigma = [[]] + list(set(p)) #Se deja un espacio vacío en la matriz pues 0,0 no significa nada
    power_set = power_set_creation(p)
    for i in range(0,len(power_set)):
        matrix[i,0] = power_set[i]
    for j in range(0,len(sigma)):
        matrix[0,j] = sigma[j]
#Una vez tenemos esto, debemos ir rellenando la matriz según el delta de AFND de los sufijos que construimos antes
    delta = afnd_suf(p)
    for i,subset in enumerate(power_set[1:],start=1): #recorremos con un for las tuplas i,subconjunto de P(estados), partimos de 1 pues 0 contiene una lista vacia
        for j,letter in enumerate(sigma[1:],start=1): #recorremos con otro for las tuplas j, letras de sigma, partimos de 1 pues el 0 contiene una lista vacia
            for state in subset: #recorremos con otro for cada estado dentro de los subconjuntos de estados en P(estados)
                if (state,letter) in delta:
                    matrix[i,j].append(delta[state,letter])
#A forma de tratamiento de datos que posee la matriz y con le objetivo de optimizar la búsqueda de (estado,string) = estado posteriormente,
#debemos trasladar los datos a un diccionario ignorando las transiciones vacías
    dic = {}
    for i,subset in enumerate(power_set[1:],start=1):
        for j,letter in enumerate(sigma[1:],start=1):
            if matrix[i,j] != []:
                key = (tuple(matrix[i,0]),matrix[0,j])
                dic[key] = matrix[i,j]
    return dic

#Necesitamos una forma de que, una vez construido DAWG(p), obtener el conjunto de estados finales F y q_0
def F_obtain(p):
    l = len(p) + 1
    power_set = power_set_creation(p)
    result = [tuple(subset) for subset in power_set if l in subset]
    return result


#De la misma forma hacemos un método que nos retorne el estado inicial del nuevo afd generado por DAWG(p)
def q0_obtain(p):
    power_set = power_set_creation(p)
    return power_set[len(power_set)-1]

#En base a todos estos elementos tenemos que construir el algoritmo BDM
def BDM(p,T):
    
    #Preprocesamiento
    m = len(p)
    n = len(T)
    p_reversed = p[::-1] #Generamos la palabra en reversa
    D = DAWG(p_reversed) #La pasamos por el algoritmo DAWG
    Q_0 = q0_obtain(p_reversed)
    F = set(F_obtain(p_reversed))

    #Búsqueda
    #Caso base
    if (p == T):
        print(f"Ocurrencia de p en 0")
        return
    pos = 0
    while pos <= n-m:
        j = m-1
        last = m-1
        estado = tuple(Q_0)
        while j + pos <n and (estado,T[pos+j]) in D:
            print(j,last,estado)
            estado = tuple(D[estado, T[pos+j]]) #REVISAR
            print(estado)
            j-=1
            if estado in F:
                print(True)
                if j>0:
                    last = j
                else:
                    print(f"Ocurrencia de p en {pos+1}")
        pos = pos + last

BDM("banana","xanbanbanaabnabanana")

"""
import unittest
import io
import sys

class TestBDM(unittest.TestCase):
    def setUp(self):
        self.held_output = io.StringIO()
        self.original_stdout = sys.stdout
        sys.stdout = self.held_output

    def tearDown(self):
        sys.stdout = self.original_stdout

    def get_output(self):
        return self.held_output.getvalue().strip().splitlines()

    def test_single_occurrence(self):
        BDM("hola", "xxxxholaholasssaxxxhola")
        output = self.get_output()
        self.assertIn("Ocurrencia de p en 4", output)
        self.assertIn("Ocurrencia de p en 8", output)
        self.assertIn("Ocurrencia de p en 19", output)
        self.assertEqual(len([line for line in output if "Ocurrencia" in line]), 3)

    def test_exact_match(self):
        BDM("hola", "hola")
        output = self.get_output()
        self.assertIn("Ocurrencia de p en 0", output)
        self.assertEqual(len(output), 1)

    def test_no_match(self):
        BDM("hola", "xxxxxxxxx")
        output = self.get_output()
        self.assertEqual(len([line for line in output if "Ocurrencia" in line]), 0)

    def test_pattern_longer_than_text(self):
        BDM("largopatron", "corto")
        output = self.get_output()
        self.assertEqual(len([line for line in output if "Ocurrencia" in line]), 0)

    def test_multiple_adjacent(self):
        BDM("aa", "aaaaa")
        output = self.get_output()
        expected = [
            "Ocurrencia de p en 0",
            "Ocurrencia de p en 1",
            "Ocurrencia de p en 2",
            "Ocurrencia de p en 3"
        ]
        for e in expected:
            self.assertIn(e, output)

if __name__ == '__main__':
    unittest.main()

"""