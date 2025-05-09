
if __name__ == "__main__":
    # Generamos la cadena ADN
    ADN = genera_adn(n, ADN)
    # Extraemos el patrón
    p = pattern_extract(10, ADN)
    # Medimos el tiempo de ejecución
    start_time = time.time()
    # Buscamos el patrón en la cadena ADN
    BDM(p, ADN)
    # Imprimimos el tiempo de ejecución
    print(f"Tiempo de ejecución: {time.time() - start_time}")
