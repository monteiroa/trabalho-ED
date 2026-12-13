
import os

def formatar_numero(valor):
    if isinstance(valor, float):
        texto = f"{valor:,.2f}"
    else:
        texto = f"{valor:,}"

    return texto.replace(",", "X").replace(".", ",").replace("X", ".")

def adicionar_distribuicao(linhas, titulo, distribuicao):
    linhas.append("\n" + "=" * 60)
    linhas.append(titulo)
    linhas.append("=" * 60)

    if not distribuicao:
        linhas.append("Nenhum dado disponível.")
        return

    for categoria, info in sorted(
        distribuicao.items(),
        key=lambda item: item[1]["chegadas"],
        reverse=True
    ):
        linhas.append(
            f"{categoria}: "
            f"{formatar_numero(info['chegadas'])} chegadas | "
            f"{info['registros']} registros | "
            f"{info['percentual']}%"
        )

def adicionar_ranking(linhas, titulo, ranking):
    linhas.append("\n" + "=" * 60)
    linhas.append(titulo)
    linhas.append("=" * 60)

    if not ranking:
        linhas.append("Nenhum dado disponível.")
        return

    for posicao, (categoria, info) in enumerate(ranking, start=1):
        linhas.append(
            f"{posicao}º - {categoria}: "
            f"{formatar_numero(info['chegadas'])} chegadas"
        )

def gerar_relatorio(dados, resumo_estatistico):
    linhas = []

    gerais = resumo_estatistico["gerais"]

    linhas.append("=" * 60)
    linhas.append("RELATÓRIO ESTATÍSTICO")
    linhas.append("CHEGADAS DE ESTRANGEIROS - 2025")
    linhas.append("=" * 60)

    linhas.append("\nAPRESENTAÇÃO")
    linhas.append(
        "Este relatório apresenta uma análise dos dados de "
        "chegadas de estrangeiros no Brasil em 2025."
    )

    linhas.append("\nESTATÍSTICAS GERAIS")
    linhas.append("-" * 60)
    linhas.append(f"Total de registros: {formatar_numero(gerais['total_registros'])}")
    linhas.append(f"Soma de chegadas: {formatar_numero(gerais['soma_chegadas'])}")
    linhas.append(f"Média de chegadas: {formatar_numero(gerais['media_chegadas'])}")
    linhas.append(f"Maior quantidade: {formatar_numero(gerais['max_chegadas'])}")
    linhas.append(f"Menor quantidade: {formatar_numero(gerais['min_chegadas'])}")

    adicionar_distribuicao(
        linhas, "DISTRIBUIÇÃO POR VIA DE ACESSO",
        resumo_estatistico["por_via"]
    )

    adicionar_distribuicao(
        linhas, "DISTRIBUIÇÃO POR UF",
        resumo_estatistico["por_uf"]
    )

    adicionar_distribuicao(
        linhas, "DISTRIBUIÇÃO POR PAÍS",
        resumo_estatistico["por_pais"]
    )

    adicionar_distribuicao(
        linhas, "DISTRIBUIÇÃO POR MÊS",
        resumo_estatistico["por_mes"]
    )

    adicionar_ranking(
        linhas, "TOP 10 PAÍSES COM MAIS CHEGADAS",
        resumo_estatistico["top_10_paises_maiores"]
    )

    adicionar_ranking(
        linhas, "TOP 10 PAÍSES COM MENOS CHEGADAS",
        resumo_estatistico["top_10_paises_menores"]
    )

    adicionar_ranking(
        linhas, "TOP 10 UFs",
        resumo_estatistico["top_10_ufs"]
    )

    linhas.append("\n" + "=" * 60)
    linhas.append("INSIGHTS DA ANÁLISE")
    linhas.append("=" * 60)

    for insight in resumo_estatistico["insights"]:
        linhas.append("- " + insight)

    linhas.append("\n" + "=" * 60)
    linhas.append("FIM DO RELATÓRIO")
    linhas.append("=" * 60)

    conteudo = "\n".join(linhas)

    pasta_projeto = os.path.dirname(os.path.dirname(__file__))
    pasta_resultados = os.path.join(pasta_projeto, "resultados")

    os.makedirs(pasta_resultados, exist_ok=True)

    caminho = os.path.join(pasta_resultados, "relatorio.txt")

    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(conteudo)

    print("Relatório TXT gerado com sucesso!")
    print("Local:", caminho)