import produtos
import arquivo_csv
import os
if os.path.exists("estoque.csv"):
    estoque = arquivo_csv.carregar_estoque("estoque.csv")
else:
    estoque = []
def exibir_menu():
    print("====== PyPaper ======")
    print("Bem-vindo ao Pypaper!")
    print("O que você deseja acessar?")
    print("Digite o número equivalente ao o que você deseja acessar.")
    print("1 - Cadastrar produtos")
    print("2 - Listar produtos") 
    print("3 - Buscar produtos") 
    print("4 - Registrar entrada")
    print("5 - Registrar saída")
    print("6 - Remover produto")
    print("7 - Relatório de estoque")
    print("0 - Sair")
    # Codigo de verificação de autorizado ou cliente
    # Partes que irão precisar: cadastrar, registrar, remover, relatório
    opcao = int(input("Digite a seção que você deseja acessar: "))
    codigo = 7145
    senha = int(input("Digite a senha de acesso: "))
    verificacao(senha, opcao)
def verificacao(senha, opcao):
        if opcao in [1, 4, 5, 6, 7]:
            if senha == 7145:
                print("Acesso liberado.")
            else:
                print("Acesso negado.")
        identificador = 0
print(estoque)