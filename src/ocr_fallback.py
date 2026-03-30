import subprocess
import sys
import shutil
from pathlib import Path

def aplicar_ocr_se_necessario(caminho_entrada: Path, caminho_saida: Path) -> bool:
    try:
        comando = [
            sys.executable, "-m", "ocrmypdf",
            "--language", "por",
            "--skip-text",
            str(caminho_entrada),
            str(caminho_saida),
        ]

        print(f"[OCR] Comando: {' '.join(comando)}")

        processo = subprocess.run(
            comando,
            capture_output=True,
            text=True
        )

        print(f"[OCR] Return code: {processo.returncode}")
        print(f"[OCR] STDOUT:\n{processo.stdout}")
        print(f"[OCR] STDERR:\n{processo.stderr}")

        return processo.returncode == 0

    except Exception as e:
        print(f"Erro inesperado no OCR: {e}")
        return False