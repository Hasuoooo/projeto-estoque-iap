print("====== PyPaper ======")
print("Bem-vindo ao Pypaper!")
print("O que você deseja acessar?")
print("Digite o número equivalente ao o que você deseja acessar.")
print("1 - Cadastrar produtos" 
      "2 - Listar produtos" 
      "3 - Buscar produtos" 
      "4 - Registrar entrada"
      "5 - Registrar saída"
      "6 - Remover produto"
      "7 - Relatório de estoque"
      "0 - Sair")
opcao = int(input("Escolha uma opção: "))
identificador = 0

cliente = 1234
proprietario = 5678

senha = int(input("digite sua senha: "))

if senha == 1234:
    print("Você é cliente")
    identificador = 1
else:
    print("Voce é proprietario")
    identificador = 2

if opcao == 1:
    if identificador != 2:
        print("Você não tem autorização para entrar.")
    else:
        print("Acesso garantido.")