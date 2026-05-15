# Sistemas de elevador de prédio
# O prédio , possui 10 andares , sendo um térreo ou  andar. o Elevador pode se mover
# para cima ou para baixo , e tem a capacididade de tranportar até 5 pessoas.
# O elevador começa a andar 0 e pode ser chamado por qualquer pessoa em qualquer andar.
# O elevador deve se mover para o andar onde a pessoa chamou e depois se mover para o andar destino da pessoa.
# O elevador deve exibir mensagens do andar atual o número de pessoas dentro do elevador e as ações realizadas(subindo, desecendo e parando)
# O programa deve continuar rodando até que o usuário decida encerrar.




import time

class Elevador:

    def __init__(self):
        self.andar = 0

    def subir(self):
        self.andar += 1
        print("Subindo para o andar", self.andar)

    def descer(self):
        self.andar -= 1
        print("Descendo para o andar", self.andar)

elevador = Elevador()

while True:
    
    pessoas = int(input("Quantidade de pessoas: "))

    if pessoas > 5:
        print("Capacidade máxima excedida. O elevador pode transportar até 5 pessoas.")
        continue
    else:
        print ("Elevador pronto para transportar", pessoas, "pessoas.")
    
    andar_chamado = int(input(f"O elevador está no andar {elevador.andar}. Digite o andar onde deseja chamar o elevador (0-10): "))
   
    destino = int(input("Digite o andar: "))


    while elevador.andar < destino:
        elevador.subir()
        time.sleep(1)

    while elevador.andar > destino:
        elevador.descer()
        time.sleep(1)

    print("Elevador chegou!")