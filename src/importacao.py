import os


def carregar_dados():
    """
    Lê o arquivo 'chegadas_2025.csv' sem bibliotecas de parsing.

    Retorna uma lista de dicionários, um por linha válida do CSV.
    Linhas vazias, o cabeçalho e linhas malformadas são descartados.
    """

    # ---------------------------------------------------------
    # 1. Localizar o CSV de forma independente do diretório atual
    # ---------------------------------------------------------
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    caminho = os.path.join(
        diretorio_atual, "..", "dados", "original", "chegadas_2025.csv"
    )

    dados = []

    # ---------------------------------------------------------
    # 2. Abrir o arquivo com encoding latin-1
    # ---------------------------------------------------------
    with open(caminho, "r", encoding="latin-1") as arquivo:
        primeira_linha = True

        for linha_bruta in arquivo:
            # Remove quebras de linha (\n e \r\n)
            linha_bruta = linha_bruta.rstrip("\n").rstrip("\r")

            # Pula linhas vazias
            if linha_bruta == "":
                continue

            # Descarta o cabeçalho (só na primeira linha)
            if primeira_linha:
                primeira_linha = False
                continue

            # Separa os campos pelo ponto e vírgula
            campos = linha_bruta.split(";")

            # Valida a quantidade de campos
            if len(campos) != 6:
                continue

            # Monta o dicionário com proteção contra linhas malformadas
            try:
                registro = {
                    "Via_de_acesso":     campos[0].strip(),
                    "UF":                campos[1].strip(),
                    "nome_pais_correto": campos[2].strip(),
                    "mes":               campos[3].strip(),
                    "ano":               int(campos[4]),
                    "Chegadas":          int(campos[5])
                }
                dados.append(registro)
            except (ValueError, IndexError):
                # Linha malformada — ignora e segue
                continue

    return dados