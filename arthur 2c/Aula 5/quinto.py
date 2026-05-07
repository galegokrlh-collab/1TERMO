# # #1 ,0 Laço 'for' (Repetições Determinadas)
# # #Use o 'for' quando você sabe exatamente quantas vezes algo deve acntecer (como ler 10 sensoresou processar uma lista de peças)
# # #Exemplo: Relatório de produção Diária 
# # #Imagine que você tem uma meta de produzir 5 lotes e quer numera cada um 

# # #Exemplo 1
# # #for lote in range(1, 6)
# #  p#rint (f"processando lote número {lote }...")
# #  #print ("Qualidade verficada. [OK]")
# # #print ("Produção do dia finalizada!")

# # #Imagine que você queira atingir uma meta de produção de 5 carros e numera-los

# # #for carros in rages (1, 6)
# # # print(f"Produção de carros diários{carros}...")

# # # Exemplo 2 
# # # Contar até 4 
# # # for i in range (5)
# # #print(i)

#  #Exemplo 3
#  #pecas= ["Engrenagem","Eixo", "Rolamento", "Parafuso", "Martelo"]
# #tipospecas=["Barra Dentada", "Porca de Eixo"," Anel Externo", "Parafusos Phllips", "Martelo Cabeça Chata"]

# # for item in pecas 
# #    print(f"Item em estoque : {item}")
#   #  for tipos in tipospecas:
#  #       print(f"Minha lista de tipos de peças{tipospecas}")

#    # Exemplo 4 

#     print(" Loja do Galego")
#     print(" Bem vindo ao nosso menu digital")
#     print("ecolha abaixo o item que você deseja")
#     print("1 Pneu")
#     print(" 2 Polimento")
#     print("3 Envelopamento")

# # opcao = int(input("digite sua escolha"))

# if opcao = 1
#     for item in pecas:
#       print(f"Item em estoque"{item}"
            
# #Exercício 1
# #1 Contador de Produção (for)
# #Uma esteira processa 10 peças por ciclo. Crie um programa que use 
# #um for pa contar de 1 a 10 e, para cada número ,imprima :"peça n° X processsada com sucesso". No final, exiba "Ciclo de produção concluído".

# for ciclo in range(1,11):
#     print(f"Peça n° {ciclo}, processado com sucesso....")
# print("Ciclo de produção bem concluído ...")

# Execício 2 
# # Imagine a ´produção de frutas em um feira . Desejo apresentar as frutas banana, manga , melancia , abacaxi . Com uma quantidade de 10 bananas , 5 mangas , 10 melancias e 13 abacaxi
# print("Bem-vindo à nossa feira")
# print("Abaixo está nosso cardápio")

# for item in range(10):
#     print("banana")

# for item in range(5):
#     print("manga")

# for item in range(10):
#     print("melancia")

# for item in range(13):
#     print("abacaxi")

# # Exercício 3 
# # # Montar uma tabuada inicialmente pode ser usado por um valor fixo e depois usa a pergunta

# numero = int(input("Digite o valor"))

# print (f"Tabuada do {numero}:")
# for tabuada in range (1,11):
#     resultado = numero * tabuada
#     print (f"{numero} X {tabuada} = {resultado}")

# 2.0 Laço while (repetições inderteminadas)
#     Use o while quando você nao sabe quando vai parar . Ele depende 
# de uma condição (como um sensor de segurança ou um botão de emergência).
# Exemplo: Monitor de Temperatura (Loop Infinito Controlado)
# Repete enquanto a temperatura estiver segura
# Inicio
# import time 
# temperatura= 25
# while




# time.sleep (2)
# wperatura += 3 simulando o aquecimento da máquina 
# print("ALERTA!Temperatura atingiu o limite . Desligando motor ...")
# Exemplo: Menu de interação 
# != diferente 
# lower minusculo
# opper maiusculo 
# opcao = ""

# while opcao != "sair":
#     opcao = input("Digite a leitura do sensor ou 'sair' para fechar :").lower()
#     if opcao != "sair":
#             print(f"Dado'{opcao} registrado no banco de dados.")

#             print("Sistema encerrado")

#             # and e or 
        #    and comparações verdadeiras e iguais 
        #    or comparações verdadeiras e não iguais


#     #xecício 4 
# # Monitor de Pressão Crítiica (while)
#     # Crie um simulador onde o usuário deve digitar a pressão ataul de um compressor.
#     # Enquanto a pressão for menor que 100 PSI , o programa continua pedindo a nova leitura 
#     # Assim que o usuário digitar um valor maior ou igual a 100, o loop para e exibe a mensagem: "Alerta: Pressão critíca atingida!
#     # Desligando sistema"
# import time 
# pressão = int(input("Digite o valor da pressão "))
# while pressão <= 100
#        print(f"PSI atual: {pressao}°C . Gerando nova leitura...")
#        time.sleep(2)
#        print("ALERTA! Temperatura atingiu o limite. Desligando motor...")



#     #     Execício 5 
# #     Criar um menu de opções com 4 itens ex: Escolher Séries apresente sua escolha de séries das putras três.
# # qualquer opcao diferente sair do menu

while True:
    print("\n=== MENU DE SÉRIES ===")
    print("1 - Stranger Things")
    print("2 - Breaking Bad")
    print("3 - The Witcher")
    print("4 - La Casa de Papel")

    opcao = int(input("Escolha uma série: "))

    if opcao == 1:
        print("Você escolheu: Stranger Things")
    elif opcao == 2:
        print("Você escolheu: Breaking Bad")
    elif opcao == 3:
        print("Você escolheu: The Witcher")
    elif opcao == 4:
        print("Você escolheu: La Casa de Papel")
    else:
        print("Opção inválida. Saindo do menu...")
        break

