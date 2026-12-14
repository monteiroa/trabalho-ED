# ==============================================================================
# MÓDULO DE CONSULTAS (BUSCA, FILTRO E ORDENAÇÃO)
# ==============================================================================
# 1. Busca parcial por texto (ignora maiúsculas/minúsculas e acha trechos de palavras)
def buscar_por_texto(dataset, campo, termo):
    """
    Busca linear (O(n)) que retorna todos os registros onde 'termo'
    aparece no valor da coluna 'campo' (sem diferenciar maiúsculas/minúsculas).
    """
    resultados = []
    termo_limpo = str(termo).strip().lower()

    if not termo_limpo:
        return resultados
    
    for registro in dataset:
        if campo in registro:
            valor_campo = str(registro[campo]).lower()
            if termo_limpo in valor_campo:
                resultados.append(registro)
                
    return resultados

# 2. Filtro exato por categoria (isola um grupo específico, como UF ou Via de acesso)
def filtrar_por_categoria(dataset, campo, valor_exato):
    """
    Filtra registros que correspondem exatamente a uma categoria (ex: UF == 'MA').
    """
    resultados = []
    alvo = str(valor_exato).strip().lower()

    if not alvo:
        return resultados
        
    for registro in dataset:
        if campo in registro and str(registro[campo]).strip().lower() == alvo:
            resultados.append(registro)
            
    return resultados

# 3. Filtro numérico por faixa (pega valores entre um mínimo e um máximo)
def filtrar_por_intervalo(dataset, campo_numerico, minimo, maximo):
    """
    Filtra registros cujo valor numérico esteja dentro do intervalo [minimo, maximo].
    """
    resultados = []
    for registro in dataset:
        valor = registro.get(campo_numerico)
        if isinstance(valor, (int, float)):
            if minimo <= valor <= maximo:
                resultados.append(registro)
                
    return resultados

# 4. Ordenação Merge Sort: divide a lista ao meio recursivamente até sobrar 1 item
def ordenar_registros(dataset, campo, decrescente=True):
    """
    Ordena uma lista de dicionários usando Merge Sort (Complexidade O(n log n)).
    Não utiliza funções nativas sort()/sorted() do Python.
    """
    if len(dataset) <= 1:
        return dataset

    meio = len(dataset) // 2
    metade_esquerda = ordenar_registros(dataset[:meio], campo, decrescente)
    metade_direita = ordenar_registros(dataset[meio:], campo, decrescente)

    return _intercalar(metade_esquerda, metade_direita, campo, decrescente)

# 5. Auxiliar do Merge Sort: junta as metades comparando quem é maior ou menor
def _intercalar(esquerda, direita, campo, decrescente):
    """Função auxiliar do Merge Sort para mesclar duas sublistas ordenadas."""
    lista_ordenada = []
    i = 0
    j = 0

    while i < len(esquerda) and j < len(direita):
        val_esq = esquerda[i].get(campo, "")
        val_dir = direita[j].get(campo, "")

        # Padroniza strings para comparação alfabética justa
        if isinstance(val_esq, str) and isinstance(val_dir, str):
            val_esq = val_esq.lower()
            val_dir = val_dir.lower()

        if decrescente:
            condicao = val_esq >= val_dir
        else:
            condicao = val_esq <= val_dir

        if condicao:
            lista_ordenada.append(esquerda[i])
            i += 1
        else:
            lista_ordenada.append(direita[j])
            j += 1

    # Adiciona os elementos restantes
    lista_ordenada.extend(esquerda[i:])
    lista_ordenada.extend(direita[j:])
    
    return lista_ordenada

# 6. Gera rankings: ordena os números válidos e corta apenas os N primeiros
def obter_top_n(dataset, campo_numerico, n=10, maiores=True):
    """
    Atalho útil para o colega de Relatório/Estatísticas:
    Retorna os N maiores ou N menores registros com base em uma coluna numérica.
    """
    # Filtra apenas registros que têm número válido naquela coluna
    validos = [r for r in dataset if isinstance(r.get(campo_numerico), (int, float))]
    ordenados = ordenar_registros(validos, campo_numerico, decrescente=maiores)
    return ordenados[:n]


# ==============================================================================
# BLOCO DE TESTE INDEPENDENTE (Para você testar sua parte antes de integrar)
# ==============================================================================
if __name__ == "__main__":
    # Dados fictícios simulando o retorno da parte de "Importação e armazenamento"
    dados_teste = [
        {"Municipio": "São Luís", "UF": "MA", "Visitantes": 850000, "Categoria": "A"},
        {"Municipio": "Barreirinhas", "UF": "MA", "Visitantes": 420000, "Categoria": "B"},
        {"Municipio": "Carolina", "UF": "MA", "Visitantes": 110000, "Categoria": "C"},
        {"Municipio": "Fortaleza", "UF": "CE", "Visitantes": 2300000, "Categoria": "A"},
        {"Municipio": "Jericoacoara", "UF": "CE", "Visitantes": 980000, "Categoria": "A"},
    ]

    print("1. Teste Busca por texto ('luís'):")
    print(buscar_por_texto(dados_teste, "Municipio", "luís"))

    print("\n2. Teste Filtro por UF ('MA'):")
    print(filtrar_por_categoria(dados_teste, "UF", "MA"))

    print("\n3. Teste Filtro por intervalo (300.000 a 1.000.000 visitantes):")
    print(filtrar_por_intervalo(dados_teste, "Visitantes", 300000, 1000000))

    print("\n4. Teste Ordenação (Top 3 maiores destinos):")
    for pos, item in enumerate(obter_top_n(dados_teste, "Visitantes", n=3, maiores=True), 1):
        print(f"{pos}º - {item['Municipio']} ({item['UF']}): {item['Visitantes']}")
