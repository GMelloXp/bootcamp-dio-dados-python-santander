# while True:
#     numero = int(input("Digite um número: "))

#     if numero == 10:
#         break
        
#     print(numero)

# print("Encerrando programa!")

#exibindo apenas números ímpares

for numero in range(0, 101):

    if numero % 2 == 0:
        continue #usamos o continue para "pular/não exibir" os valores que entram no if. (outra coisa, o continue pula a execução do código)

    print(numero, end=" ")
