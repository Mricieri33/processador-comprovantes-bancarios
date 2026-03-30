# Processador de Comprovantes Bancários

Sistema em Python para leitura, classificação, consolidação e organização de comprovantes bancários em PDF, com arquitetura ETL e fallback para OCR em documentos escaneados.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Arquitetura](https://img.shields.io/badge/Arquitetura-ETL-green)
![OCR](https://img.shields.io/badge/OCR-Tesseract-orange)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)

## Objetivo

Automatizar o processamento de comprovantes bancários para reduzir trabalho manual, padronizar a organização dos arquivos e melhorar a rastreabilidade do processo.

## Visão Geral

### Entrada
<p align="left">
  <img src="docs/print_entrada.png" alt="Entrada do projeto" width="400">
</p>

### Saída
<p align="left">
  <img src="docs/print_saida.png" alt="Saída do processamento" width="400">
</p>

## Funcionalidades

- Leitura de PDFs nativos com fallback automático para OCR
- Classificação dos comprovantes com base em regras de valor
- Extração com regex flexível para lidar com variações do OCR
- Consolidação de múltiplos comprovantes do mesmo funcionário em um único PDF mensal
- Controle de duplicados com movimentação automática para `entrada/concluidos/`
- Registro das operações em CSV para auditoria

## Regras de Classificação

- **Vale-transporte (VT):** valor menor ou igual a `349.98`
- **Pagamento:** valor maior ou igual a `349.99`

## Tecnologias

- Python
- OCRmyPDF
- Tesseract OCR
- PyMuPDF (fitz)
- Regex
- CSV

## Estrutura Lógica do Projeto

```text
arquivos_funcionarios/
├── entrada/
│   └── concluidos/
├── logs/
│   └── processamento.csv
├── pagamentos_funcionarios/
│   └── 2026/
│       └── 03/
├── revisao/
├── src/
│   ├── agrupamento.py
│   ├── classificacao.py
│   ├── extracao_bloco.py
│   ├── extracao_dados.py
│   ├── leitura_pdf.py
│   ├── logger.py
│   ├── merger.py
│   ├── ocr_fallback.py
│   ├── organizacao.py
│   └── validacao.py
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## Estrutura Inicial

Antes de executar o projeto, crie apenas:

```text
arquivos_funcionarios/
└── entrada/
```

A pasta `pagamentos_funcionarios/` será criada automaticamente pelo sistema durante o processamento, assim como as subpastas de ano e mês.

## Fluxo de Processamento

```text
Entrada de PDFs
   ↓
Leitura do arquivo
   ↓
Necessita OCR?
   ├── Sim → OCRmyPDF
   └── Não → Extração direta
   ↓
Extração e validação
   ↓
Classificação
   ↓
Agrupamento por funcionário e mês
   ↓
Geração do PDF final + log
```

## Arquitetura ETL

### Extract

- `leitura_pdf.py`
- `ocr_fallback.py`

### Transform

- `extracao_dados.py`
- `extracao_bloco.py`
- `validacao.py`
- `classificacao.py`
- `agrupamento.py`

### Load

- `merger.py`
- `organizacao.py`

### Utilitários

- `logger.py`

## Pré-requisitos

- Tesseract OCR
- Ghostscript

> [!IMPORTANT]
> O Tesseract deve estar instalado e acessível no PATH do sistema.

## Instalação

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Como Usar

1. Coloque os arquivos PDF na pasta `entrada/`
2. Execute o projeto:

```powershell
python main.py
```

3. Consulte os arquivos gerados em `pagamentos_funcionarios/`
4. Verifique `revisao/` para arquivos que exigem conferência manual
5. Consulte `logs/processamento.csv` para auditoria

## Detalhes Técnicos

- OCR com `OCRmyPDF`
- Manipulação e merge de PDFs com `PyMuPDF (fitz)`
- Extração baseada em regex
- Pipeline modular em arquitetura ETL
- Separação entre arquivos processados, revisados e concluídos

## Melhorias Futuras

- Integração com API do WhatsApp para envio automático de comprovantes
- Interface web para upload e acompanhamento
- Integração com banco de dados (`SQLite` ou `PostgreSQL`)
- Dashboard de auditoria com `Power BI` ou `Streamlit`
- Empacotamento da aplicação em executável `.exe`