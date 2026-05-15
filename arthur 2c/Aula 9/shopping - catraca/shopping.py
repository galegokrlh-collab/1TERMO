print("Bem-Vindo ao Estacionamento do maior shopping da América Latina")
total_vagas=500
total_tag=50
vagas_comuns = total_vagas - total_tag
contadores_vagas_ocupadas = 0
contadores_vagas_tag = 0
entradas_ticket = {}
entradas_tag = {}
contador_ticket = 1
tags_ativas = {"ABC123","XYZ999","TAG777"}

tags_ativas = input("O veículo possui tag de estacionamento? (sim/não): ").lower()

if tags_ativas == "sim":
    if contadores_vagas_ocupadas < vagas_comuns:
        placa = input(f"Digite a placa do veículo: ")
        entradas_ticket[contador_ticket] = placa
        contadores_vagas_ocupadas += 1
        print(f"Ticket gerado para o veículo com placa {placa}.")
        contador_ticket += 1
        horario = input("Digite o horário de entrada: ")
        
import math

def calcular_valor(tempo_minutos, cliente_tag=False):

    # Até 15 minutos = grátis
    if tempo_minutos <= 15:
        valor = 0

    # Até 3 horas = R$15
    elif tempo_minutos <= 180:
        valor = 15

    # Acima de 3 horas
    else:
        horas_extras = math.ceil((tempo_minutos - 180) / 60)
        valor = 15 + (horas_extras * 3)

    # Desconto para TAG
    if cliente_tag:
        valor = valor * 0.90

    return round(valor, 2)


tempo = int(input("Digite o tempo em minutos: "))

tag = input("Cliente possui TAG? (s/n): ").lower()

cliente_tag = tag == "s"

valor_final = calcular_valor(tempo, cliente_tag)

print(f"Valor a pagar: R$ {valor_final}") 
print("Desculpe, não há vagas comuns disponíveis.")    
if tags_ativas == "não":
    if contadores_vagas_tag < total_tag:
        placa = input(f"Digite a placa do veículo: ")
        entradas_tag[contador_ticket] = placa
        contadores_vagas_tag += 1
        print(f"Vaga reservada para o veículo com placa {placa}.")
        contador_ticket += 1
        horario = input("Digite o horário de entrada: ")
    else:
        print("Desculpe, não há vagas com tag disponíveis.")
