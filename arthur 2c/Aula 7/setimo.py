# # # # # # # # Revisão Somativa - Aula 7
# # # # # # # # print("Revisão Somativa - Aula 7")

# # # # # # # # Foco: print, input, operações matemáticas e f-strings
# # # # # # # 1. Registro de Veículo: Peça o modelo do veículo e a placa.
# # # # # # # ○ Exiba: "Veículo [Modelo] de placa [Placa] registrado no sistema. Boa viagem!"
# # # # # # print("Registro de Veículo")
# # # # # # # modelo_veiculo = input("Informe é o modelo do veículo?")
# # # # # # # placa_veiculo = input("Informe é a placa do veículo?")
# # # # # # # print(f"Veículo {modelo_veiculo} de placa {placa_veiculo} registrado no sistema. Boa viagem!")

# # # # # # 2. Cálculo de Autonomia: Peça a capacidade do tanque de combustível (em litros) e o consumo médio do caminhão (km/l).
# # # # # # ○ Calcule e exiba a distância total que o veículo pode percorrer com o tanque cheio.
# # # # # print("Cálculo de Autonomia")
# # # # # capacidade_tanque = float(input("Digite a capacidade do tanque em litros"))
# # # # consumo_medio = float(input("Digite o consumo do caminhão em km/l"))
# # # # distância_total = capacidade_tanque * consumo_medio
# # # # print(f"Capacidade{capacidade_tanque}do tanque e sua distancia {consumo_medio} em media KM/L e o total{distância_total}")0

# # # # # # 3. Conversor de Moeda (Frete Internacional): O sistema lê o valor de um frete em Dólar (USD).
# # # # # ○ Converta para Real (BRL) considerando a taxa de $1,00~USD  approx 5,00~BRL$ e exiba com duas casas decimais.
# # # # print("Conversor de Moeda (Frete Internacional)")
# # # # valor_frete = float(input("Valor de frete em Dolar"))
# # # # conversao_real = float(input("Valor da taxa em reais "))
# # # # total_conversao = valor_frete * conversao_real
# # # # print(f"O valor do frete foi {valor_frete} e a taxa aplicada foi de {conversao_real} e o total do frete {total_conversao:.2f}") # :.2f para exibir com duas casas decimais
# # # # print("O valor do frete foi",valor_frete,"E a taxa aplicada foi de",conversao_real,"e o total do frete",round(total_conversao,2))

# # # # 4. Média de Entrega: Peça o tempo de entrega (em horas) de 3 rotas diferentes realizadas por um motorista.Exiba a média aritmética simples do tempo dessas entregas.
# # # # print("Média de Entregas")
# # # rota1 = int(input("digite a primeira rota em horas"))
# # # # rota2 = int(input("digite a segunda rota em horas"))
# # # rota3 = int(input("digite a terceira rota em horas"))
# # # medio_rota = (rota1 + rota2+ rota3) /3
# # # print(f"A média de entregas das rtas realizadas foi de... {media_rota:.2f}")

# # # 5. Monitor de Carga: Peça o peso atual de um caminhão em toneladas.
# # # ○ Abaixo de 10t: "Carga Leve".
# # # ○ Entre 10t e 25t: "Carga padrão".
# # # ○ Acima de 25t: "ALERTA: Excesso de Peso!".
# # # print("Monitor sw carga - Peso em toneladas")
# # # peso_caminhao = float(input("Informe o peso do caminhão em Tonelada"))
# # # if peso_caminhao <= 10:
# # #     print("Carga Leve")
# # # if peso_caminhao <= 25:
# # #     print("Carga Padrão")
# # # elif peso_caminhao <= 25:
# # #     print("ALERTA: Excesso de Peso!")
# # # # else:
# # # #     print("Digite outro valor ----")
# # # # # else
# # # # # print("ALERTA: Excesso de Peso!")]

# # # # 6. Classificador de Destino: O usuário insere o código da carga. Se começar com "N", exiba "Região Norte". Se começar com "S", "Região Sul". Para qualquer outro, "Região Internacional".
# # # print("Classificador de Destino - Código de Cargas")
# # # print("Código de Cargas = N - Norte S - Sul e Outros Internacional")
# # # codigo_carga = input("Inserir o código da Carga em N ou S ou O").upper()
# # # if codigo_carga == "N":
# # #     print("Região Norte")
# # # elif  codigo_carga == "S":
# # #     print("Região Sul")
# # # else:
# # #     print("Região Internacional")

# # #     #  7. Liberação de Saída: O caminhão só pode sair se o checklist == "concluído" E o motorista_identificado == "sim". Peça esses dois inputs e informe se o veículo está autorizado a iniciar a rota.
# # # print("Liberação de Saída - Checklist e Motorista ")
# # # checklist = input("O Checklist foi realizado(concluído ou Não Concluído)")
# # # motorista = input("O motorista foi indentificado (Sim ou Não)")
# # # # and = verdadeiros verdadeiro
# # # # or = verdadeiro falso
# # # if checklist == "Concluído" and motorista == "SIM":
# # #     print("Iniciar Rota - Boa viagem!")
# # # else: 
# # #     # print("Voltar e realizar o Checklist :(")



# # # # # 8. Cálculo de Atrasos: Peça o total de entregas agendadas e o total de entregas realizadas com atraso.
# # # # # ○ Se o índice de atraso for maior que 10% do total, exiba "Necessário Otimizar Rotas", caso contrário, "Logística Eficiente".

# # # # print("Cálculo de atrasos ")
# # # # entregas_agendadas = float(input("Quantidades de entregas agendadas"))
# # # # entregas_atrasos = float(input("Quantidades de entregas atraso0"))
# # # # total = entregas_atrasos / entregas_agendadas
# # # # if total > 0.1:
# # # #     print("Necessário Otimizar Rotas")
# # # # else:
# # # #     print("Logística Eficiente")

