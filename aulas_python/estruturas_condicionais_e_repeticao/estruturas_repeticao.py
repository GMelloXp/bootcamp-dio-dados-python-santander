
#Comando for -> é usado para percorrer um objeto iterável. Bom para ser usado quando sabemos o número de vezes que ele será executado.
#ou seja, quando sabemos quantas vezes ele ira repetir a iteração

#Exemplo utilizando um iteravel

# texto = input("Digite um texto qualquer: ")
# vogais = 'AEIOU'
# for letra in texto:
#     if letra.upper() in vogais:
#         print(f"Vogal: {letra}") 

# print()

#Exemplo utilizando a função built-in range

# for numero in range(0, 51, 5): #range(inicio, final -1, passo) -> (o número que irá iniciar a contagem, o número final da contagem, sendo que o número que passamos aqui é sempre 1 a mais do número que queremos encerrar a iteração, de quanto em quanto o programa vai caminhar, nesse caso vai ser de 5 em 5)
#     print(numero)

#comando while -> faz sentido usar quando não sabemos quantas vezes nosso bloco de código será executado

opcao = 0

while opcao != 3:
    opcao = int(input("[1] Sacar \n[2] Extrato \n[3] Sair \n: "))

    if opcao == 1:
        print('Executando saque...')
    elif opcao == 2:
        print('Apresentando extrato...')

print("Programa encerrado!")