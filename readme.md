# TCM - Upload e Vetorização de Documentos

Aplicação FastAPI para receber documentos via upload, salvar no PostgreSQL e gerar embeddings de texto usando Sentence-Transformers com pgvector.

---

## Pré-requisitos

- Python 3.10+  
- PostgreSQL com extensão pgvector:
```sql

CREATE EXTENSION IF NOT EXISTS vector;
pip

Instalação e configuração
Clone o projeto:
```

## Copiar código
```bash
git clone https://github.com/santrodri/TCM-simple-api
cd TCM
```

## Crie e ative o ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows
```
## Instale dependências:

```bash
pip install -r requeriments.txt
```
## Desenvolva um aquivo .env com as sequintes variaveis
* CONEXAO_BASE_DE_DADOS : string de conexão com a base

## Execute as migrações
```bash
   alembic upgrade head
```

## Execute a aplicaçãoi
```bash
uvicorn main:app
```

Acesse a interface interativa: http://127.0.0.1:8000/docs

Observações
Arquivos enviados são salvos na pasta uploads/.

O conteúdo textual é processado para gerar embeddings e salvo na tabela documentos_detalhes.

Ajuste a dimensão do vetor (Vector(dim)) conforme o modelo usado.

Garanta permissão de escrita na pasta uploads/ e no banco de dados.