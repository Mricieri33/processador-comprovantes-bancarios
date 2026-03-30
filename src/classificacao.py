def classificar_comprovante(valor: float) -> str:
    """Classifica como VT ou COMPROVANTE DE PAGAMENTO com base no valor."""
    # valor >= 349.99 = COMPROVANTE DE PAGAMENTO
    # valor <= 349.98 = VT
    if valor >= 349.99:
        return "COMPROVANTE DE PAGAMENTO"
    return "VT"
