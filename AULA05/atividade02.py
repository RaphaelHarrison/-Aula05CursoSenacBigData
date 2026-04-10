#a pessoa digitara um valor e tem q mostrar se o valor é positivo ou negativo

numero = int(input("Entre com um número para saber se ele é positivo ou negativo: "))

match numero:
    case n if n == 0:
        print("Neutro")
    case n if n > 0:
        print("Positivo")
    case n if n < 0:
        print("Negativo")