import numpy as np

#Implementamos afnd de suf(p)

#(estado,string) -> estado
def afnd_suf(p):
    delta = {}

    # Transiciones desde cada estado por un símbolo (de derecha a izquierda)
    for i in range(len(p), 0, -1):
        q_i = i
        delta[(q_i, p[i-1])] = q_i + 1

    # Transiciones epsilon desde estado inicial 0 a todos los posibles inicios de sufijos
    delta[(0, "")] = [j for j in range(1, len(p)+2)]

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
    pos = 0
    while pos <= n-m:
        j = m-1
        last = m-1
        estado = tuple(Q_0)
        while (estado,T[pos+j]) in D:
            estado = tuple(D[estado, T[pos+j]])
            j-=1
            if estado in F:
                if j>=0:
                    last = j
                else:
                    print(f"Ocurrencia de p en {pos+1}")
        pos = pos + last + 1



#Testing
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
        self.assertIn("Ocurrencia de p en 5", output)
        self.assertIn("Ocurrencia de p en 9", output)
        self.assertIn("Ocurrencia de p en 20", output)
        self.assertEqual(len([line for line in output if "Ocurrencia" in line]), 3)

    def test_exact_match(self):
        BDM("hola", "hola")
        output = self.get_output()
        self.assertIn("Ocurrencia de p en 1", output)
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
            "Ocurrencia de p en 1",
            "Ocurrencia de p en 2",
            "Ocurrencia de p en 3",
            "Ocurrencia de p en 4"
        ]
        for e in expected:
            self.assertIn(e, output)


###Implementación de Knuth Morris Pratt y Boyer–Moore string-search

###KMP
# Python program to search the pattern in given text 
# using KMP Algorithm

def constructLps(pat, lps):
    
    # len stores the length of longest prefix which 
    # is also a suffix for the previous index
    len_ = 0
    m = len(pat)
    
    # lps[0] is always 0
    lps[0] = 0

    i = 1
    while i < m:
        
        # If characters match, increment the size of lps
        if pat[i] == pat[len_]:
            len_ += 1
            lps[i] = len_
            i += 1
        
        # If there is a mismatch
        else:
            if len_ != 0:
                
                # Update len to the previous lps value 
                # to avoid redundant comparisons
                len_ = lps[len_ - 1]
            else:
                
                # If no matching prefix found, set lps[i] to 0
                lps[i] = 0
                i += 1

def search(pat, txt):
    n = len(txt)
    m = len(pat)

    lps = [0] * m
    res = []

    constructLps(pat, lps)

    # Pointers i and j, for traversing 
    # the text and pattern
    i = 0
    j = 0

    while i < n:
        
        # If characters match, move both pointers forward
        if txt[i] == pat[j]:
            i += 1
            j += 1

            # If the entire pattern is matched 
            # store the start index in result
            if j == m:
                res.append(i - j)
                
                # Use LPS of previous index to 
                # skip unnecessary comparisons
                j = lps[j - 1]
        
        # If there is a mismatch
        else:
            
            # Use lps value of previous index
            # to avoid redundant comparisons
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return res 

## Implementacion BMS
# Python3 Program for Bad Character Heuristic
# of Boyer Moore String Matching Algorithm

NO_OF_CHARS = 256


def badCharHeuristic(string, size):
    '''
    The preprocessing function for
    Boyer Moore's bad character heuristic
    '''

    # Initialize all occurrence as -1
    badChar = [-1]*NO_OF_CHARS

    # Fill the actual value of last occurrence
    for i in range(size):
        badChar[ord(string[i])] = i

    # return initialized list
    return badChar


def search(txt, pat):
    '''
    A pattern searching function that uses Bad Character
    Heuristic of Boyer Moore Algorithm
    '''
    m = len(pat)
    n = len(txt)

    # create the bad character list by calling
    # the preprocessing function badCharHeuristic()
    # for given pattern
    badChar = badCharHeuristic(pat, m)

    # s is shift of the pattern with respect to text
    s = 0
    while(s <= n-m):
        j = m-1

        # Keep reducing index j of pattern while
        # characters of pattern and text are matching
        # at this shift s
        while j >= 0 and pat[j] == txt[s+j]:
            j -= 1

        # If the pattern is present at current shift,
        # then index j will become -1 after the above loop
        if j < 0:
            print("Pattern occur at shift = {}".format(s))

            ''' 
                Shift the pattern so that the next character in text
                    aligns with the last occurrence of it in pattern.
                The condition s+m < n is necessary for the case when
                pattern occurs at the end of text
            '''
            s += (m-badChar[ord(txt[s+m])] if s+m < n else 1)
        else:
            '''
            Shift the pattern so that the bad character in text
            aligns with the last occurrence of it in pattern. The
            max function is used to make sure that we get a positive
            shift. We may get a negative shift if the last occurrence
            of bad character in pattern is on the right side of the
            current character.
            '''
            s += max(1, j-badChar[ord(txt[s+j])])

'''EXPERIMENTO CON LA GENERACION DE CADENAS ADN'''

#Experimento
j_arr= [6, 7, 8, 9, 10]
def genera_adn():
    n = 2**20 #longitud de la cadena
    ADN = ["A", "C", "G", "T"] #Alfabeto ADN
    return ''.join(np.random.choice(ADN, n)) #Genera una cadena de longitud n con letras elegidas al azar del alfabeto ADN

def pattern_extract(j,ADN):
    i = np.random.randint(0,len(ADN)-2**j+1)
    p = ADN[i:i+2**j]
    return p

ADN = genera_adn()
p = pattern_extract(3,ADN)
BDM(p,ADN)