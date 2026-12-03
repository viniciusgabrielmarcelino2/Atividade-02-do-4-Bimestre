################################################################
# Descrição: Escrever um programa que leia 25 elementos        #
#   (valores reais) para temperaturas em graus Celsius e       #
#   armazene esses valores em uma matriz A de uma dimensão do  #
#   tipo vetor. Construir uma matriz B de mesmo tipo e         #
#   dimensão,                                                  #
#   em que cada elemento da matriz B deve ser a conversão da   #
#   temperatura em graus Fahrenheit do elemento correspondente #
#   da matriz A. Apresentar os elementos das matrizes A e B.   #
# Parâmetros de entrada: 25 temperaturas reais em graus        #
#   Celsius.                                                   #
# Valores de saída: Os vetores A (Celsius) e B (Fahrenheit).   #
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
    a = ler_vetor("A", 25, real=True)
    b = [celsius * 9 / 5 + 32 for celsius in a]

    print("A (°C):", a)
    print("B (°F):", b)


if __name__ == "__main__":
    main()
