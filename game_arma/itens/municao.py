from .base_item import Objetos

class Municao(Objetos):
    def __init__(self, identificao, nome_item, tipo_municao, tamanho_bala, grossura_bala):
        super().__init__(nome_item)
        self.identificao= identificao
        self.tipo_municao= tipo_municao
        self.tamanho_bala= tamanho_bala
        self.grossura_bala= grossura_bala

class Pente(Municao):
    def __init__(self, identificao, nome_item, quantidade_maxima_municao, quantidade_municao, tipo_municao, tamanho_bala, grossura_bala):
        super().__init__(identificao, nome_item, tipo_municao, tamanho_bala, grossura_bala)
        self.quantidade_maxima_municao= quantidade_maxima_municao
        self.quantidade_municao= quantidade_municao

    def __str__(self):
        return f'Identificação: {self.identificao}\nPente: {self.tipo_municao}\nMunição: [{self.quantidade_municao}/{self.quantidade_maxima_municao}]\nTamanho da bala: {self.tamanho_bala}mm\nGrossura da bala: {self.grossura_bala}'
    
    def adding_bullet(self, balas_adicionadas):
        print("Adicionando bala")
        for bala in range(1, balas_adicionadas+1):
            if self.quantidade_municao == self.quantidade_maxima_municao:
                print(f"O pente esta com a munição cheia. {self.quantidade_municao}/{self.quantidade_maxima_municao}")
                return
            self.quantidade_municao += 1
        print(f'O pente tem: {self.quantidade_municao}/{self.quantidade_maxima_municao}.')
        return
    
    def removing_bullet(self, balas_removidas):
        for bala in range(1, balas_removidas):
            if self.quantidade_municao == 0:
                print(f"tick\nO pente esta sem munição.")
                return
            self.quantidade_municao -= 1
            print(f'{self.quantidade_municao}/{self.quantidade_maxima_municao}.')
        return



grupo_pente_rifle= []

def iningir_pente_rifle():
    for pente in range(0, 100):
        quantidade_pente_rifle= len(grupo_pente_rifle)
        print(quantidade_pente_rifle)
        if grupo_pente_rifle.__len__() < 50:
            globals()[f'pente_rifle_{quantidade_pente_rifle}']= Pente(quantidade_pente_rifle, "Pente de Rifle", 20, 20, "rifle", 15, "fina")
        else:
            globals()[f'pente_rifle_{quantidade_pente_rifle}']= Pente(quantidade_pente_rifle, "Pente de Rifle", 20, 20, "rifle", 15, "grossa")
        
        grupo_pente_rifle.append(globals()[f'pente_rifle_{quantidade_pente_rifle}'])



