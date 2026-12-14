
from src.importacao import carregar_dados
from src.estatisticas import gerar_resumo_estatistico
from src.relatorio import gerar_relatorio
from src.consultas import (
    buscar_por_texto,
    filtrar_por_categoria,
    filtrar_por_intervalo,
    obter_top_n,
)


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


def validar_dados(dados):
    assert isinstance(dados, list), "dados deve ser uma lista"

    chaves_esperadas = {
        "Via_de_acesso",
        "UF",
        "nome_pais_correto",
        "mes",
        "ano",
        "Chegadas"
    }

    for indice, registro in enumerate(dados):
        assert isinstance(registro, dict), (
            f"Registro {indice} não é um dicionário."
        )

        assert set(registro.keys()) == chaves_esperadas, (
            f"Registro {indice} possui chaves incorretas."
        )

        assert isinstance(registro["ano"], int), (
            f"Registro {indice}: 'ano' deve ser inteiro."
        )

        assert isinstance(registro["Chegadas"], int), (
            f"Registro {indice}: 'Chegadas' deve ser inteiro."
        )


def main():
    dados = carregar_dados()

    if len(dados) == 0:
        print("\nNenhum registro encontrado - verifique o caminho do CSV.")
        return

    validar_dados(dados)

    print(f"\nIMPORTAÇÃO REALIZADA COM SUCESSO! ({len(dados)} registros carregados)")

    resumo = gerar_resumo_estatistico(dados)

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
            if not termo:
                print("\nAviso: o termo de busca não pode ficar vazio.")
                continue
            encontrados = buscar_por_texto(dados, "nome_pais_correto", termo)
            exibir_resultados(encontrados)

        elif opcao == "2":
            uf = input("Digite o nome exato da UF (ex: São Paulo): ").strip()
            if not uf:
                print("\nAviso: o nome da UF não pode ficar vazio.")
                continue
            encontrados = filtrar_por_categoria(dados, "UF", uf)
            exibir_resultados(encontrados)

        elif opcao == "3":
            via = input("Digite a via de acesso (ex: Aérea, Terrestre, Marítima): ").strip()
            if not via:
                print("\nAviso: a via de acesso não pode ficar vazia.")
                continue
            encontrados = filtrar_por_categoria(dados, "Via_de_acesso", via)
            exibir_resultados(encontrados)

        elif opcao == "4":
            try:
                minimo = int(input("Valor mínimo de chegadas (ex: 50000): ").strip())
                maximo = int(input("Valor máximo de chegadas (ex: 300000): ").strip())
                if minimo > maximo:
                    print("\nAviso: o valor mínimo não pode ser maior que o máximo.")
                    continue
                encontrados = filtrar_por_intervalo(dados, "Chegadas", minimo, maximo)
                exibir_resultados(encontrados)
            except ValueError:
                print("\nErro: digite apenas números inteiros.")

        elif opcao == "5":
            try:
                n = int(input("Quantos registros deseja listar? (ex: 5 ou 10): ").strip())
                if n < 1:
                    print("\nAviso: informe um número inteiro maior ou igual a 1.")
                    continue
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
    
