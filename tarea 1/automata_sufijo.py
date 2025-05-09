
# automata no determinista de sufijos
# recibe un string p y devuelve un diccionario con las transiciones del autómata
# (string) -> Dict
def afnd_suf(p: str) -> dict:
    delta = {}
    for i in range(len(p), 0, -1):
        q_i = i
        delta[(q_i, p[i-1])] = q_i + 1
    return delta

#DAWG(p) es el algoritmo que genera el autómata determinista de sufijos dado el no determinista
#recibe un string p y devuelve un diccionario con las transiciones del autómata
#(string) -> Dict
def DAWG(p: str) -> dict:
    Delta = {}
    q_0 = q_0_generation(p)
    F = []
    not_visited = [q_0]  
    delta = afnd_suf(p)     
    sigma = set(p)
      
    while not_visited:
        state = not_visited.pop()
        for letter in sigma:
            entry = set()
            for element in state:
                if (element, letter) in delta:
                    entry.add(delta[(element, letter)])
            if entry:
                if entry not in not_visited:
                    not_visited.append(entry)
                Delta[(tuple(state), letter)] = entry


#Función que genera el estado inicial q_0 del autómata finito determinista de sufijos DAWG(p)
#recibe un string p y devuelve una lista con los estados iniciales
#(string) -> List
def q_0_generation(p: str) -> list:
    q_0 = []
    i=0
    for i in range(len(p)+2):
        q_0.append(i)
    return q_0


#Función que genera el conjunto de estados finales F del autómata finito determinista de sufijos DAWG(p)
#recibe un string p y un diccionario D con las transiciones del autómata
#y devuelve un conjunto con los estados finales
#(string, Dict) -> Set
def F_obtain(p: str, D: dict) -> set:
    l = len(p) + 1
    result = set()
    for subset in D.values():
        if l in subset:
            result.add(tuple(subset))
    return result

#De la misma forma hacemos un método que nos retorne el estado inicial del nuevo afd generado por DAWG(p)
#recibe un string p y devuelve un conjunto con los estados iniciales
#(string) -> Set
def q0_obtain(p: str) -> set:
    q_0 = set()
    for i in range(len(p)+2):
        q_0.add(i)
    return q_0