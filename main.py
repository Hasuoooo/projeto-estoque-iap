import produtos
import arquivo_csv
import os

if os.path.exists("estoque.csv"):
    estoque = arquivo_csv.carregar_estoque("estoque.csv")
else:
    estoque = []
produtos.cadastrar_produto(estoque)
def selecao_menu(opcao):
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
    def verificacao(senha):
        if opcao == 1 or opcao == 4 or opcao == 5 or opcao == 6 or opcao == 7:
            acesso = int(input("Digite o código de acesso: "))
            if acesso == 7145:
                print("Acesso liberado.")
            else:
                print("Acesso negado.")
        identificador = 0
print(estoque)