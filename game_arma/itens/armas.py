from .base_item import Objetos
from .municao import *

class Armas(Objetos):
    def __init__(self, nome_item):
        super().__init__(nome_item)

class Arma(Armas):
    def __init__(self, nome_item, tipo_arma, distancia):
        super().__init__(nome_item)
        self.tipo_arma= tipo_arma
        self.distancia= distancia
        self.explosao_de_disparo= 1
        self.pente= None

    def __str__(self):
        print(f'Arma: {self.nome_item}\n Tipo: {self.tipo_arma}\n Distancia: {self.distancia}\nExplosão de disparo: {self.explosao_de_disparo}\nPente: {"Sem pente" if self.pente == None else self.pente.nome_item}')
        return
    
    def fire(self):
        if self.pente == None:
            print("A arma esta sem pente.")
            return
        self.pente.removing_bullet(1)
        if self.pente.quantidade_municao == 0:
            return
        dano_basa = self.pente.tamanho_bala * self.explosao_de_disparo
        dados_bala_disparado = (self.pente.grossura_bala, dano_basa)
        return dados_bala_disparado
    
    def adding_magazine(self, pente):
        if pente.tipo_municao != self.tipo_arma or isinstance(pente, Pente) == False:
            print("Esse pente não encaixa nesta arma.")
            return
        self.pente= pente
        print(f'O pente foi adicionado.')
        return
    
    def removing_magazine(self):
        if self.pente == None:
            print("A arma já esta sem pente.")
            return
        pente_removido = self.pente
        self.pente = None
        return pente_removido
    
rifle= Arma("ak47", "rifle", "30pés")