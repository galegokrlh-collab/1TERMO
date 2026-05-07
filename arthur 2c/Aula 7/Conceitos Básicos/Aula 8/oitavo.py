# # # # Clean Code - Aula 8
# # # # Para que usar?
# # # # Como usar?
# # # print("Clean Code - Aula 8")
# # # aula = 8
# # # print(f"Estamos na aula {aula} de Clean Code")

# # # # Manipulação de arquivos e Texto
# # # manipulacao_arquivos = "Manipulação de arquivos e Texto"

# # # print(manipulacao_arquivos.upper()) #Maiúscula
# # # print(manipulacao_arquivos.lower()) #Minúscula
# # # print(manipulacao_arquivos.strip()) #Remove espaços em brancos
# # # print(manipulacao_arquivos.split()) #Divide o string em uma lista de palavras
# # # print(manipulacao_arquivos.replace("Phyton", "Java")) # substitui Phyton por Java
# # # print(manipulacao_arquivos.replace(" ", "_")) # Substitui o espaço por _
# # # print(manipulacao_arquivos.count("a")) #Conta quantas vezes a letra  "a" aparece na string
# # # print(manipulacao_arquivos.count("Phyton")) #Conta quantas vezes a palavra "Phyton" aparece na string
# # # print(manipulacao_arquivos.upper().count("PYTHON")) # Conta quantas vezes a letra "PYTHON" aparece na string e converte para maiúsculas
# # # print(manipulacao_arquivos.strip().count("python")) # Conta quantas vezes a letra "python" aparece na string, removendo os espaços em branco
# # # print(manipulacao_arquivos.find("Python")) # Retorna a posição da primeira ocorrência da palavra "Python" na string
# # # print(manipulacao_arquivos.title()) # Converte a primeira letra de cada palavra para maiúscula
# # # print(manipulacao_arquivos.capitalize()) # Converte a primeira letra da string para maiúscula e o restante para minúscula
# # # print(manipulacao_arquivos.swapcase()) # Converte as letras maiúsculas para minúsculas e vice-versa
# # # print(manipulacao_arquivos.center(50, "*")) # Centraliza a string e preenche com "*" até atingir 50 caracteres
# # # print(manipulacao_arquivos.startswith("    Manipulação")) # Verifica se a string começa com "    Manipulação"

# # # #Exercício 1:
# # # #Crie um algoritimo onde peça para inserir uma frase e deixa-a 
# # # #formatada com maiscula e acrescente uma contagem de cada frase

# # # frase_usuario = input("Inserir frase :) ")
# # # print(frase_usuario.upper()) 
# # # print(frase_usuario.count(""))

# # # # Manipulacao de Arquivos
# # with open ("arquivo.txt", "w") as exemplo:
# #     exemplo.write("Exemplo de Clean Code - Aula 8\n")
# #     exemplo.write("Continuando a escever no arquivo\n")

# # # # w = write - Escreve no arquivo, se o arquivo já existir, ele irá sobrescrever o conteúdo.

# # with open ("arquivo.py", "w") as phyton:
# #     phyton.write('print("Exemplo de arquivo Phyton)') 


#     #Lendo um Arquivo
# # with open ("arquivo.txt", "r") as exemplo:
# #         conteudo = exemplo.read()
# #         print(conteudo)

# #Manipulação Sistema Operacional
# import os #Biblioteca para manipulação de arquivos e diretórios

# #Criando um diretório
# #os.mkdir("Teste")



# #Renomear pastas
# # os.rename("Teste", "Aulas")

# #Exluir pasta
# #os.rmdir("Aulas")

# #Criar arquivos
# os.mknod("Teste.txt")
# os.touch("aula.txt")

# #Listagem de diretórios
# print(os.listdir())#LIsta os arquivos de pasta do diretório atual
# print(os.listdir(".."))#LIsta os arquivos de pasta do diretório pai
# print(os.listdir("C:\\"))#LIsta os arquivos de pasta do diretório 
# # raiz do C
 
#  #EXercico 2: 
#  #Crie um algoritimo para criação de um arquivo que ira desligar o computador.

 
#with open ("desligar.bat", "w") as desligar:
#    desligar.write('shutdown /s /t 10 /c   "Sextou! Pode descansar"' )

#Execicio 3:
#Crie um algoritimo para cancelar o desligamento do computador

# with open ("cancelar.bat", "w") as cancelar:
#       cancelar.write('shutdown /a   "Sextou! Pode descansar"' )

#Exercicio 4:
#Crie um algoritimo para lisyar os arquivos do diretorio atual do diretório pai
 #diretório atual: print(os.listdir()) 
#diretório pai: print(os.listdir(".."))

#Exercicio 5:
#Crie um algoritmo para criar um diretorio, renomeá-lo e depois exclui-lo

# os.mkdir("Bruno / Jilio Castrin")