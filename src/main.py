from src.importacao import carregar_dados
from src.estatisticas import gerar_resumo_estatistico
from src.relatorio import gerar_relatorio
from src.consultas import (
    buscar_por_texto,
    filtrar_por_categoria,
    filtrar_por_intervalo,
    obter_top_n,
)

from src.importacao import carregar_dados
from src.consultas import (
    buscar_por_texto,
    filtrar_por_categoria,
    filtrar_por_intervalo,
    obter_top_n,
)
from src.estatisticas import gerar_resumo_estatistico
from src.relatorio import gerar_relatorio


# Exibe os resultados de forma organizada, limitando a saída no terminal
def exibir_resultados(registros, limite=10):
    print(f"\nTotal encontrado: {len(registros)} registro(s).")
    if not registros:
        return

    for reg in registros[:limite]:
        print(
            f"- {reg['nome_pais_correto']} | {reg['UF']} | "
            f"{reg['Via_de_acesso']} | {reg['mes']}/{reg['ano']} | "
            f"Chegadas: {reg['Chegadas']}"
        )

    if len(registros) > limite:
        print(f"... exibindo os {limite} primeiros de {len(registros)} registros.")


def main():
    # ---- Módulos 1 e 2: Importação e Validação ----
    dados = carregar_dados()

    if len(dados) == 0:
        print("\nNenhum registro encontrado - verifique o caminho do CSV.")
        return

    # Validação do contrato de dados
    assert isinstance(dados, list), "dados deve ser uma lista"
    assert isinstance(dados[0], dict), "cada registro deve ser um dicionário"
    assert set(dados[0].keys()) == {
        "Via_de_acesso", "UF", "nome_pais_correto",
        "mes", "ano", "Chegadas"
    }, "chaves do dicionário divergentes"
    assert isinstance(dados[0]["ano"], int), "'ano' deve ser int"
    assert isinstance(dados[0]["Chegadas"], int), "'Chegadas' deve ser int"

    print(f"\nIMPORTAÇÃO REALIZADA COM SUCESSO! ({len(dados)} registros carregados)")

    # Calcula o resumo estatístico uma vez para agilizar as opções 6 e 7
    resumo = gerar_resumo_estatistico(dados)

    # ---- Menu Interativo ----
    while True:
        print("\n" + "=" * 55)
        print("  SISTEMA DE ANÁLISE - CHEGADAS DE ESTRANGEIROS (2025)")
        print("=" * 55)
        print("1. Buscar país por texto (Busca Linear)")
        print("2. Filtrar por UF")
        print("3. Filtrar por Via de Acesso")
        print("4. Filtrar por intervalo de chegadas")
        print("5. Exibir Top N maiores registros (Merge Sort)")
        print("6. Exibir Estatísticas Gerais e Insights (EDA)")
        print("7. Gerar Relatório completo (.TXT)")
        print("0. Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            termo = input("Digite o nome (ou parte) do país (ex: Argentina): ").strip()
            encontrados = buscar_por_texto(dados, "nome_pais_correto", termo)
            exibir_resultados(encontrados)

        elif opcao == "2":
            uf = input("Digite o nome exato da UF (ex: São Paulo): ").strip()
            encontrados = filtrar_por_categoria(dados, "UF", uf)
            exibir_resultados(encontrados)

        elif opcao == "3":
            via = input("Digite a via de acesso (ex: Aérea, Terrestre, Marítima): ").strip()
            encontrados = filtrar_por_categoria(dados, "Via_de_acesso", via)
            exibir_resultados(encontrados)

        elif opcao == "4":
            try:
                minimo = int(input("Valor mínimo de chegadas (ex: 50000): ").strip())
                maximo = int(input("Valor máximo de chegadas (ex: 300000): ").strip())
                encontrados = filtrar_por_intervalo(dados, "Chegadas", minimo, maximo)
                exibir_resultados(encontrados)
            except ValueError:
                print("\nErro: digite apenas números inteiros.")

        elif opcao == "5":
            try:
                n = int(input("Quantos registros deseja listar? (ex: 5 ou 10): ").strip())
                top_n = obter_top_n(dados, "Chegadas", n=n, maiores=True)
                print(f"\nTOP {n} MAIORES REGISTROS INDIVIDUAIS:")
                for pos, reg in enumerate(top_n, start=1):
                    print(
                        f"{pos}º - {reg['nome_pais_correto']} | {reg['UF']} | "
                        f"{reg['Via_de_acesso']} | {reg['mes']}: {reg['Chegadas']} chegadas"
                    )
            except ValueError:
                print("\nErro: digite um número inteiro válido.")

        elif opcao == "6":
            print("\nESTATÍSTICAS GERAIS:")
            for chave, valor in resumo["gerais"].items():
                print(f"- {chave}: {valor}")

            print("\nINSIGHTS:")
            for insight in resumo["insights"]:
                print("-", insight)

        elif opcao == "7":
            print("\nGERANDO RELATÓRIO...")
            gerar_relatorio(dados, resumo)

        elif opcao == "0":
            print("\nEncerrando o sistema. Até logo!")
            break

        else:
            print("\nOpção inválida. Escolha um número de 0 a 7.")


if __name__ == "__main__":
    main()