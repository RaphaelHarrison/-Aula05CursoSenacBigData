# escreva um programa que leia o código de origem de um produto e imprima na tela a região da sua procedencia 
# 1SUL 2NORTE 3LESTE 4OESTE 5,6NORDESTE 7,8,9SUDESTE 10CENTRO-OESTE 11NOROESTE 
# CASO NÃO TENHA IDENTIFICAÇÃO O PRODUTO DEVE SER CARACTERIZADO COMO IMPORTADO

print("""
      [1] - Sul
      [2] - Norte
      [3] - Leste
      [4] - Oeste
      [5|6] - Nordeste
      [7|8|9] - Sudeste
      [10] - Centro-Oeste
      [11] - Noroeste
      """)

origem = int(input("Informe o código de origem do produto(caso não tenha digite qualquer outro número para que seja listado como IMPORTADO): "))
match origem:
    case 1:
        print("Esse produto vem do Sul.")
    case 2:
        print("Esse produto vem do Norte.")
    case 3:
        print("Esse produto vem do Leste.")
    case 4:
        print("Esse produto vem do Oeste.")
    case 5 | 6:
        print("Esse produto vem do Nordeste.")
    case 7 | 8 | 9:
        print("Esse produto vem do Sudeste.")
    case 10:
        print("Esse produto vem do Centro-Oeste.")
    case 11:
        print("Esse produto vem do Noroeste.")
    case _:
        print("Este produto é importado.")