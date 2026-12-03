################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B #
#   do tipo vetor com 15 elementos inteiros cada. Construir    #
#   duas                                                       #
#   outras matrizes C e D de mesmo tipo. Cada elemento da      #
#   matriz                                                     #
#   C deve ser o somatório do elemento correspondente da       #
#   matriz                                                     #
#   A, e cada elemento da matriz D deve ser o fatorial do      #
#   elemento correspondente da matriz B. Em seguida construir  #
#   uma matriz E, que deve conter a diferença dos elementos    #
#   das                                                        #
#   matrizes C e D com a soma dos elementos das matrizes A e   #
#   B.                                                         #
#   Apresentar os elementos da matriz E em ordem crescente.    #
# Parâmetros de entrada: 15 inteiros não negativos em A e 15   #
#   em B.                                                      #
# Valores de saída: O vetor E em ordem crescente.              #
# Autor: Vinicius Gabriel Marcelino Maciel                     #
################################################################

from math import factorial


def ler_vetor(nome, quantidade, nao_negativo=False):
    vetor = []
    while len(vetor) < quantidade:
        entrada = input(f"{nome}[{len(vetor)}]: ")
        try:
            valor = int(entrada)
        except ValueError:
            print("Digite um número inteiro.")
            continue
        if nao_negativo and valor < 0:
            print("Digite um inteiro não negativo.")
            continue
        vetor.append(valor)
    return vetor


def main():
    a = ler_vetor("A", 15, nao_negativo=True)
    b = ler_vetor("B", 15, nao_negativo=True)
    # O somatório de 1 até n é n * (n + 1) // 2, inclusive para n = 0.
    c = [n * (n + 1) // 2 for n in a]
    d = [factorial(n) for n in b]

    # Para cada posição: diferença entre C e D menos a soma de A e B.
    e = [(ci - di) - (ai + bi) for ai, bi, ci, di in zip(a, b, c, d)]
    e.sort()
    print("Matriz E:", e)


if __name__ == "__main__":
    main()
