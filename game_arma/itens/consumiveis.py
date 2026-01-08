from .base_item import Objetos

class Consumiveis(Objetos):
    def __init__(self, nome_item):
        super().__init__(nome_item)

class Carne(Consumiveis):
    def __init__(self, nome_item, energia_recuperada):
        super().__init__(nome_item)
        self.energia_recuperada= energia_recuperada

class Bebida(Consumiveis):
    def __init__(self, nome_item, energia_recuperada):
        super().__init__(nome_item)
        self.energia_recuperada= energia_recuperada

class Fruta(Consumiveis):
    def __init__(self, nome_item, energia_recuperada):
        super().__init__(nome_item)
        self.energia_recuperada= energia_recuperada