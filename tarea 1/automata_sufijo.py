
# automata no determinista de sufijos
# dado una palabra p, genera las transiciones 
def afnd_suf(p):
    delta = {}
    for i in range(len(p), 0, -1):
        q_i = i
        delta[(q_i, p[i-1])] = q_i + 1
    return delta

#DAWG(p) es el algoritmo que genera el autómata determinista de sufijos
def DAWG(p):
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
def q_0_generation(p):
    q_0 = []
    i=0
    for i in range(len(p)+2):
        q_0.append(i)
    return q_0