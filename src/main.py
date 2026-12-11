from src.importacao import carregar_dados


def main():
    dados = carregar_dados()

    print("IMPORTAÇÃO REALIZADA COM SUCESSO!")
    print("Total de registros:", len(dados))

    if len(dados) == 0:
        print("\nNenhum registro encontrado — verifique o caminho do CSV.")
        return

    # ---- Validação do contrato dos Módulos 1 e 2 ----
    assert isinstance(dados, list), "dados deve ser uma lista"
    assert isinstance(dados[0], dict), "cada registro deve ser um dicionário"
    assert set(dados[0].keys()) == {
        "Via_de_acesso", "UF", "nome_pais_correto",
        "mes", "ano", "Chegadas"
    }, "chaves do dicionário divergentes"
    assert isinstance(dados[0]["ano"], int), "'ano' deve ser int"
    assert isinstance(dados[0]["Chegadas"], int), "'Chegadas' deve ser int"

    print("\nPrimeiro registro:")
    print(dados[0])

    print("\nTipo de armazenamento:", type(dados))
    print("Tipo de cada registro:", type(dados[0]))
    print("\nMódulos 1 e 2 validados com sucesso.")


if __name__ == "__main__":
    main()