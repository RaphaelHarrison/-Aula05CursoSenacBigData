# Match Case

# print("""
#       [1] - Marketing
#       [2] - Financeiro
#       [3/4/5] - ADM
#       [6/7/8/9] - TI
#       [10] - Serviços Gerais
#       """)
# codigo = int(input("Informe o código de acesso: "))
# match codigo:
#     case 1:
#         print("Entrando em contado com a área de Marketing.")
#     case 2:
#         print("Entrando em contado com o Financeiro.")
#     case 3 | 4 | 5:
#         print("Entrando em contato com a Administração.")
#     case 6 | 7 | 8 | 9:
#         print("Entrando em contato com a área de TI")
#     case 10:
#         print("Encaminhando para o pessoal de Serviços Gerais")
#     case _:
#         print("FAVOR REINICIAR E ESCOLHER UMA DAS OPÇÕES ANTERIORES.")

# Verificação Faixa Etária

# idade = int(input("Informe a idade: "))

# match idade:
#     case i if 0 <= i < 12:
#         print("Criança")
#     case i if 12 <= i < 18:
#         print("Adolescente")
#     case i if i >= 18:
#         print("Adulto")
#     case _:
#         print("Idade Inválida")

# Escolha forma de pagamento

valor = float(input("Entre com o valor do produto: "))
print("""
      ESCOLHA A FORMA DE PAGAMENTO
      [1] - Pix (12% de desconto)
      [2] - Débito (8% de desconto)
      [3] - Crédito (5% de desconto)
      [4] - Dinheiro (15% de desconto)      
      """)
novo_valor = 0

opcao =  int(input("Escolha uma das opções: "))
match opcao:
    case 1:
        novo_valor = valor -(valor * 0.12)
        print(f"O valor era {valor} mas você ganhou 12% de desconto e vai pagar apenas {novo_valor}")
    case 2:
        novo_valor = valor -(valor * 0.08)
        print(f"O valor era {valor} mas você ganhou 8% de desconto e vai pagar apenas {novo_valor}")
    case 3:
        novo_valor = valor -(valor * 0.05)
        print(f"O valor era {valor} mas você ganhou 8% de desconto e vai pagar apenas {novo_valor}")
    case 4:
        novo_valor = valor -(valor * 0.15)
        print(f"O valor era {valor} mas você ganhou 8% de desconto e vai pagar apenas {novo_valor}")
    case _:
        print("Opção inválida. Favo reinicie")