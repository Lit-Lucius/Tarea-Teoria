import numpy as np

# generar una cadena ADN aleatoria
# retorna un string de longitud n 
# () -> str
def genera_adn():
    n = 2**20 #longitud de la cadena
    ADN = ["A", "C", "G", "T"] #Alfabeto ADN
    return ''.join(np.random.choice(ADN, n))

def pattern_extract(j,ADN):
    i = np.random.randint(0,len(ADN)-2**j+1)
    p = ADN[i:i+2**j]
    return p
