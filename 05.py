def inverter(numero):
    u = numero % 10
    numero = numero // 10
    d = numero %10
    numero = numero // 10
    c = numero % 10
    numero = numero // 10
    m = numero % 10
    numero_invertido = (u * 1000) + (d * 100) + (c * 10) + m
    return numero_invertido

def main():
    #Entrada de dados
    print("Digite um número entre 1000 e 9999 e descubra sua ordem inversa.")
    print("Numero:")
    numero = int(input())

    #processamento
    invertido = inverter(numero)

    #saida de dados
    print(f"O numero {numero} invertido é igual a {invertido}")

if __name__ == '__main__':
    main()
