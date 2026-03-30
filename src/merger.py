import fitz
from pathlib import Path

def mesclar_comprovantes(lista_caminhos: list, caminho_saida: Path) -> bool:
    """Mescla PDFs da lista_caminhos em um só PDF final."""
    try:
        pdf_final = fitz.open()
        for caminho in lista_caminhos:
            with fitz.open(caminho) as pdf_temp:
                pdf_final.insert_pdf(pdf_temp)
        
        # Garante o diretório de saída
        caminho_saida.parent.mkdir(parents=True, exist_ok=True)
        pdf_final.save(caminho_saida)
        pdf_final.close()
        return True
    except Exception as e:
        print(f"Erro ao mesclar PDFs em {caminho_saida}: {e}")
        return False

def extrair_pagina(caminho_origem: Path, pagina_idx: int, caminho_saida: Path) -> bool:
    """Extrai uma única página de um PDF e salva como um novo arquivo."""
    try:
        with fitz.open(caminho_origem) as pdf_origem:
            pdf_novo = fitz.open()
            pdf_novo.insert_pdf(pdf_origem, from_page=pagina_idx, to_page=pagina_idx)
            
            caminho_saida.parent.mkdir(parents=True, exist_ok=True)
            pdf_novo.save(caminho_saida)
            pdf_novo.close()
            return True
    except Exception as e:
        print(f"Erro ao extrair página {pagina_idx} de {caminho_origem}: {e}")
        return False
