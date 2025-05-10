from automata_sufijo import DAWG, F_obtain, q0_obtain
#algoritmo de búsqueda de patrones BDM
# recibe un string p y un string T y retorna las posiciones de ocurrencia de p en T
# (str, str) -> None
def BDM(p: str, T: str):
    m = len(p)
    n = len(T)
    p_reversed = p[::-1] #Generamos la palabra en reversa
    D = DAWG(p_reversed) #La pasamos por el algoritmo DAWG
    Q_0 = q0_obtain(p_reversed)
    F = F_obtain(p_reversed,D)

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
                #else:
                    #print(f"Ocurrencia de p en {pos+1}")
        pos = pos + last + 1