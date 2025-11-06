from fastapi import FastAPI
from controller.documentos import documento_rotas

app = FastAPI(
    title="Controlador de documentos TCM",
    description="API para gerenciamento de documentos",
    version="1.0.0"
)
app.include_router(documento_rotas)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)