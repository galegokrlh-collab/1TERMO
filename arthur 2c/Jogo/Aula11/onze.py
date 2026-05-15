#Explicação de def: A palavra reservada def é usada para definir uma função em Python. Uma função é um bloco de código reutilizável que realiza uma tarefa específica. 
#return: a palvra chave "return" é usada para finalizar a execução de uma função e retornar um valor para o local onde a função foi chamada.

#def nome_da_funcao(parametro1, parametro2):
 #   corpo da função (código que sera executado 
  #  = parametro1 + parametro2
   # return resultado)


def saudacao(nome):
    return f"Olá, {nome}!"

def nome():
    nome = input("Digite seu nome: ")
    return nome
print(f"Olá, {nome()}!")

def valores():
    print("digite três valores")
    a = int(input("Valor 1: "))
    b = int(input("Valor 2: "))
    c = int(input("Valor 3: "))
    return a, b, c     
print(f"O maior valor é: {max(valores())}")

#Reutilizando funções 
#nome()
#valores()

# Conceitos Chave
# Def: Indica o inicio da definição de uma função.
# Nome: Indentidica a função para você chamá-la depois.
# Parametros: Dados que a função recebe (Opcional)
# return : Envia o resultado de volta para quem chamou a função (Opcional)
def calcular_dobro(numero):
    return numero * 2
# COMO USAR: resultado = calcular_dobro(5)
print(calcular_dobro(5))
3
88999
