def agrupar_por_funcionario(dados_processados: list) -> dict:
    """Dados processados: lista de dicts com {nome, valor, data, tipo, caminho_original}."""
    # O agrupamento é feito por (Ano/Mes/Funcionario)
    agrupado = {}
    for d in dados_processados:
        chave = (d['ano'], d['mes'], d['nome'])
        if chave not in agrupado:
            agrupado[chave] = []
        agrupado[chave].append(d)
    return agrupado
