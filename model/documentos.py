from datetime import datetime
from database import Base

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, LargeBinary, Text
from pgvector.sqlalchemy import Vector
from sqlalchemy.orm import relationship

class DetalhesDocumento(Base):
    __tablename__ = "documentos_detalhes"

    id = Column(Integer, primary_key=True, index=True)
    texto = Column(Text)
    texto_vetorizado = Column(Vector(1536))
    documento = relationship("Documento", back_populates="detalhes")


class Documento(Base):
    __tablename__ = "documentos"

    id = Column(Integer, primary_key=True, index=True)
    nome_original = Column(String(255))
    nome_salvo = Column(String(255), unique=True)
    tipo = Column(String(100))
    tamanho = Column(Integer)
    data_upload = Column(DateTime, default=datetime.now)

    detalhes_id = Column(Integer, ForeignKey("documentos_detalhes.id"), nullable=True)

    detalhes = relationship("DetalhesDocumento", back_populates="documento")
