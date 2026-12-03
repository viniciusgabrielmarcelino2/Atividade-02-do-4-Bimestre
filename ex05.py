################################################################
# Descrição: Elaborar um programa que leia uma matriz A de uma #
#   dimensão com seis elementos do tipo real. Construir uma    #
#   matriz B, em que cada posição de índice ímpar da matriz B  #
#   deve ser atribuída com um elemento de índice par existente #
#   na matriz A e cada posição de índice par da matriz B deve  #
#   ser atribuída com um elemento de índice ímpar existente na #
#   matriz A. Apresentar os elementos das duas matrizes.       #
# Parâmetros de entrada: Seis números reais.                   #
# Valores de saída: O vetor A e o vetor B com os elementos     #
#   trocados aos pares.                                        #
# Autor: Vinicius Gabriel Marcelino Maciel                     #
################################################################

def ler_vetor(nome, quantidade, real=False):
    vetor = []
    while len(vetor) < quantidade:
        entrada = input(f"{nome}[{len(vetor)}]: ")
        try:
            valor = float(entrada.replace(",", ".")) if real else int(entrada)
        except ValueError:
            print("Digite um número real.")
            continue
        vetor.append(valor)
    return vetor


def main():
    a = ler_vetor("A", 6, real=True)
    # Cada posição recebe o elemento vizinho do par de índices.
    b = []
    for indice in range(0, len(a), 2):
        b.append(a[indice + 1])
        b.append(a[indice])

    print("Matriz A:", a)
    print("Matriz B:", b)


if __name__ == "__main__":
    main()
