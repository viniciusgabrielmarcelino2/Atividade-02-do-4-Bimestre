################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B #
#   de uma dimensão do tipo vetor com dez elementos inteiros   #
#   cada. Construir uma matriz C de mesmo tipo e dimensão que  #
#   seja formada pela soma dos quadrados de cada elemento      #
#   correspondente das matrizes A e B. Apresentar a matriz C   #
#   em                                                         #
#   ordem decrescente.                                         #
# Parâmetros de entrada: Dez inteiros para A e dez inteiros    #
#   para B.                                                    #
# Valores de saída: O vetor C com as somas dos quadrados em    #
#   ordem decrescente.                                         #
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
    a = ler_vetor("A", 10)
    b = ler_vetor("B", 10)
    c = [x ** 2 + y ** 2 for x, y in zip(a, b)]
    c.sort(reverse=True)

    print("Matriz C:", c)


if __name__ == "__main__":
    main()
