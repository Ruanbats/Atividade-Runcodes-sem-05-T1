def quantidade_h(minutos):
    return minutos // 60
def quantidade_m(minutos):
    return minutos % 60

def main():
    #Entrada de dados
    print("Insira uma quantidade de minutos para serem convertidos em hora(s) e minuto(s).")
    print("Quantidade de minutos:")
    minutos = int(input())

    #processamento
    horas = quantidade_h(minutos)
    Minutos = quantidade_m(minutos)

    #saida de dados
    print(f"convertendo {minutos} minutos é equivalente a {horas}h:{Minutos}min")

if __name__ == '__main__':
    main()                   
