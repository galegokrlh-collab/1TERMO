# print("aula de condições lógicas ")
# # Condições lógicas
# # if: "Senão , se" ( usado pra múltiplas de condições).
# # else: "Senão" (executa se nenhumas das anteriores for verdadeira).

# # print("Verificar maioriddade")
# # idade = int(input("digite sua idade"))

# # if idade >= 18:
# #   print("Você é adulto")
# # elif idade >=16:
# #        print ("Você não é adulto mais pode votar")
# # else:
# #      print("Você é adolescente")

#      # Sinais de > Maior e >= Maior igual
#      # Sinais de < Menor e <= Menor igual
#      # Sinais de ==

#      #Exemplo 2
# print("loja")
# print("Bem-Vindo ao sistema do Brunão")
# print("OPções")
# print(" 1- Sapato")
# print(" 2- Roupas ")
# print(" 3- Pefumes")

# escolha = int(input("Digite sua escolha pelo número da opção:"))
# if escolha == 1:
#     print ("Você quer comprar sapatos, OK")
#     v1 = float(input("Digite o valor do produto:"))
#     qt1 = int(input("Digite a quantidade desejada:"))
#     total = v1 * qt1
#     print("SUa compra de sapatos foi um total de: ", total)
# elif escolha == 2: 
#     print ("Você escolheu Sapatos")
# elif escolha == 3:
#     print ("Você escolheu Perfumes") 
# else: 
#     print ("Obrigado por utilizar o sistema do arthur")                               
# # Exemplo 3
# print("Escolha uma opção para iniciar o sistema")
# print("Séries = S")
# print("Filmes = F")
# Categoria - input("Digite sua categoria")
# if categoria == "S":
#     print ("Você escolheu Séries")
# elif categoria == "F":
#     print("Você escolheu Filmes")
# else:
#     print ("Obrigado por eascolher uma das categorias")




# cALCULADORA # type: ignore
    
#     print("Bem vindo ao nosso sistema operacional CALCULATION")
#     print("OPeradores Mátematicos")
#     print("Para somar - digite A")
#     print("Para subtrair - digite B")
#     print("Para multiplicar - digite C")
#     print("Para dividir - digite D")

# operadores = input("digite sua escoha de operadores")

# if operadores =="Som":
#     soma1 = float(input("Digite o primeiro valor"))
#     soma2 = float(input("Digite o segundo valor"))
#     tsoma = soma1 + soma2
#     print("O cálculo de soma foi", tsoma)
# elife operadores == "Sub"
#     sub1 = float(input("Digite o preimeiro valor"))
#     sub2 = float(input("Digite o segundo valor"))
#     tsub = sub1 - sub2
# print("O cálculo de subtração foi:", tsub)

#EXERCÍCIO 2 

print("Digite eu para prosseguir com as perguntas")
nome = input("Qual é seu nome?")
curso = input("que curso você está cursando no senai")
anoatual = float(input("digite o ano atual"))
idade = float(input("informe seu ano de nascimento para saber sua idade"))

calculoidade = anoatual - idade
print(" Seu nome é: ", nome , "E seu curso é: ", curso , "E sua idade é: ", calculoidade)



#EXERCICIO 3

print("Bem-Vindo ao restaurante BRUNÃO")
print("Aqui no restaurante temos uma taxa de gorjeta de 5 a 10%" )
garcom = int(input("1 - Garçom com 10% ou Garçom sem 5%"))

if garcom == 1:
    comanda = float(input("Digite o valor da comanda"))
    total = comanda * (10/100) + comanda
    print("Sua comanda foi um total de: ", total)
else:
    print("Obrigado por visitar nosso restaurante")




