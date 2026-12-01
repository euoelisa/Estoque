
from usuarios.usuario import Usuario
from usuarios.controle_acesso import ControleAcesso

controle = ControleAcesso()

controle.cadastrar(
    Usuario("1001", "Ana Souza", "senai123", ["solicitante"], "1002")
)

controle.cadastrar(
    Usuario("1002", "Bruno Silva", "senai123", ["supervisor"])
)

controle.cadastrar(
    Usuario("1003", "Carla Santos", "senai123", ["almoxarifado"])
)


def controle_acesso():
    return controle
