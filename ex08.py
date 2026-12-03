################################################################
# Descrição: Elaborar um programa que leia uma matriz A de uma #
#   dimensão com dez elementos inteiros. Construir uma matriz  #
#   C                                                          #
#   de duas dimensões com três colunas, sendo a primeira       #
#   coluna                                                     #
#   da matriz C formada pelos elementos da matriz A somados    #
#   com                                                        #
#   5, a segunda coluna seja formada pelo valor do cálculo da  #
#   fatorial de cada elemento correspondente da matriz A e a   #
#   terceira e última coluna pelos quadrados dos elementos     #
#   correspondentes da matriz A. Apresentar a matriz C.        #
# Parâmetros de entrada: Dez números inteiros não negativos.   #
# Valores de saída: A matriz C, com dez linhas e três colunas. #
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
    a = ler_vetor("A", 10, nao_negativo=True)
    c = [[n + 5, factorial(n), n ** 2] for n in a]

    print("Matriz C:")
    print("n + 5\tn!\tn²")
    for linha in c:
        print(*linha, sep="\t")


if __name__ == "__main__":
    main()
