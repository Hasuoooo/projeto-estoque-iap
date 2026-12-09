import produtos
import csv
estoque = [
    ["001", "Lápis", "material_escolar", 2.50, 20, 5],
    ["002", "Caderno", "material_escolar", 2.50, 20, 5],
]


while True:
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
        if opcao == 0:
            break
with open("estoque.csv", "a", newline=""):
    escritor = csv.writer