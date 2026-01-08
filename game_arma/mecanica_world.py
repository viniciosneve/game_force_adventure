import time
from itens.ferramentas import Ferramentas, Chave
from personagens.personagem import player
from collections import Counter

def repetidos_na_lista(mapa):
    quantidade = sum(lista.count("@") for lista in mapa[0].values())
    if quantidade == 0:
        piso_inicial = "piso1"
        local_inicial = 4
        mapa[0][piso_inicial][local_inicial] = "@"
    if quantidade > 1:
        for caractere in mapa[0].values():
            for index in range(len(caractere)):
                if caractere[index] == "@":
                    caractere[index] = " "
        time.sleep(1)
    return 

def looking_carcter(mapa):
    for piso in mapa:
        if "@" in mapa[piso]:
            localizacao= mapa[piso].index("@")
            return piso, localizacao
    return
    
def show_map(mapa):
    print("\n".join("".join(piso) for piso in list(mapa.values())))
    return
    
def mover(mapa, direcao, piso_atual, local_atual):
    movimentos = {
        "d": ("local", 0, 1),
        "a": ("local", 0, -1),
        "w": ("piso", -1, 0),
        "s": ("piso", 1, 0)
    }
    tipo_movimento, next_piso, next_local = movimentos[direcao]
    if tipo_movimento == "local":
        piso_destino = piso_atual
        local_destino = local_atual + next_local

    elif tipo_movimento == "piso":
        piso_numero = int(piso_atual.replace("piso", ""))
        piso_destino = "piso" + str(piso_numero + next_piso)
        local_destino = local_atual

    if local_destino < 0 or local_destino > len(mapa[0][piso_atual])-1 or piso_destino not in mapa[0]:
        return "next map"
        
    if piso_destino in mapa[0]:
        barreira = None
            
        destino = mapa[0][piso_destino][local_destino]
        if destino == " ":
            mapa[0][piso_atual][local_atual] = " "
            mapa[0][piso_destino][local_destino] = "@"

        elif destino == "|":
            for interacao in mapa[1]['interacoes']["Porta"]:
                if (piso_destino, local_destino) == interacao[2]:
                    print(interacao[0])
                    if interacao[1] == False:
                        print("A porta está trancada.")
                        barreira = interacao
                    else:
                        print("A porta está destrancada. Você pode passar.")
                        mapa[0][piso_atual][local_atual] = " "
                        if tipo_movimento == "piso":
                            if next_piso == -1:
                                next_piso = -2
                            elif next_piso == 1:
                                next_piso = 2
                            piso_destino = "piso" + str(piso_numero + next_piso)
                            mapa[0][piso_destino][local_destino] = "@"

                        elif tipo_movimento == "local":
                            print("Você passou pela porta")
                            if next_local == -1:
                                next_local = -2
                            elif next_local == 1:
                                next_local = 2
                            local_destino = local_atual + next_local
                            mapa[0][piso_destino][local_destino] = "@"
            time.sleep(1)

        for objeto in mapa[1]["interacoes"]:
            if objeto == "Chave":
                for chave in mapa[1]["interacoes"]["Chave"]:
                    if (piso_destino, local_destino) == chave.localizacao_do_item:
                        barreira = chave
                        print("Você encontrou uma chave!")
                        mapa[1]["interacoes"]["Chave"].remove(chave)
                        time.sleep(1)
    return barreira
    
def interacao(objeto, mapa= None):
    if type(objeto) == list: 
        if isinstance(player.corpo["mão"]["objeto"], Ferramentas):
            porta_selecionada = objeto[0].replace("porta ", "")
            if (# interação com porta
            player.corpo["mão"]["objeto"].nome_item == f"chave{porta_selecionada}"
            and player.corpo["mão"]["objeto"].usada == False
            and player.corpo["mão"]["objeto"].localizacao_de_uso == objeto[2]
            ):
                question= input("Deseja usar a chave para destrancar a porta? (s/n) ")
                if question.lower() == "s":
                    objeto[1] = True
                    player.corpo["mão"]["objeto"].usada = True
                    print("Porta destrancada!")
                    player.dropping_item_hands()
                elif question.lower() == "n":
                    print("Você decidiu não usar a chave.")
                else: print("Opção inválida.")
                time.sleep(1)
    elif isinstance(objeto, Chave):
        acao= player.getting_item_hands(objeto)
        if acao:
            mapa[0][objeto.localizacao_do_item[0]][objeto.localizacao_do_item[1]] = " "
        time.sleep(1)
    return