from .base_item import Objetos

class Ferramentas(Objetos):
    def __init__(self, nome_item):
        super().__init__(nome_item)

class Chave(Ferramentas):
    def __init__(self, nome_item, usada=False, localizacao_do_item=None, localizacao_de_uso=None):
        super().__init__(nome_item)
        self.usada = usada
        self.localizacao_do_item = localizacao_do_item
        self.localizacao_de_uso = localizacao_de_uso