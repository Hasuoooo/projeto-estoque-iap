import produtos
import movimentacoes
import arquivo_csv
import os

PASTA_PROJETO = os.path.dirname(os.path.abspath(__file__))
CAMINHO_CSV = os.path.join(PASTA_PROJETO, "estoque.csv")
if os.path.exists(CAMINHO_CSV):
    estoque = arquivo_csv.carregar_estoque(CAMINHO_CSV)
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
    if opcao in [1, 4, 5, 6, 7]:
        senha = int(input("Digite a senha de acesso: "))
    elif opcao == 0:
        print("Sistema encerrado.")
        senha = 0000
        identificador = 0
    else:
        senha = 0000
    verificacao(senha, opcao)
def verificacao(senha, opcao):
        if opcao in [1, 4, 5, 6, 7]:
            if senha == 7145:
                print("Acesso liberado.")
                identificador = 1
                main(opcao, identificador)
            else:
                print("Acesso negado.")
                exibir_menu()
        else:
            identificador = 0
            main(opcao, identificador)
def main(opcao, identificador):
    if identificador == 1:
        if opcao == 1:
            produtos.cadastrar_produto(estoque)
            continuar = str(input("Deseja voltar ao menu? (S/N): "))
            if continuar == "S":
                exibir_menu()
        if opcao == 4:
            movimentacoes.registrar_entrada(estoque)
            continuar = str(input("Deseja voltar ao menu? (S/N): "))
            if continuar == "S":
                exibir_menu()
        if opcao == 5:
            movimentacoes.registrar_saida(estoque)
            continuar = str(input("Deseja voltar ao menu? (S/N): "))
            if continuar == "S":
                exibir_menu()
        if opcao == 6:
             produtos.remover_produto(estoque)
             continuar = str(input("Deseja voltar ao menu? (S/N): "))
             if continuar == "S":
                    exibir_menu()
        if opcao == 7:
            movimentacoes.relatorio_estoque_baixo(estoque)
            continuar = str(input("Deseja voltar ao menu? (S/N): "))
            if continuar == "S":
                exibir_menu()
    else:
        if opcao == 2:
            produtos.listar_produtos(estoque)
            continuar = str(input("Deseja voltar ao menu? (S/N): "))
            if continuar == "S": 
                exibir_menu()
        if opcao == 3:
            pesquisa = str(input("Qual produto você deseja procurar: "))
            posicao = produtos.buscar_produto(estoque, pesquisa)
            if posicao == -1:
                print("Produto não encontrado!")
                continuar = str(input("Deseja voltar ao menu? (S/N): "))
                if continuar == "S":
                    exibir_menu()
            else:
                print("Produto encontrado!")
                print(estoque[posicao])
                continuar = str(input("Deseja voltar ao menu? (S/N): "))
                if continuar == "S":
                    exibir_menu()
exibir_menu()
arquivo_csv.salvar_estoque(estoque, CAMINHO_CSV)