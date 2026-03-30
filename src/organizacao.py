from pathlib import Path
from datetime import datetime

def calcular_datas_e_caminhos(data: datetime) -> dict:
    """Calcula o ano, mês e o caminho final."""
    ano_str = str(data.year)
    mes_str = str(data.month).zfill(2)
    return {'ano': ano_str, 'mes': mes_str}

def gerar_nome_arquivo_individual(nome_funcionario: str, valor: float, tipo: str) -> str:
    """Gera o nome do arquivo individual para agrupamento."""
    # NOME FUNCIONARIO - VALOR - TIPO.pdf
    return f"{nome_funcionario} - {valor:.2f} - {tipo}.pdf"

def resolver_conflito_nome(caminho_arquivo: Path, original: Path = None) -> Path:
    """Evita arquivo (1).pdf se for o mesmo arquivo (baseado no tamanho).
    Se original for None, apenas retorna o caminho sem verificação de identidade.
    """
    if not caminho_arquivo.exists():
        return caminho_arquivo
        
    # Se temos o original, comparamos o tamanho
    if original and original.exists():
        if caminho_arquivo.stat().st_size == original.stat().st_size:
            # É o mesmo arquivo, pode ser ignorado ou sobrescrito sem sufixo
            return caminho_arquivo
            
    # Se é um arquivo diferente, gera sufixo
    stem = caminho_arquivo.stem
    suffix = caminho_arquivo.suffix
    diretorio = caminho_arquivo.parent
    contador = 1
    
    while True:
        novo_caminho = diretorio / f"{stem} ({contador}){suffix}"
        if not novo_caminho.exists():
            return novo_caminho
        
        if original and original.exists():
            if novo_caminho.stat().st_size == original.stat().st_size:
                return novo_caminho
                
        contador += 1
