# # # # Lista de temperatura lidas pelo sensor de minuto
# # # leituras = [  70, 75 , 82 , 98 , 110 , 85 , 80]
# # # baixos = [ 50, 55, 52, 30, 20, 15, 10]

# # # for temp in leituras:
# # #     if temp > 100:
# # #         print(f"CRÍTICO:{temp}°C detectado! Acionando parada de Emergência")
# # #         break # O loop para aqui e  NÂO lê os próximos valores (85 e 80)
# # #         print(f"Temperatura está em {temp}°C. Operação normal.")
# # #     for temp1 in baixos: 
# # #        if temp < 50:
# # #         print(f"CRÍTICO: {temp}°C detectado! Acionando parada de emergncia .")
# # #         break
# # #     else:
# # #         print (f"CRÍTICO: {temp}°C . OPeração com valores baixo.")
# # #         print("Checar sistema. Aguardando manutenção.")
# # #         materiais = ["metal", "metal", "plastico", "metal", "vidro", "metal"]
# # #         for peca in materiais :
# # #                   if peca != "metal":
# # #                       print(f"Aviso: Peça de {peca} detectada. Desviando para desxarte...")
# # #                       continue # Pula o restante do código abaixo e vai para a próxima peca
# # #                   #Este código só roda sse a peca for de metal
# # #                   print(f"Processando peça de {peca}. Furando e polindo...")
# # #                   print("Fim do lote de produção")
# # #        # Exemplo 2
    
# # # for temp in leituras:
# # #     if temp >100:
# # #        print(f"CRÌTICO: {temp}°C detectado! Acionando parada de emêrgencia.")
# # #        break # O loop para aqui e NÂO lê os próximos valores( 85 e 80)

# # # # Exercício 1
# # # # Tente criar um código que conte de 1 a 10 , mas use o continue para não imprimir, o número 5 ( Simulando falha de sensor especifíca no item 5)
# # # from time import sleep
# # # for i in range(1, 11):  # de 1 até 10
# # #     if i == 5:
# # #         print(f"Falha no sensor {i}")
# # #         continue  # pula o número 5 (falha do sensor)
# # #     sleep(2.5)
# # #     print(f"Leitura do sensor: {i}")
# \
# # # # Execício 2 
# # # # Simule um semáforo com parada para cada cor . Determine um tempo que quando mudar para tal cor ele represente uma pausa

# # # from time import sleep 
# # # while True:

# # #     print("vermelo - pare ")
# # #     sleep(3)

# # #     print ("Amarelo - espere ")
# # #     sleep(2)

# # #     print("Verde- aberto")
# # #     sleep(3)



# # # import time

# # # while True:
# # #     print("🔴 Vermelho - Freia ai parceiro")
# # #     time.sleep(5)  # pausa de 5 segundos

# # #     print("🟡 Amarelo - Espera jhow")
# # #     time.sleep(2)  # pausa de 2 segundos

# # #     print("🟢 Verde - Liberado Patrão")
# # #     time.sleep(4)  # pausa de 4 segundos


# # # Exercício 3 - Soma de cargas de Energias (for)
# # # # Uma fábrica tem 5 máquina . peça ao usuário (via input dentro do loop) o consumo kwh de uma das 5 máquina . 
# # # # Ao final do loop. o programa deve exibir o consumo total da fábrica
# # # total = 0
# # # consumo = float(input(f"89 {total} (78):"))
# # # total += consumo
# # # print(f"Consumo total da fábrica: {total} kWh")


# # # Execício 4 
# # # Indentificador de peças defeituosas (for+if)
# # # percorra uma lista de medidas de peças:
 
# # medidas= [50.1 , 49.8, 52.0, 50.0, 48.5]
# # for pecas in medidas:
# #     if pecas > 50:
# #         print(f"Peça {pecas} Aprovada...)")
# # else:
# #     print(f"Peça{pecas} Rejeitada ")



# # # # Execício 5 Uma balança industrial estpa pesando um lote de 6 sacos de insumos . O peso ideal de cada saco é 50kg , mas o sistema aceita variações

# # # sacos = [49.5, 50.0, 51.2, 48.9, 50.5, 47.8]
# # # for peso in sacos:
# # #     if 49.0 <= peso <= 51.0:
# # #         print(f"Saco com peso {peso}kg: Aceitável")
# # #     else:
# # #         print(f"Saco com peso{peso}kg: Rejeitado - Fora do limite aceitável")

# # # # O Desafio: Gestão de Ciclo Térmico
# # # Você deve criar um programa que monitore a temperatura de uma estufa que processa um lote de 5 peças.
# # # Regras do Sistema:
# # # O programa deve rodar em um loop até que 5 peças válidas sejam processadas.
# # # Para cada peça, peça ao usuário a temperatura atual (input).
# # # Filtro de Erro (continue): Se o usuário digitar uma temperatura negativa, exiba "Erro de leitura no sensor" e use o continue para pedir a temperatura novamente (essa leitura não conta como peça processada).
# # # Parada de Emergência (break): Se a temperatura for maior que 150°C, o sistema deve exibir "ALERTA CRÍTICO: Risco de Explosão!", interromper o loop imediatamente e encerrar o programa.

# # processadas = 0

# # while processadas < 5:
# #     temp = float(input("Digite a temperatura: "))

# #     if temp < 0:
# #         print("Erro de leitura no sensor")
# #         continue

# #     elif temp > 150:
# #         print("ALERTA CRÍTICO: Risco de Explosão!")
# #         break

# #     else:
# #         print(f"Temperatura válida: {temp}°C")
# #         processadas += 1

# # print("Sistema encerrado.")



# #  Exercício 7: Sistema Inteligente de Manutenção
# # # Crie um programa que receba dois dados: a pressão atual (float) e as horas de uso acumuladas (int) de uma turbina.
# # # O programa deve classificar o estado da máquina seguindo esta hierarquia:
# # # Crítico (Prioridade 1): Se a pressão for maior que 100 OU as horas de uso forem maiores que 10.000.
# # # Mensagem: "PARADA IMEDIATA: Risco de falha catastrófica."
# # # Alerta (Prioridade 2): Se a pressão estiver entre 80 e 100 (inclusive).
# # # Mensagem: "MANUTENÇÃO AGENDADA: Pressão acima do ideal."
# # # Monitoramento (Prioridade 3): Se as horas de uso forem entre 8.000 e 10.000.
# # # Mensagem: "AVISO: Máquina aproximando-se da revisão de 10k horas."
# # # Normal: Para qualquer outro caso que não se encaixe nos acima.
# # # Mensagem: "SISTEMA OPERAL: Todos os parâmetros dentro da normalidade."




