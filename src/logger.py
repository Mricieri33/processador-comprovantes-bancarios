import csv
import os
from datetime import datetime
from pathlib import Path

def configurar_logger(caminho_csv: Path):
    """Garante que o diretório de logs e o arquivo CSV existam."""
    caminho_csv.parent.mkdir(parents=True, exist_ok=True)
    if not caminho_csv.exists():
        with open(caminho_csv, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Data', 'Hora', 'Arquivo Original', 'Funcionario', 'Valor', 'Status', 'Mensagem'])

def logar_processamento(caminho_csv: Path, arquivo: str, funcionario: str, valor: str, status: str, mensagem: str):
    """Registra uma entrada no log CSV."""
    agora = datetime.now()
    data_str = agora.strftime('%Y-%m-%d')
    hora_str = agora.strftime('%H:%M:%S')
    
    with open(caminho_csv, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([data_str, hora_str, arquivo, funcionario, valor, status, mensagem])
