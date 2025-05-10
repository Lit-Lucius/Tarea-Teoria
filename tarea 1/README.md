# Experimento de comparacion de algoritmos de busqueda de patrones en cadenas ADN
**CC3102**
##### profesor: Gonzalo Navarro

##### integrantes: Camilo Alvares, Luciano Tapia, Felipe Caballero

#

### Objetivo
El objetivo de este experimento es comparar el tiempo de ejecucion de los algoritmos de busqueda de patrones en cadenas ADN.

Estos algoritmos son:
- **KMP (Knuth Morris Pratt)**
- **BDM (Backward Dawg Machine)**
- **BM (Boyer–Moore)**

### Archivos
Estos son los archivos que contiene el proyecto, separados de manera modular en base a sus funcionalidades:
- **main.py:** es el archivo principal para ejecutar el experimento.
- **experimento.py:** contiene la implementación del experimento.
- **bdm.py:** contiene la implementación del algoritmo BDM.
- **kmp.py:** contiene la implementación del algoritmo KMP.
- **bm.py:** contiene la implementación del algoritmo Boyer–Moore.
- **automata_sufijo.py:** contiene la implementación del automata de sufijo y como transformarlo a un AFD utilizando DAWG

### Requisitos de instalación
Antes de ejecutar el código, hay que asegurarse de tener instalada una version de Python 3 o posterior. 

Ademas, se requieren de la instalacion de ciertas librerias. Para ello puede tomar dos opciones:

- Instalar las librerias con `pip install -r requirements.txt` directamente, esto hara que las dependencias queden de manera global en su dispositivo
- Generar un entorno virtual con `python3 -m venv venv` y luego activarlo con `source venv/bin/activate` y luego instalar las dependencias con `pip install -r requirements.txt`. Con esto se asegurara de no afectar otras dependencias instaladas en el sistema.

### Ejecucion

Para ejecutar el experimento, se debe ejecutar el archivo `main.py`. Este archivo contiene el experimento y los algoritmos de busqueda de patrones en cadenas ADN.

Una vez ejecutado el experimento, se generara un grafico con el tiempo de ejecucion de los algoritmos de busqueda de patrones en cadenas ADN.
