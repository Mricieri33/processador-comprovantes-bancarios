import os
import shutil
from pathlib import Path
import tempfile

from src.logger import configurar_logger, logar_processamento
from src.leitura_pdf import extrair_texto_pdf
from src.ocr_fallback import aplicar_ocr_se_necessario
from src.extracao_bloco import localizar_secao_creditada
from src.extracao_dados import extrair_dados_basicos
from src.validacao import validar_dados_extracao
from src.classificacao import classificar_comprovante
from src.organizacao import calcular_datas_e_caminhos, gerar_nome_arquivo_individual, resolver_conflito_nome
from src.agrupamento import agrupar_por_funcionario
from src.merger import mesclar_comprovantes, extrair_pagina

# Configurações de Paths
PASTA_ENTRADA = Path("entrada")
PASTA_CONCLUIDOS = PASTA_ENTRADA / "concluidos"
PASTA_SAIDA_BASE = Path("pagamentos_funcionarios")
PASTA_REVISAO = Path("revisao")
ARQUIVO_LOG = Path("logs/processamento.csv")

def processar_paginas_arquivo(caminho_pdf: Path, temp_dir: Path) -> list:
    """Processa todas as páginas de um arquivo PDF e retorna uma lista de registros válidos."""
    print(f"Processando: {caminho_pdf.name}")
    paginas_texto = extrair_texto_pdf(caminho_pdf)
    
    # Se não houver texto em nenhuma página, fallback para OCR no arquivo todo
    if not any(t.strip() for t in paginas_texto):
        print(f"Fallback para OCR: {caminho_pdf.name}")
        caminho_ocr = temp_dir / f"ocr_{caminho_pdf.name}"
        sucesso_ocr = aplicar_ocr_se_necessario(caminho_pdf, caminho_ocr)
        if sucesso_ocr:
            paginas_texto = extrair_texto_pdf(caminho_ocr)
            caminho_ativo = caminho_ocr
        else:
            return []
    else:
        caminho_ativo = caminho_pdf

    resultados = []
    for idx, texto in enumerate(paginas_texto):
        if not texto.strip():
            continue
            
        secao_texto = localizar_secao_creditada(texto)
        dados = extrair_dados_basicos(secao_texto, texto)
        
        if validar_dados_extracao(dados):
            tipo = classificar_comprovante(dados['valor'])
            infos_tempo = calcular_datas_e_caminhos(dados['data'])
            
            # Extrair apenas esta página como um PDF temporário
            nome_indiv = gerar_nome_arquivo_individual(dados['nome'], dados['valor'], tipo)
            # Adicionado prefixo de página para evitar colisão se mesmo nome no mesmo arquivo
            caminho_individual = temp_dir / f"p{idx}_{nome_indiv}"
            
            if extrair_pagina(caminho_ativo, idx, caminho_individual):
                resultados.append({
                    'nome': dados['nome'],
                    'valor': dados['valor'],
                    'data': dados['data'],
                    'tipo': tipo,
                    'ano': infos_tempo['ano'],
                    'mes': infos_tempo['mes'],
                    'caminho_individual': caminho_individual,
                    'arquivo_origem': caminho_pdf.name
                })
    
    return resultados

def main():
    configurar_logger(ARQUIVO_LOG)
    
    # Garante as pastas
    PASTA_CONCLUIDOS.mkdir(parents=True, exist_ok=True)
    PASTA_REVISAO.mkdir(parents=True, exist_ok=True)
    
    arquivos_pdf = list(PASTA_ENTRADA.glob("*.pdf"))
    if not arquivos_pdf:
        print("Nenhum PDF encontrado na pasta 'entrada'.")
        return

    dados_processados = []
    
    with tempfile.TemporaryDirectory() as tmp_dir:
        temp_path = Path(tmp_dir)
        
        for pdf_file in arquivos_pdf:
            # Pula se já existir no 'concluidos' com o mesmo tamanho
            if (PASTA_CONCLUIDOS / pdf_file.name).exists():
                if (PASTA_CONCLUIDOS / pdf_file.name).stat().st_size == pdf_file.stat().st_size:
                    print(f"Pulando {pdf_file.name} (já processado).")
                    continue

            resultados = processar_paginas_arquivo(pdf_file, temp_path)
            
            if resultados:
                dados_processados.extend(resultados)
                # Mover o original para concluídos (evita redundância)
                caminho_final = resolver_conflito_nome(PASTA_CONCLUIDOS / pdf_file.name, pdf_file)
                shutil.move(str(pdf_file), str(caminho_final))
                
                # Logar cada sucesso
                for res in resultados:
                    logar_processamento(ARQUIVO_LOG, pdf_file.name, res['nome'], f"{res['valor']:.2f}", "SUCESSO", f"Classificado como {res['tipo']}")
            else:
                # Falha: move para revisão
                caminho_final = resolver_conflito_nome(PASTA_REVISAO / pdf_file.name, pdf_file)
                shutil.move(str(pdf_file), str(caminho_final))
                logar_processamento(ARQUIVO_LOG, pdf_file.name, "N/A", "0.00", "FALHA", "Nenhuma página válida processada.")

        # 8. Agrupamento e Merge
        if dados_processados:
            grupos = agrupar_por_funcionario(dados_processados)
            for (ano, mes, funcionario), itens in grupos.items():
                # Nome final único por funcionário conforme solicitado:
                # NOME FUNCIONARIO - COMPROVANTES DE PAGAMENTO.pdf
                nome_saida_final = f"{funcionario} - COMPROVANTES DE PAGAMENTO.pdf"
                caminho_cheio_saida = PASTA_SAIDA_BASE / ano / mes / nome_saida_final
                
                lista_caminhos_individuais = [it['caminho_individual'] for it in itens]
                
                print(f"Gerando PDF final para {funcionario} em {ano}/{mes}...")
                sucesso_merge = mesclar_comprovantes(lista_caminhos_individuais, caminho_cheio_saida)
                
                if sucesso_merge:
                    print(f"Finalizado: {caminho_cheio_saida}")
                else:
                    print(f"Erro ao gerar final para {funcionario} em {ano}/{mes}")

    print("Processamento concluído.")

if __name__ == "__main__":
    main()
