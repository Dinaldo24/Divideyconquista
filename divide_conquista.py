import random

# Genera una palabra aleatoria de 4 letras
def generar_palabra():
    return ''.join(chr(random.randint(97, 122)) for _ in range(4))

# Genera una matriz cuadrada de tamaño n
def generar_matriz(n):
    return [[generar_palabra() for _ in range(n)] for _ in range(n)]

# Verifica si una palabra tiene al menos una vocal
def tiene_vocal(palabra):
    vocales = "aeiou"
    return any(letra in vocales for letra in palabra)

#  divide y vencerás 
def contar_vocales(matriz):
    n = len(matriz)
    if n == 0:
        return 0

    if n == 1:
        return 1 if tiene_vocal(matriz[0][0]) else 0

    if n == 2 or n == 3:
        total = 0
        for fila in matriz:
            for palabra in fila:
                if tiene_vocal(palabra):
                    total += 1
        return total

    # Dividir en 4 submatrices
    mid = n // 2
    sub1 = [fila[:mid] for fila in matriz[:mid]]  # superior izquierda
    sub2 = [fila[mid:] for fila in matriz[:mid]]  # superior derecha
    sub3 = [fila[:mid] for fila in matriz[mid:]]  # inferior izquierda
    sub4 = [fila[mid:] for fila in matriz[mid:]]  # inferior derecha


    return (
        contar_vocales(sub1) +
        contar_vocales(sub2) +
        contar_vocales(sub3) +
        contar_vocales(sub4)
    )

# --- Programa principal ---
if __name__ == "__main__":
    n = int(input("Ingrese el tamaño de la matriz cuadrada: "))
    matriz = generar_matriz(n)

    print("\n🔹 MATRIZ GENERADA:\n")
    for fila in matriz:
        print("[", ", ".join(fila), "]")

    total = contar_vocales(matriz)
    print(f"\n Cantidad de palabras con al menos una vocal: {total}")