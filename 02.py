def area(L):
    return L * L
def perimetro(L):
    return L * 4

def main():
    #Entrada de dados
    print("Insira o valor do lado de um quadrado, para descobrir sua área e o perímetro.")
    lado = float(input())

    #processamento
    area_a = area(lado)
    perimetro_p = perimetro(lado)

    #saida de dados
    print(f"A área do quadrado é igual a {area_a:>10.4f} cm²")
    print(f"Seu perímetro é igual a {perimetro_p:>10.4f} cm")

if __name__ == '__main__':
    main()


