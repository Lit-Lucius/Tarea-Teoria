'''EXPERIMENTO CON LA GENERACION DE CADENAS ADN'''
n = 2**20 #longitud de la cadena
j= [6, 7, 8, 9, 10] #indice para substrings de longitud 2**j
ADN = ["A", "C", "G", "T"] #Alfabeto ADN
def genera_adn(n, ADN):
    return ''.join(np.random.choice(ADN, n)) #Genera una cadena de longitud n con letras elegidas al azar del alfabeto ADN
