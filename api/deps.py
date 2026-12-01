
from typing import Annotated

from fastapi import Depends, Header, HTTPException

from usuarios.repositorio import controle_acesso


def usuario_atual(authorization: str = Header(default=None)):
    if authorization is None or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Token não informado."
        )

    token = authorization.replace("Bearer ", "", 1)
    usuario = controle_acesso().usuario_logado(token)

    if usuario is None:
        raise HTTPException(
            status_code=401,
            detail="Token inválido."
        )

    return usuario


UsuarioAtual = Annotated[object, Depends(usuario_atual)]
