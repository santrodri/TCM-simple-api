from pydantic import BaseModel

class RetornoCadastraArquivo(BaseModel):
    mensagem: str
    nome: str
    tipo: str
    tamanho: int
    caminho: str