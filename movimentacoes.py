from produtos import COD, NOME, PRECO, QTD, MINIMO

categorias=["material_escolar","escritorio","papeis","informatica","canetas"]


def registrar_entrada(estoque):
    print("--- ENTRADA DE MERCADORIA ---")
    codigo = input("Codigo: ")

    for produto in estoque:
        if produto[COD] == codigo:
            texto = input("Quantidade recebida: ")
            if not texto.isdecimal() or int(texto) == 0:
                print("Quantidade invalida!")
                return
            produto[QTD] += int(texto)
            print("Novo saldo de", produto[NOME], ":", produto[QTD])
            return

    print("Produto nao encontrado!")



def registrar_saida(estoque):
    print("--- SAIDA DE MERCADORIA ---")
    codigo = input("Codigo: ")

    for produto in estoque:
        if produto[COD] == codigo:
            texto = input("Quantidade vendida/retirada: ")
            if not texto.isdecimal() or int(texto) == 0:
                print("Quantidade invalida!")
                return
            if int(texto) > produto[QTD]:
                print("Estoque insuficiente! Disponivel:", produto[QTD])
                return
            produto[QTD] -= int(texto)
            print("Novo saldo de", produto[NOME], ":", produto[QTD])
            return

    print("Produto nao encontrado!")


    
def relatorio_estoque_baixo(estoque):
    print("--- RELATORIO DE ESTOQUE ---")
    total_itens = 0
    valor_total = 0
    baixos = 0

    print("Produtos com estoque baixo:")
    for produto in estoque:
        total_itens += produto[QTD]
        valor_total += produto[PRECO] * produto[QTD]

        if produto[QTD] <= produto[MINIMO]:
            print(produto[COD], "|", produto[NOME], "| Qtd:", produto[QTD], "| Minimo:", produto[MINIMO])
            baixos += 1

    if baixos == 0:
        print("Nenhum.")

    print("Total de unidades:", total_itens)
    print(f"Valor total em estoque: R$ {valor_total:.2f}")