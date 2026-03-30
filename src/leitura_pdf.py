from pypdf import PdfReader
from pathlib import Path

def extrair_texto_pdf(caminho_pdf: Path) -> list:
    """Extrai texto do PDF usando pypdf por página."""
    try:
        reader = PdfReader(caminho_pdf)
        paginas_texto = []
        for page in reader.pages:
            content = page.extract_text()
            if content:
                paginas_texto.append(content.strip())
            else:
                paginas_texto.append("")
        return paginas_texto
    except Exception as e:
        print(f"Erro ao ler PDF {caminho_pdf}: {e}")
        return []
