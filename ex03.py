################################################################
# Descrição: Construir um programa que leia 15 elementos       #
#   numéricos inteiros em uma matriz A de uma dimensão do tipo #
#   vetor. Construir uma matriz B de mesmo tipo e dimensão, em #
#   que cada elemento seja o fatorial do elemento              #
#   correspondente                                             #
#   armazenado na matriz A. Apresentar os elementos da matriz  #
#   B                                                          #
#   ordenados de forma crescente.                              #
# Parâmetros de entrada: 15 números inteiros não negativos.    #
# Valores de saída: Os fatoriais em ordem crescente.           #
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
    b = [factorial(numero) for numero in a]
    b.sort()

    print("Matriz B:", b)


if __name__ == "__main__":
    main()
