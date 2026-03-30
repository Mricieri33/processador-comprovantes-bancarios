import regex as re

def localizar_secao_creditada(texto: str) -> str:
    """Retorna o bloco de texto começando em 'Dados da conta creditada'."""
    
    # O objetivo é capturar a partir dessa seção e ignorar se o nome da empresa aparecer (evitar mixup)
    
    # Regex robusta para achar a seção 'Dados da conta creditada'
    match = re.search(r'Dados da conta\s+creditada(.*)', texto, re.IGNORECASE | re.DOTALL)
    if match:
        return match.group(1).strip()
    return ""
