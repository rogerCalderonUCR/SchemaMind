from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="SchemaMind API",
    description="API para análisis inteligente de bases de datos",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {"message": "SchemaMind API", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


# TODO: Agregar endpoints según necesidades del proyecto
