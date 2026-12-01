from usuarios import repositorio as repo
from api.erros import proibido, nao_encontrado


def entrar(matricula, senha):
    token = repo.controle_acesso().entrar(matricula, senha)

    if token is None:
        return None

    return token


def usuario_logado(token):
    usuario = repo.controle_acesso().usuario_logado(token)

    if usuario is None:
        raise nao_encontrado("Usuário não encontrado.")

    return usuario


def sair(token):
    return repo.controle_acesso().sair(token)