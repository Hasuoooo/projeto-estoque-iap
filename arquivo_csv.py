import csv

def salvar_estoque(estoque, caminho_arquivo):
    with open(caminho_arquivo, "w", newline="") as arq:
        escritor = csv.writer(arq)
        for produto in estoque:
            escritor.writerow(produto)
def carregar_estoque(caminho_arquivo):
    estoque = []
    with open(caminho_arquivo, "r", newline="") as arq:
        leitor = csv.reader(arq)
        for linha in leitor:
            linha[3] = float(linha[3])
            linha[4] = int(linha[4])
            linha[5] = int(linha[5])
            estoque.append(linha)
    return estoque
