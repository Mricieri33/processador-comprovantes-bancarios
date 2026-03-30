import regex as re
from datetime import datetime

def extrair_dados_basicos(secao_texto: str, texto_total: str) -> dict:
    """Extrai Nome, Valor e Data."""
    dados = {'nome': None, 'valor': None, 'data': None}
    
    # Extração de Nome dentro da seção creditada
    # Usando lookahead negativo para evitar 'Nome do banco'
    match_nome = re.search(r'Nome(?!\s+do\s+banco| do banco)\s*:?\s*(.+)', secao_texto, re.IGNORECASE)
    if match_nome:
        # Pega a linha seguinte ou o resto do texto até quebra
        dados['nome'] = match_nome.group(1).split('\n')[0].strip()
        
    # Extração de Valor (dentro da seção creditada)
    # Busca por 'Valor' seguido de R$ e números
    match_valor = re.search(r'Valor\s*:?\s*R?\$\s*([\d\.,]+)', secao_texto, re.IGNORECASE)
    if match_valor:
        valor_str = match_valor.group(1).replace('.', '').replace(',', '.')
        try:
            dados['valor'] = float(valor_str)
        except ValueError:
            dados['valor'] = None
    # Extração de Data (no documento inteiro, pois pode ser cabeçalho/rodapé)
    # Padrão DD/MM/AAAA
    match_data = re.search(r'(\d{2}/\d{2}/\d{4})', texto_total)
    if match_data:
        try:
            dados['data'] = datetime.strptime(match_data.group(1), '%d/%m/%Y')
        except ValueError:
            dados['data'] = None
            
    return dados
