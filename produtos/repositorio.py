# produtos/repositorio.py

from produtos.produto import Produto
from produtos.almoxarifado import Almoxarifado

_almox = Almoxarifado("Lages")

_almox.adicionar(Produto("P001", "Luva de vaqueta", 12, 18.50))
_almox.adicionar(Produto("P002", "Óculos de proteção", 3, 12.25))
_almox.adicionar(Produto("P003", "Broca 8 mm", 0, 9.75))
_almox.adicionar(Produto("P004", "Paquímetro 150 mm", 8, 85.00))


def almoxarifado():
    return _almox


def buscar(codigo):
    return _almox.buscar(codigo)s