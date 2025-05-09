import time
from bdm import BDM
from kmp import search_KMP
from bm import search_BSM
from experimento import genera_adn, pattern_extract

if __name__ == "__main__":
    # Generamos la cadena ADN
    ADN = genera_adn()
    # Extraemos el patrón
    p = pattern_extract(10, ADN)
    # Medimos el tiempo de ejecución
    start_time = time.time()
    # Buscamos el patrón en la cadena ADN
    BDM(p, ADN)
    # Imprimimos el tiempo de ejecución
    print(f"Tiempo de ejecución: {time.time() - start_time}")

    end_time = time.time()  # marca el final
    execution_time_BDM = end_time - start_time
    print(f"Tiempo de ejecución: {execution_time_BDM:.6f} segundos")

    start_time = time.time()  # marca el inicio
    # Buscamos el patrón en la cadena ADN
    search_BSM(ADN, p)
    # Imprimimos el tiempo de ejecución
    end_time = time.time()  # marca el final    
    execution_time_BSM = end_time - start_time
    print(f"Tiempo de ejecución: {execution_time_BSM:.6f} segundos")

    start_time = time.time()  # marca el inicio
    # Buscamos el patrón en la cadena ADN
    search_KMP(ADN, p)
    # Imprimimos el tiempo de ejecución
    end_time = time.time()  # marca el final
    execution_time_KMP = end_time - start_time
    print(f"Tiempo de ejecución: {execution_time_KMP:.6f} segundos")
    # Imprimimos el tiempo de ejecución
    print(f"Tiempo de ejecución: {execution_time_KMP:.6f} segundos")
    
    