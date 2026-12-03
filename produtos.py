#codigo, nome, categoria, preco, quantidade, estoque_minimo
#0 1 2 3 4 5

# Posicao de cada dado dentro do vetor do produto
COD = 0
NOME = 1
CATEGORIA = 2
PRECO = 3
QTD = 4
MINIMO = 5

categorias=["material_escolar","escritorio","papeis","informatica","canetas"]

#funcoes

def cadastrar_produto(estoque):
    print("--- CADASTRAR PRODUTO ---")

#em qnt ja tiver no estoque
    codigo = input("Codigo: ")
    repetido = True
    while repetido == True:
        repetido = False
        for produto in estoque:
            if produto[0] == codigo:
                repetido = True
        if repetido == True:
            print("Codigo ja cadastrado!")
            codigo = input("Codigo: ")

    nome = input("Nome: ")

#repete enquanto nao for uma das categorias da lista

    print("Categorias:", categorias)
    categoria = input("Categoria: ")
    while categoria not in categorias:
        print("Categoria invalida!")
        categoria = input("Categoria: ")

    preco = float(input("Preco: "))
    quantidade = int(input("Quantidade inicial: "))
    minimo = int(input("Estoque minimo: "))

    produto = [codigo, nome, categoria, preco, quantidade, minimo]
    estoque.append(produto)
    print("Produto cadastrado!")

#listar produtos

def listar_produtos(estoque):

    print("--- ESTOQUE ---")

    if len(estoque) == 0:
        print("Nenhum produto cadastrado.")
    else:
        print("Codigo | Nome | Categoria | Preco | Qtd | Minimo")
        for produto in estoque:
            print(produto[0], "|", produto[1], "|", produto[2], "|", produto[3], "|", produto[4], "|", produto[5])


#buscar produtos

def buscar_produto(estoque, termo):
    # devolve a posicao do produto na lista, ou -1 se nao achar
    for i in range(len(estoque)):
        if estoque[i][0] == termo or termo in estoque[i][1]:
            return i
    return -1

def remover_produto(estoque):
    print("--- REMOVER PRODUTO ---")
    codigo = input("Cadigo do produto: ")
    posicao = buscar_produto(estoque, codigo)

    if posicao == -1:
        print("Produto nao encontrado!")
    else:
        print("Produto:", estoque[posicao][1])
        resposta = input("Tem certeza que deseja remover? (s/n): ")
        if resposta == "s":
            del estoque[posicao]
            print("Produto removido!")
        else:
            print("Remocao cancelada.")
