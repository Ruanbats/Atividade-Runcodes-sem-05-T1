def aumento(preco, percentual_p):
    percentual = preco * (percentual_p / 100)
    return preco + percentual
def desconto(preco, percentual_p):
    percentual = preco * (percentual_p / 100)
    return preco - percentual

def main():
    #Etranda de dados
    print("Digite um valor para preço e um valor para percentual, e descubra o preço com acrescimo e com desconto percentual.")
    print("Valor do preço:") 
    preco_p = float(input().strip("R$"))
    print("Valor do percentual:")
    percentual_p = float(input().strip("%"))
    
    #Processamneto
    aumento_a = aumento(preco_p, percentual_p)
    desconto_d = desconto(preco_p, percentual_p)

    #saida de dados
    print(f"O valor de {preco_p}R$ com acrescimo de {percentual_p}% fica por {aumento_a:.2f}R$")
    print(f"O valor de {preco_p}R$ com desconto de {percentual_p}% fica por{desconto_d:.2f}R$")

if __name__ == '__main__':
    main()
