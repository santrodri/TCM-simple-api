import uuid
import os
from fastapi import APIRouter, UploadFile, File,HTTPException, Depends
from sqlalchemy.orm import Session

from fastembed import TextEmbedding

from database import get_db
from controller.return_models.documentos import RetornoCadastraArquivo

from model import documentos as documentos_models

documento_rotas = APIRouter()

TIPOS_DE_ARQUIVOS_PERMITIDOS = ["application/pdf", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"]
EXTENSOES_PERMITIDAS_PARA_ARQUIVOS = ["pdf", "docx"]
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@documento_rotas.get("/", status_code=201)
def lista_documentos():
    return {"mensagem": "Olá mundo"}

@documento_rotas.post("/",response_model=RetornoCadastraArquivo , status_code=201)
async def cadastra_arquivo(arquivo: UploadFile = File(...), db: Session = Depends(get_db)):

    extensao = arquivo.filename.split(".")[-1].lower()
    if (
            arquivo.content_type not in TIPOS_DE_ARQUIVOS_PERMITIDOS or
            extensao not in EXTENSOES_PERMITIDAS_PARA_ARQUIVOS
    ) :
        raise HTTPException(
            status_code=400,
            detail="Apenas arquivos PDF ou DOCX são permitidos"
        )
    model = TextEmbedding()

    nome_local_arquivo = f"{str(uuid.uuid4())}_{arquivo.filename}"
    caminho_local = os.path.join(UPLOAD_DIR, nome_local_arquivo)
    conteudo = await arquivo.read()

    embed = list(model.embed(conteudo))
    print(embed)

    with open(caminho_local, "wb+") as arquivo_binario: arquivo_binario.write(conteudo)

    documento_detalhes = documentos_models.DetalhesDocumento(
        texto = conteudo,
        texto_vetorizado = embed[0]
    )

    db.add(documento_detalhes)
    db.commit()
    db.refresh(documento_detalhes)

    documento = documentos_models.Documento(
        nome_original = arquivo.filename,
        nome_salvo = nome_local_arquivo,
        tipo = extensao,
        tamanho = len(conteudo),
        detalhes_id = documento_detalhes.id
    )

    db.add(documento)
    db.commit()
    db.refresh(documento)

    return {
        "mensagem": "Documento enviado com sucesso",
        "nome": arquivo.filename,
        "tipo": arquivo.content_type,
        "tamanho": len(conteudo),
        "caminho": nome_local_arquivo
    }


@documento_rotas.get("/documentos/{nome_arquivo}")
async def baixar_documento(nome_arquivo: str):
    from fastapi.responses import FileResponse
    caminho_arquivo = os.path.join(UPLOAD_DIR, nome_arquivo)

    if not os.path.exists(caminho_arquivo):
        raise HTTPException(status_code=404, detail="Arquivo não encontrado")

    return FileResponse(
        path=caminho_arquivo,
        filename=nome_arquivo,
        media_type="application/octet-stream"
    )