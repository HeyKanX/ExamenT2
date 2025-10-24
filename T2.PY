import random

# Función chr()
def generar_palabra():
    return ''.join(chr(random.randint(97, 122)) for _ in range(4))

def tiene_vocal(palabra):
    vocales = 'aeiou'
    return any(c in vocales for c in palabra)

# Función divide y venceras
def contar_palabras_con_vocales(matriz):
    contador = 0
    for fila in matriz:
        for palabra in fila:
            if tiene_vocal(palabra):
                contador += 1
    return contador

# Función principal para generar la matriz y aplicar la función
def resolver_matriz(tamano):
    matriz = [[generar_palabra() for _ in range(tamano)] for _ in range(tamano)]

    print("Matriz generada:")
    for fila in matriz:
        print(' '.join(fila))

    resultado = contar_palabras_con_vocales(matriz)
    print(f"\nNúmero de palabras con al menos una vocal: {resultado}")

# Solicitar al usuario el tamaño de la matriz
tamano_matriz = int(input("Ingresa el tamaño de la matriz (un número entero): "))
resolver_matriz(tamano_matriz)
