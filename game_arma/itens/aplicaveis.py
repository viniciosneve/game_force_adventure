from .base_item import Objetos

class Aplicaveis(Objetos):
    def __init__(self, nome_item):
        super().__init__(nome_item)

class Seringa(Aplicaveis):
    def __init__(self, nome_item, buff):
        super().__init__(nome_item)
        self.buff= buff

class Bandagem(Aplicaveis):
    def __init__(self, nome_item, cura_debuff):
        super().__init__(nome_item)
        self.cura_debuff= cura_debuff

class Remedio(Aplicaveis):
    def __init__(self, nome_item, cura_vida):
        super().__init__(nome_item)
        self.cura_vida= cura_vida