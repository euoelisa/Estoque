
from fastapi import FastAPI
from produtos import rotas as produtos_rotas
from usuarios import rotas as usuarios_rotas
from solicitacoes import rotas as solicitacoes_rotas

app = FastAPI(
    title="Sistema de Almoxarifado",
    description="API para controle de estoque",
    version="1.0"
)


@app.get("/saude")
def saude():
    return {"status": "ok"}


app.include_router(usuarios_rotas.router)
app.include_router(produtos_rotas.router)
app.include_router(solicitacoes_rotas.router)
