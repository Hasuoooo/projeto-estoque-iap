from produtos import COD, NOME, PRECO, QTD, MINIMO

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