from itens.equipamentos import *
from itens.armas import *
from itens.municao import *
from itens.consumiveis import *
from itens.ferramentas import *
from itens.aplicaveis import *

class pessoa(object):
    def __init__(self, nome_personagem):
        self.nome_personagem= nome_personagem
        self.vida_maxima= 100
        self.vida_atual= 100
        self.energia_maxima= 100
        self.energia_atual= 100
        self.debuffs= []
        self.buffs= []
        self.protecao= 0
        self.corpo= {
            "cabeça" : None,
            "peito" : {"veste" : None, "costas" : None},
            "mão" : {"luva" : None, "objeto" : None},
            #"cintura" : None,
            "perna" : None,
            "pés" : None
        }
    
    def recive_damage(self, dano):
        if self.protecao > 0:
            self.protecao -= dano
            if self.protecao < 0:
                self.vida_atual -= self.protecao*-1
                self.protecao= 0
            return
        self.vida_atual -= dano
        return

    def gain_life(self, quantidade_vida):
        if self.vida_atual == self.vida_maxima:
            print("Sua vida já está cheia.")
            return False
        elif self.vida_atual + quantidade_vida > self.vida_maxima:
            self.vida_atual = self.vida_maxima
            return True
        self.vida_atual += quantidade_vida
        return True

    def lost_energy(self, quantidade_energia):
        if self.energia_atual == 0:
            print("Você não tem mais forças para executar uma ação, descanse ou tome um energético.")
            return False
        elif quantidade_energia > self.energia_atual:
            print("Essa ação gasta mais energia do que você tem, tente outra coisa ou tome energético.")
            return False
        self.energia_atual -= quantidade_energia
        return True
    
    def gain_energy(self, quantidade_energia):
        if self.energia_atual == self.energia_maxima:
            print("Sua energia já está cheia.")
            return False
        elif self.energia_atual + quantidade_energia > self.energia_maxima:
            self.energia_atual = self.energia_maxima
            return True
        self.energia_atual += quantidade_energia
        return True
    
    def getting_item_hands(self, item, text=True):
        if self.corpo["mão"]["objeto"] == None:
            self.corpo["mão"]["objeto"] = item
            if text:
                print(f'Você esta segurando um(a) {item.nome_item}.')
            return True
        if text:
            print("Você já está segurando um objeto, largue-o ou guarde-o para pegar outro.")
        return False

    def dropping_item_hands(self, text=True):
        if self.corpo["mão"]["objeto"] == None:
            if text:
                print("Você não está segurando nenhum objeto.")
            return False
        item_largado = self.corpo["mão"]["objeto"]
        self.corpo["mão"]["objeto"] = None
        if text:
            print(f'Você largou o(a) {item_largado.nome_item}.')
        return item_largado

    def storing_item_backpack(self, item):
        if self.corpo["peito"]["costas"] == None:
            print("Você não está usando uma mochila para guardar o item.")
            return
        mochila = self.corpo["peito"]["costas"]
        if mochila.armazenamento_atual == mochila.armazenamento_maximo:
            print("A mochila está cheia, não é possível guardar o item.")
            return
        mochila.append(item)
        print('Você guardou o item na mochila.')
        return True

    def taking_item_backpack(self, item_selecionado):
        mochila = self.corpo["peito"]["costas"]
        confirmacao = input(f'Você selecionou o(a) {item_selecionado.nome_item} da mochila\n status do item:\n{item_selecionado}\n você quer retirar o item da mochila? (s/n) ').lower()
        if confirmacao == 's':
            print(f'Você retirou o(a) {item_selecionado.nome_item} da mochila.')
            mochila.itens.remove(item_selecionado)
            return True
        elif confirmacao == 'n':
            print("O item não foi retirado da mochila.")
        else:
            print("Resposta inválida, o item não foi retirado da mochila.")
        return False
    
    def equipping_item(self, equipamento):
        if isinstance(equipamento, Equipamentos) == False:
            print("Esse item não pode ser equipado.")
            return False
        
        if isinstance(equipamento, Capacetes):
            if self.corpo["cabeça"] != None:
                print(f'Você já está usando um capacete, remova-o antes de equipar outro.')
                return False
            self.corpo["cabeça"] = equipamento
            print(f'Você equipou o(a) {equipamento.nome_item} na cabeça.')
            return True
        elif isinstance(equipamento, Coletes):
            if self.corpo["peito"]["veste"] != None:
                print(f'Você já está usando um colete, remova-o antes de equipar outro.')
                return False
            self.corpo["peito"]["veste"] = equipamento
            print(f'Você equipou o(a) {equipamento.nome_item} no peito.')
            return True
        elif isinstance(equipamento, Luvas):
            if self.corpo["mão"]["luva"] != None:
                print(f'Você já está usando luvas, remova-as antes de equipar outra.')
                return False
            self.corpo["mão"]["luva"] = equipamento
            print(f'Você equipou o(a) {equipamento.nome_item} nas mãos.')
            return True
        elif isinstance(equipamento, Calcas):
            if self.corpo["perna"] != None:
                print(f'Você já está usando calças, remova-as antes de equipar outra.')
                return False
            self.corpo["perna"] = equipamento
            print(f'Você equipou o(a) {equipamento.nome_item} nas pernas.')
            return True
        elif isinstance(equipamento, Botas):
            if self.corpo["pés"] != None:
                print(f'Você já está usando botas, remova-as antes de equipar outra.')
                return False
            self.corpo["pés"] = equipamento
            print(f'Você equipou o(a) {equipamento.nome_item} nos pés.')
            return True
        elif isinstance(equipamento, Mochilas):
            if self.corpo["peito"]["costas"] != None:
                print(f'Você já está usando uma mochila, remova-a antes de equipar outra.')
                return False
            self.corpo["peito"]["costas"] = equipamento
            print(f'Você equipou o(a) {equipamento.nome_item} nas costas.')
            return True
        
    def unequipping_item(self, parte_corpo):
        if parte_corpo == "cabeça":
            if self.corpo["cabeça"] == None:
                print("Você não está usando nenhum capacete.")
                return False
            equipamento_removido = self.corpo["cabeça"]
            self.corpo["cabeça"] = None
            print(f'Você removeu o capacete.')
            return equipamento_removido
        elif parte_corpo == "peito":
            if self.corpo["peito"]["veste"] == None:
                print("Você não está usando nenhum colete.")
                return False
            equipamento_removido = self.corpo["peito"]["veste"]
            self.corpo["peito"]["veste"] = None
            print(f'Você removeu o colete.')
            return equipamento_removido
        elif parte_corpo == "costas":
            if self.corpo["peito"]["costas"] == None:
                print("Você não está usando nenhuma mochila.")
                return False
            equipamento_removido = self.corpo["peito"]["costas"]
            self.corpo["peito"]["costas"] = None
            print(f'Você removeu a mochila.')
            return equipamento_removido
        elif parte_corpo == "mão":
            if self.corpo["mão"]["luva"] == None:
                print("Você não está usando nenhuma luva.")
                return False
            equipamento_removido = self.corpo["mão"]["luva"]
            self.corpo["mão"]["luva"] = None
            print(f'Você removeu a luva.')
            return equipamento_removido
        elif parte_corpo == "perna":
            if self.corpo["perna"] == None:
                print("Você não está usando nenhuma calça.")
                return False
            equipamento_removido = self.corpo["perna"]
            self.corpo["perna"] = None
            print(f'Você removeu a calça.')
            return equipamento_removido
        elif parte_corpo == "pés":
            if self.corpo["pés"] == None:
                print("Você não está usando nenhuma bota.")
                return  False
            equipamento_removido = self.corpo["pés"]
            self.corpo["pés"] = None
            print(f'Você removeu a bota.')
            return equipamento_removido
        
    def action_with_item(self, item_selecionado= None, place= None):
        if item_selecionado != None and isinstance(item_selecionado, Objetos):
            while True:
                try:
                    acao = int(input(f"O que você deseja fazer com esse item?\n[0] Nada\n[1] Usar\n[2] Segurar\n[3] Equipar\n[4] Remover\n[5] Guardar item\n>>> "))
                    if acao == 0 and place == None:
                        print("Se você sair você perderá o item permanentemente, se você deseja isso, seleciona a opção 4 para jogar o item fora.")
                    elif acao == 0:
                        print("Nenhuma ação foi realizada.")
                        break
                    elif acao == 1:
                        if isinstance(item_selecionado, (Consumiveis, Aplicaveis)):
                            print(f'Você usou o(a) {item_selecionado.nome_item}.')
                            if place == "mão":
                                self.corpo["mão"]["objeto"] = None
                            else:
                                mochila = self.corpo["peito"]["costas"]
                                mochila.itens.remove(item_selecionado)
                            break
                        else:
                            print("Esse item não pode ser usado ou consumido.")
                    elif acao == 2:
                        if place == "mão":
                            print("Você já está segurando esse item.")
                        elif place == "mochila":
                            mochila = self.corpo["peito"]["costas"]
                            if self.getting_item_hands(item_selecionado) == True:
                                mochila.itens.remove(item_selecionado)
                                break
                        elif place == None:
                            if self.getting_item_hands(item_selecionado) == True:
                                break
                    elif acao == 3:
                        if place == "mão":
                            if self.equipping_item(item_selecionado) == True:
                                self.corpo["mão"]["objeto"]= None
                                break
                        elif place == "mochila":
                            if self.equipping_item(item_selecionado) == True:
                                mochila = self.corpo["peito"]["costas"]
                                mochila.itens.remove(item_selecionado)
                                break
                        elif place == None:
                            self.equipping_item(item_selecionado)
                            break
                    elif acao == 4:
                        if place == "mochila":
                            if self.taking_item_backpack(item_selecionado) == True:
                                break
                        elif place == "mão":
                            self.dropping_item_hands(item_selecionado)
                            break
                        elif place == None:
                            print("Item jogado fora.")
                            break
                    elif acao == 5:
                        if place == "mão":
                            guardando_item = self.dropping_item_hands()
                            if guardando_item != False:
                                if self.storing_item_backpack(guardando_item) == True:
                                    break
                                else:
                                    self.getting_item_hands(guardando_item, text=False)
                        elif place == "mochila":
                            print("O item já está na mochila.")
                        elif place == None:
                            if self.storing_item_backpack(item_selecionado) == True:
                                break

                    else:
                        print("Ação inválida.")
                    
                except ValueError:
                        print("Por favor, insira um número válido.")
            return
        else:
            print("Nenhum item foi selecionado ou o item não é válido.")
            return

    def looking_inventory(self, place):
        if place == "mochila":
            mochila = self.corpo["peito"]["costas"]
            if mochila == None:
                print("Você não está usando uma mochila para ver os itens.")

            elif mochila != None:
                if len(mochila.itens) == 0:
                    print("A mochila está vazia.")
                else:
                    while True:
                        try:
                            selecionando_item = int(input(f"Qual item você quer ver na mochila\n{self.corpo['peito']['costas'].show_itens()}\n[0] Sair\n>>> "))
                            quantidades_itens = len(mochila.itens)
                            if selecionando_item < 0 or selecionando_item > quantidades_itens:
                                print("Por favor, selecione um item válido na mochila.")
                            elif selecionando_item == 0:
                                print("Saindo da mochila.")
                                break
                            elif selecionando_item > 0 and selecionando_item <= quantidades_itens:
                                item_selecionado = mochila.itens[selecionando_item-1]
                                print(f'Você selecionou o(a) {item_selecionado.nome_item} da mochila\n status do item:\n{item_selecionado}')
                                self.action_with_item(item_selecionado, place)
                            
                        except ValueError:
                            print("Por favor, insira um número válido.")
        elif place == "mão":
            if self.corpo["mão"]["objeto"] != None:
                item_selecionado = self.corpo["mão"]["objeto"]
                print(f'Você está segurando o(a) {item_selecionado.nome_item}\n status do item:\n{item_selecionado}')
                self.action_with_item(item_selecionado, place)
            else:
                print("Você não está segurando nenhum objeto.")
        return
    
    def actions(self):
        while True:
            try:
                acao = int(input(f'O que você deseja fazer?\n[0] Sair\n[1] Ver inventário\n[2] Desequipar item\n>>> '))
                if acao == 0:
                    print("Saindo do menu de ações.")
                    break
                elif acao == 1:
                    while True:
                        try:
                            lugar = int(input(f'Onde você quer ver o inventário?\n[0] Voltar\n[1] Mochila\n[2] Mão\n>>> '))
                            if lugar == 0:
                                print("Voltando ao menu de ações.")
                                break
                            elif lugar == 1:
                                self.looking_inventory("mochila")
                            elif lugar == 2:
                                self.looking_inventory("mão")
                            else:
                                print("Lugar inválido.")
                        except ValueError:
                            print("Por favor, insira um número válido.")
                elif acao == 2:
                    while True:
                        try:
                            parte_corpo = int(input(f'Qual equipamento você deseja desequipar?\n[0] Voltar\n[1] Capacete\n[2] Colete\n[3] Luva\n[4] Calça\n[5] Bota\n[6] Mochila\n>>> '))
                            if parte_corpo == 0:
                                print("Voltando ao menu de ações.")
                                break
                            elif parte_corpo == 1:
                                item = self.unequipping_item("cabeça")
                                self.action_with_item(item or None)
                            elif parte_corpo == 2:
                                item = self.unequipping_item("peito")
                                self.action_with_item(item or None)
                            elif parte_corpo == 3:
                                item = self.unequipping_item("mão")
                                self.action_with_item(item or None)
                            elif parte_corpo == 4:
                                item = self.unequipping_item("perna")
                                self.action_with_item(item or None)
                            elif parte_corpo == 5:
                                item = self.unequipping_item("pés")
                                self.action_with_item(item or None)
                            elif parte_corpo == 6:
                                item = self.unequipping_item("costas")
                                self.action_with_item(item or None)
                            else:
                                print("Parte do corpo inválida.")
                        except ValueError:
                            print("Por favor, insira um número válido.")
                
            except ValueError:
                print("Por favor, insira um número válido.")
        return
    
player= pessoa("Jogador")