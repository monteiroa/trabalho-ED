from src.importacao import carregar_dados
from src.estatisticas import gerar_resumo_estatistico
from src.relatorio import gerar_relatorio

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

# ---- Módulo 4: Estatísticas ----
    print("\nGERANDO ESTATÍSTICAS...")

    resumo = gerar_resumo_estatistico(dados)

    print("\nESTATÍSTICAS GERAIS:")
    for chave, valor in resumo["gerais"].items():
        print(f"{chave}: {valor}")

    print("\nINSIGHTS:")
    for insight in resumo["insights"]:
        print("-", insight)

    # ---- Módulo 5: Relatório ----
    print("\nGERANDO RELATÓRIO...")

    gerar_relatorio(dados, resumo)

    print("\nPROCESSAMENTO FINALIZADO!")


if __name__ == "__main__":
    main()