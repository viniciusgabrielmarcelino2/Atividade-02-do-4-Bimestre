################################################################
# Descrição: Escrever um programa que leia duas matrizes A e B #
#   do tipo vetor com elementos do tipo STRING, sendo a matriz #
#   A                                                          #
#   com 10 elementos e a matriz B com 15 elementos. Construir  #
#   uma matriz C, sendo essa a junção das matrizes A e B.      #
#   Desta                                                      #
#   forma, a matriz C deve ter a capacidade de armazenar 25    #
#   elementos. Apresentar os elementos da matriz C, em ordem   #
#   decrescente.                                               #
# Parâmetros de entrada: Dez textos para A e 15 textos para B. #
# Valores de saída: Os 25 textos reunidos em C, em ordem       #
#   lexicográfica decrescente.                                 #
# Autor: Vinicius Gabriel Marcelino Maciel                     #
################################################################

def main():
    a = [input(f"A[{indice}]: ") for indice in range(10)]
    b = [input(f"B[{indice}]: ") for indice in range(15)]
    c = a + b
    c.sort(reverse=True)

    print("Matriz C:", c)


if __name__ == "__main__":
    main()