# # # # 9. Validação de Calibragem: Um pneu de carga deve ter pressão entre 100 PSI e 110 PSI. Peça a medida e diga se está dentro do padrão, acima ou abaixo do recomendado.
# # # print("Validação de Calibragem - Pressão dos Pneus")
# # # carga_pressao = float(input("Digite a medida da pressão em PSI dos pneus"))
# # # if carga_pressao <=100:
# # # #     print("Abaixo de recomendado")
# # # # elif carga_pressao >=110:
# # # #     print("Acima do Recomendado")
# # # # else:
# # # #     print("Dentro do padrão recomendado")
    

# # # Foco: for e while
# # # # 10.Contagem de Embarque: Use um for para fazer uma contagem regressiva de 5 até 1 para o fechamento do portão de embarque e finalize com "Portão Trancado!".
# # # import time
# # # print("Contagem de embarque ")
# # # for embarque in range(5,0,-1):
# # #     time.sleep(1)
# # #     print(f"Embarque em :) {embarque}")

# # # # 11. Somatório de Fretes (Acumulador): Use um while para pedir o valor do frete de vários pedidos.O loop para quando o usuário digitar 0. No fim, mostre o faturamento total
# # # # acumulado.
# # # print("Somatório de Frete (Acumulador)")
# # # faturamento= 0
# # # frete= 1

# # # while True != 0:
# # # #     frete = float(input("Valor do frete ou 0 para Encerrar"))
# # # #     faturamento += frete
# # #     # print(f"Faturamento total foi de {faturamento}"

# # # print("Somatóriaw de frete (Acumulador) 2.0 ")
# # # faturamento= 0
# # # while True: 
# # #     valor = float(input("Valor do frete ou 0 para finalizar"))
# # #     if valor == 0:
# # #         break 
# # #     faturamento += valor 
# # #     print(f"Faturamento total{faturamento} em Reais")

# # # 12.Monitoramento de Frota: Use um for para pedir a quilometragem de 5 veículos diferentes.
# # # ○ Ao final, mostre qual foi a maior quilometragem registrada.
# # # print("Monitoramento de Frota - Quilometragem")
# # # maior_km = 0
# # # for i in range(1,6):
# # #     km = float(input(f"Digite a quilometragem do veículo {i}"))
# # #     if km > maior_km:
# # #         maior_km = km
# # # print(f"A maior quilometragem registrada foi de {maior_km} km")


# # # var = 0
# # # print("Monitoramento de Frota - Km - Versão 2.0")
# # # veiculo1 = int(input("Informe a KM do veiculo 1"))
# # # for km in range(2,6):
# # #     veiculos = float(input(f"Informe a KM do veiculo{km}registrada"))
# # #     if veiculos > var:
# # #         var = var + veiculos
# # #         print(f"A maior KM foi de {var}")
    
# # # 13.Sistema de Rastreio: Crie um while que peça o código de acesso do rastreador ("track99").Enquanto o usuário errar, diga "Acesso Negado". Ele tem 3 tentativas. Se esgotar, exiba "Rastreamento Bloqueado".
# # acesso_negado = 0 
# # while acesso_negado != 3:
# #     codigo = input("Digite um código de acesso do rastreador")
# #     if codigo != "track99": 
# #         acesso_negado = acesso_negado
# #         print("Acesso Negado")
# #         print("Rastreamento Bloqueado!")
# #     elif codigo:
# #         print ("Acesso liberado")
# #         break


#     14 -


#     print("Gerenciador de Combustível")
#     tanque = 500
#     while True:
#         print("1- Abastecer")
#         print("2- Retirar")
#         print("3- sair")
#         opcao= input("Escolha uma opção")
#         if opcao == "1":
#             valor = float(input("Quantidade a abastecer"))
#             tanque += valor
#             print(F"Tanque atual:{tanque}")
#         elif opcao == "2": 
#             valor = float(input("Quantidade a retirar"))
#             if valor > tanque: 
#                 print("Quantidade índisponivel")
#             else:
#                 tanque -= valor
#                 print(f"Tanque atual {tanque}")
#         elif opcao =="3":
#             print("Encerrado o Sistema")
#             break 
#         else:
#             print("Opção invalida")
#             if tanque < 50:
#                 print("Reserva critica")

            
# 15 - 
# print("Relatório de inspeção de Pneus")
# contagem = 0 
# total = 5
# for pneu in range (1,6):
#     medida = float(input(f"Medida do Sulco do pneu {pneu} em mm0"))
#     if medida >= 1.6:
#         contagem = contagem + 1
#         print("Pneu aprovado e adicionado a contagem")
#     else:
#         print("Pneu fora das medidas regulares não foi adicionado a contagem")
#         pass
#     porcentagem = (contagem/ total) * 100
#     print(f"Tiveram {contagem} pneus aprovados hoje com uma taxa de {porcentagem} % de conformidade")


print("Relatório de inspeção de Pneus")

contagem = 0 
total = 5

for pneu in range(1, 6):
     medida = float(input(f"Medida do sulco do pneu {pneu} (em mm): "))

if medida >= 1.6:
        contagem += 1
        print("✅ Pneu aprovado")
else:
        print("❌ Pneu reprovado")

# cálculo final (fora do loop, mais correto)
porcentagem = (contagem / total) * 100

print("\n--- Resultado Final ---")
print(f"Pneus aprovados: {contagem} de {total}")
print(f"Taxa de conformidade: {porcentagem:.1f}%")


