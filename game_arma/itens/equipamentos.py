from .base_item import Objetos
import random

class Equipamentos(Objetos):
    def __init__(self, qualidade, nome_item, slot_equipamento=0, protecao=None, protecao_maxima=None, durabilidade=100, durabilidade_maxima=100):
        super().__init__(nome_item)
        self.protecao_maxima= protecao_maxima
        self.protecao= protecao
        self.slot_equipamento= slot_equipamento
        self.durabilidade_maxima= durabilidade_maxima
        self.durabilidade= durabilidade
        self.qualidade= qualidade

    def reducao_protecao(self):
        durabilidade_porcental= self.durabilidade/self.durabilidade_maxima*100
        if durabilidade_porcental > 51 or durabilidade_porcental <= 75:
            self.protecao -= self.protecao_maxima*10/100
        elif durabilidade_porcental > 26 or durabilidade_porcental <= 50:
            self.protecao -= self.protecao_maxima*25/100
        elif durabilidade_porcental > 1 or durabilidade_porcental <= 25:
            self.protecao -= self.protecao_maxima*50/100
        if self.protecao < 0:
            self.protecao = 0
        return
    
    def reducao_durabilidade(self, dano):
        intensidade_dano= dano/self.protecao*100
        if intensidade_dano > 21 or intensidade_dano <= 40:
            self.durabilidade -= self.durabilidade_maxima*2/100
        elif intensidade_dano > 41 or intensidade_dano <= 60:
            self.durabilidade -= self.durabilidade_maxima*6/100
        elif intensidade_dano > 61 or intensidade_dano <= 80:
            self.durabilidade -= self.durabilidade_maxima*12/100
        elif intensidade_dano > 81 or intensidade_dano <= 100:
            self.durabilidade -= self.durabilidade_maxima*19/100
        elif intensidade_dano > 100:
            self.durabilidade -= self.durabilidade_maxima*25/100
        if self.durabilidade < 0:
            self.durabilidade = 0
        self.reducao_protecao()
        return
            
    def reducao_dano(self, dano):
        if self.durabilidade == 0:
            return False
        valor= True
        if dano > self.protecao:
            dano_restante= dano - self.protecao
            valor= dano_restante
        
        self.reducao_durabilidade(dano)
        return valor

class Capacetes(Equipamentos):
    def __init__(self, qualidade, nome_item):
        QUALIDADE_STATS = {
            "comum": {"protecao": (1, 3)},
            "raro": {"protecao": (3, 6)},
            "epico": {"protecao": (6, 10)},
            "lendario": {"protecao": (10, 15)}
        }
        stats = QUALIDADE_STATS[qualidade]

        protecao = random.randint(*stats["protecao"])
        protecao_maxima = stats["protecao"][1]

        durabilidade = random.randint(1, 101)
        durabilidade_maxima = 100
        
        super().__init__(nome_item, qualidade, protecao, protecao_maxima, durabilidade, durabilidade_maxima)

    def __str__(self):
        return f'Capacete: {self.nome_item}\nProteção: {self.protecao}\nDurabilidade: {self.durabilidade}'

class Coletes(Equipamentos):
    def __init__(self, nome_item, qualidade):
        QUALIDADE_STATS = {
            "comum":      {"protecao": (5, 10),  "durabilidade": (40, 60)},
            "raro":       {"protecao": (10, 16), "durabilidade": (60, 90)},
            "epico":      {"protecao": (16, 24), "durabilidade": (90, 130)},
            "lendario":   {"protecao": (24, 35), "durabilidade": (130, 180)},
        }
        stats = QUALIDADE_STATS[qualidade]

        protecao = random.randint(*stats["protecao"])
        protecao_maxima = stats["protecao"][1]

        durabilidade = random.randint(*stats["durabilidade"])
        durabilidade_maxima = stats["durabilidade"][1]
        super().__init__(nome_item, protecao, protecao_maxima, durabilidade, durabilidade_maxima)
        
