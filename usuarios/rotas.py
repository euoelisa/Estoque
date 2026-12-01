from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from api.deps import UsuarioAtual
from usuarios import servico

router = APIRouter(prefix="/auth", tags=["Autenticação"])


class DadosLogin(BaseModel):
    matricula: str
    senha: str


@router.post("/login", summary="Fazer login")
def login(dados: DadosLogin):
    token = servico.entrar(dados.matricula, dados.senha)

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Matrícula ou senha inválida."
        )

    return {"access_token": token, "token_type": "bearer"}


@router.get("/eu", summary="Ver usuário logado")
def eu(quem: UsuarioAtual):
    return quem.para_dicionario()


@router.post("/sair", summary="Encerrar sessão")
def sair(quem: UsuarioAtual):
    return {"encerrado": servico.sair(quem)}