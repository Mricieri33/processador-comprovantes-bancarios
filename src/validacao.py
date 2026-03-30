def validar_dados_extracao(dados: dict) -> bool:
    """Verifica se todos os campos obrigatórios foram extraídos."""
    if not dados['nome']:
        return False
    if not dados['valor']:
        return False
    if not dados['data']:
        return False
    return True