class Luvas(Equipamentos):
    def __init__(self, nome_item, qualidade):
        QUALIDADE_STATS = {
            "comum":      {"protecao": (1, 3),  "durabilidade": (10, 20)},
            "raro":       {"protecao": (3, 5),  "durabilidade": (20, 35)},
            "epico":      {"protecao": (5, 7),  "durabilidade": (35, 55)},
            "lendario":   {"protecao": (7, 10), "durabilidade": (55, 80)}
        }
        stats = QUALIDADE_STATS[qualidade]

        protecao = random.randint(*stats["protecao"])
        protecao_maxima = stats["protecao"][1]

        durabilidade = random.randint(*stats["durabilidade"])
        durabilidade_maxima = stats["durabilidade"][1]
        super().__init__(nome_item, protecao, protecao_maxima, durabilidade, durabilidade_maxima)
        
class Calcas(Equipamentos):
    def __init__(self, nome_item, qualidade):
        QUALIDADE_STATS = {
            "comum":      {"protecao": (3, 6),   "durabilidade": (30, 50)},
            "raro":       {"protecao": (6, 10),  "durabilidade": (50, 75)},
            "epico":      {"protecao": (10, 15), "durabilidade": (75, 110)},
            "lendario":   {"protecao": (15, 22), "durabilidade": (110, 150)}
        }
        stats = QUALIDADE_STATS[qualidade]

        protecao = random.randint(*stats["protecao"])
        protecao_maxima = stats["protecao"][1]

        durabilidade = random.randint(*stats["durabilidade"])
        durabilidade_maxima = stats["durabilidade"][1]
        super().__init__(nome_item, protecao, protecao_maxima, durabilidade, durabilidade_maxima)

class Botas(Equipamentos):
    def __init__(self, nome_item, qualidade):
        QUALIDADE_STATS = {
            "comum":      {"protecao": (2, 4),  "durabilidade": (20, 35)},
            "raro":       {"protecao": (4, 7),  "durabilidade": (35, 55)},
            "epico":      {"protecao": (7, 11), "durabilidade": (55, 85)},
            "lendario":   {"protecao": (11, 16),"durabilidade": (85, 120)}
        }
        stats = QUALIDADE_STATS[qualidade]

        protecao = random.randint(*stats["protecao"])
        protecao_maxima = stats["protecao"][1]

        durabilidade = random.randint(*stats["durabilidade"])
        durabilidade_maxima = stats["durabilidade"][1]
        super().__init__(nome_item, protecao, protecao_maxima, durabilidade, durabilidade_maxima)

class Mochilas(Equipamentos):
    def __init__(self, nome_item, armazenamento_maximo):
        super().__init__(nome_item)
        self.armazenamento_maximo= armazenamento_maximo
        self.armazenamento_atual= 0
        self.itens= []

    def __str__(self):
        return f'Mochila: {self.nome_item}, Itens: {len(self.itens)}/{self.armazenamento_maximo}'

capacetes = {
    "capacete_couro_1" : Capacetes("comum", "Capacete de Couro"),
    "capacete_metal_1" : Capacetes("raro", "Capacete de Metal"),
    "capacete_tatico_1" : Capacetes("epico", "Capacete Tático"),
    "capacete_advanced_1" : Capacetes("lendario", "Capacete Advanced")
    }
coletes = {
    "colete_couro_1" : Coletes("Colete de Couro", "comum"),
    "colete_metal_1" : Coletes("Colete de Metal", "raro"),
    "colete_tatico_1" : Coletes("Colete Tático", "epico"),
    "colete_advanced_1" : Coletes("Colete Advanced", "lendario")
    }
luvas = {
    "luva_couro_1" : Luvas("Luvas de Couro", "comum"),
    "luva_metal_1" : Luvas("Luvas de Metal", "raro"),
    "luva_tatico_1" : Luvas("Luvas Táticas", "epico"),
    "luva_advanced_1" : Luvas("Luvas Advanced", "lendario")
    }
calcas = {
    "calca_couro_1" : Calcas("Calça de Couro", "comum"),
    "calca_metal_1" : Calcas("Calça de Metal", "raro"),
    "calca_tatico_1" : Calcas("Calça Tática", "epico"),
    "calca_advanced_1" : Calcas("Calça Advanced", "lendario")
    }
botas = {
    "bota_couro_1" : Botas("Botas de Couro", "comum"),
    "bota_metal_1" : Botas("Botas de Metal", "raro"),
    "bota_tatico_1" : Botas("Botas Táticas", "epico"),
    "bota_advanced_1" : Botas("Botas Advanced", "lendario")
    }