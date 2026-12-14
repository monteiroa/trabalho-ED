# Módulo 4: Cálculos Estatísticos e Análise Exploratória de Dados (EDA)

# Calcula total de registros, soma, média, máximo e mínimo de chegadas
def calcular_estatisticas_gerais(dados): 
    total_registros = len(dados)
    if total_registros == 0:
        return {
            "total_registros": 0,
            "soma_chegadas": 0,
            "media_chegadas": 0.0,
            "max_chegadas": 0,
            "min_chegadas": 0,
        }

    valores_chegadas = [reg["Chegadas"] for reg in dados]
    soma = sum(valores_chegadas)
    media = soma / total_registros

    return {
            "total_registros": total_registros,
            "soma_chegadas": soma,
            "media_chegadas": round(media, 2),
            "max_chegadas": max(valores_chegadas),
            "min_chegadas": min(valores_chegadas),
        }

# Agrupa chegadas, quantidade de registros e percentual por categoria
def distribuicao_por_categoria(dados, campo):
    distribuicao = {}
    if not dados:
        return distribuicao

    total_chegadas_geral = sum(reg["Chegadas"] for reg in dados)
    soma_por_cat = {}
    freq_registros = {}

    for reg in dados:
        chave = reg[campo]
        soma_por_cat[chave] = soma_por_cat.get(chave, 0) + reg["Chegadas"]
        freq_registros[chave] = freq_registros.get(chave, 0) + 1


    for categoria, total_cat in soma_por_cat.items():
        percentual = (
            round((total_cat / total_chegadas_geral) * 100, 2)
            if total_chegadas_geral > 0
            else 0.0
        )
        distribuicao[categoria] = {
            "chegadas": total_cat,
            "registros": freq_registros[categoria],
            "percentual": percentual,
        }

    return distribuicao

# Retorna o Top N (maiores ou menores) de uma categoria por volume de chegadas
def ranking_categoria(dados, campo, top_n=10, maiores=True):
    dist = distribuicao_por_categoria(dados, campo)
    ordenado = sorted(
        dist.items(),
        key=lambda item: item[1]["chegadas"],
        reverse=maiores,
    )
    return ordenado[:top_n]

# Extrai descobertas automáticas (líderes e pico) a partir das estatísticas
def gerar_insights(dados, gerais, dist_via, dist_uf, dist_pais, dist_mes):
    if not dados or gerais["soma_chegadas"] == 0:
        return ["Sem dados suficientes para gerar insights."]

    via_lider, info_via = max(dist_via.items(), key=lambda x: x[1] ["chegadas"])
    uf_lider, info_uf, = max(dist_uf.items(), key=lambda x: x[1]["chegadas"])
    pais_lider, info_pais, = max(dist_pais.items(), key=lambda x: x[1]["chegadas"])
    mes_lider, info_mes = max(dist_mes.items(), key=lambda x: x[1]["chegadas"])

    registro_pico = max(dados, key=lambda r: r["Chegadas"])

    return [
        f"Foram registradas {gerais['soma_chegadas']:,} chegadas de estrangeiros em {gerais['total_registros']:,} registros analisados.".replace(",", "."),
        f"A principal via de acesso é '{via_lider}', concentrando {info_via['percentual']}% do total de chegadas.",
        f"O país com maior volume de visitantes é '{pais_lider}', com {info_pais['chegadas']:,} chegadas ({info_pais['percentual']}%).".replace(",", "."),
        f"A UF que mais recebeu estrangeiros foi '{uf_lider}', representando {info_uf['percentual']}% do total.",
        f"O mês de maior movimento foi '{mes_lider}', com {info_mes['chegadas']:,} chegadas ({info_mes['percentual']}%).".replace(",", "."),
        f"O maior pico em um único registro foi de {registro_pico['Chegadas']:,} chegadas ({registro_pico['nome_pais_correto']} via {registro_pico['Via_de_acesso']} em {registro_pico['UF']}, {registro_pico['mes']}).".replace(",", "."),
    ]

# Consolida todas as estatísticas, rankings e insights para o main.py e relatorio.py
def gerar_resumo_estatistico(dados):
    gerais = calcular_estatisticas_gerais(dados)
    dist_via = distribuicao_por_categoria(dados, "Via_de_acesso")
    dist_uf = distribuicao_por_categoria(dados, "UF")
    dist_pais = distribuicao_por_categoria(dados, "nome_pais_correto")
    dist_mes = distribuicao_por_categoria(dados, "mes")

    return {
        "gerais": gerais,
        "por_via": dist_via,
        "por_uf": dist_uf,
        "por_pais": dist_pais,
        "por_mes": dist_mes,
        "top_10_paises_maiores": ranking_categoria(dados, "nome_pais_correto", top_n=10, maiores=True),
        "top_10_paises_menores": ranking_categoria(dados, "nome_pais_correto", top_n=10, maiores=False),
        "top_10_ufs": ranking_categoria(dados, "UF", top_n=10, maiores=True),
        "insights": gerar_insights(dados, gerais, dist_via, dist_uf, dist_pais, dist_mes), 
    }
if __name__ == "__main__":
    from src.importacao import carregar_dados

    dados_csv = carregar_dados()
    resumo = gerar_resumo_estatistico(dados_csv)

    print("=== ESTATÍSTICAS GERAIS ===")
    print(resumo["gerais"])
    print("\n=== INSIGHTS ===")
    for linha in resumo["insights"]:
        print("-", linha)

