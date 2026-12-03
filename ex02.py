################################################################
# Descrição: Construir um programa que leia uma matriz A de    #
#   uma dimensão do tipo vetor com 30 elementos do tipo        #
#   inteiro.                                                   #
#   Ao final do programa, apresentar a quantidade de valores   #
#   pares e ímpares existentes na referida matriz.             #
# Parâmetros de entrada: 30 números inteiros.                  #
# Valores de saída: As quantidades de números pares e ímpares. #
# Autor: Vinicius Gabriel Marcelino Maciel                     #
################################################################

def ler_vetor(nome, quantidade):
    vetor = []
    while len(vetor) < quantidade:
        entrada = input(f"{nome}[{len(vetor)}]: ")
        try:
            valor = int(entrada)
        except ValueError:
            print("Digite um número inteiro.")
            continue
        vetor.append(valor)
    return vetor


def main():
    a = ler_vetor("A", 30)
    pares = sum(1 for numero in a if numero % 2 == 0)
    impares = len(a) - pares

    print("Pares:", pares)
    print("Ímpares:", impares)


if __name__ == "__main__":
    main()
