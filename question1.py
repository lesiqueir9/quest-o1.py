# Mensagem de boas-vindas com seu nome completo
print("Olá! Meu nome é Letícia Siqueira.")

# Menu de opções em um loop para o usuário escolher até decidir sair
while True:
print("\nMenu de opções:")
print("1 - Opção 1")
print("2 - Opção 2")
print("3 - Encerrar")

opcao = input("Escolha uma opção: ")

if opcao == '1':
print("Você escolheu a Opção 1.")
elif opcao == '2':
print("Você escolheu a Opção 2.")
elif opcao == '3':
print("Encerrando o programa. Até logo!")
break
else:
print("Opção inválida. Por favor, tente novamente.")
