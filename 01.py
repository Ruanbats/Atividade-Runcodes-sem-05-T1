def calcular(a, b, c):
    return 2 * a + 5 * b - c

def main ():
    #Entrada de dados
    print("Por favor! Insira três valores inteiros, um para cada variável, consecutivamente, para obter a resolução da função 2 x A + 5 x B - C.")
    print("Primeiro valor:")
    valor_a = int(input())
    print("Segundo valor:")
    valor_b = int(input())
    print("Terceiro valor:")
    valor_c = int(input())

    #Processamento
    resultado = calcular(valor_a, valor_b, valor_c)

    #Saida de dados
    print(f"O resultado da função é igual a {resultado}")

if __name__ == '__main__':
    main()
