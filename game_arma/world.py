from personagens.personagem import player
from personagens.inimigo import Andarilho
from itens.base_item import *
from itens.ferramentas import *
from itens.equipamentos import *
from mecanica_world import looking_carcter, show_map, interacao, mover, repetidos_na_lista
import keyboard, threading
import time
import os

def tecla_pressionada():
    global botao_pressed
    while True:
        botao_pressed= keyboard.read_key()


chave_mapa1= Chave("chaveA1", False, ("piso7", 1), ("piso4", 6))

chave_mapa2_B1= Chave("chaveB1", False, ("piso4", 1), ("piso2", 2))
chave_mapa2_B2= Chave("chaveB2", False, ("piso7", 11), ("piso7", 3))

chave_mapa3_C1= Chave("chaveC1", False, ("piso4", 10), ("piso5", 5))

    
mapas= {
    "mapa1":[{
        "piso1": ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#"],
        "piso2": ["#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
        "piso3": ["#", " ", " ", "#", "#", "#", "#", "#", "#", "#", " ", " ", " ", "#"],
        "piso4": ["#", " ", " ", "#", " ", " ", "|", "@", " ", "#", " ", " ", " ", "#"],
        "piso5": ["#", " ", " ", "#", " ", " ", "#", " ", " ", "#", "#", " ", " ", "#"],
        "piso6": ["#", " ", " ", "#", " ", " ", "#", " ", " ", " ", " ", " ", " ", "#"],
        "piso7": ["#", "*", " ", "#", " ", " ", "#", " ", " ", " ", " ", " ", " ", "#"],
        "piso8": ["#", "#", "#", "#", " ", "#", "#", "#", "#", "#", "#", "#", "#", "#"],
            },
        {"interacoes": {"Chave" : [chave_mapa1], "Porta" : [["porta A1", False, ("piso4", 6)]]}}
    ],
    "mapa2": [{
        "piso1": ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#"],
        "piso2": [" ", " ", "|", " ", "@", " ", " ", " ", " ", " ", " ", " ", "#"],
        "piso3": ["#", "#", "#", "#", "#", " ", " ", "#", "#", "#", "#", "#", "#"],
        "piso4": ["#", "*", " ", "#", " ", " ", ">", " ", " ", " ", " ", " ", "#"],
        "piso5": ["#", " ", " ", "#", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
        "piso6": ["#", " ", " ", "#", " ", " ", " ", " ", " ", " ", " ", " ", "#"],
        "piso7": ["#", " ", " ", "|", " ", " ", " ", " ", " ", " ", " ", "*", "#"],
        "piso8": ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#"],
        },
        {"interacoes": {"Chave" : [chave_mapa2_B1, chave_mapa2_B2], "Porta" : [["porta B1", False, ("piso2", 2)] , ["porta B2", False, ("piso7", 3)]], "inimigo":[Andarilho()]}}
    ],
    "mapa3": [{
        "piso1": ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#"],
        "piso2": ["#", "*", " ", " ", " ", " ", " ", " ", "*", " ", " ", "@", "#"],
        "piso3": ["#", " ", "#", "#", "#", "#", "#", "#", "#", "#", "#", " ", "#"],
        "piso4": ["#", " ", "#", " ", " ", " ", " ", " ", " ", "#", "*", "#"],
        "piso5": ["#", " ", "#", " ", "#", "|", "#", "#", " ", "#", " ", "#"],
        "piso6": ["#", " ", "#", " ", "#", " ", "#", "*", " ", "#", " ", "#"],
        "piso7": ["#", "*", " ", " ", "#", " ", "#", " ", " ", " ", " ", "#"],
        "piso8": ["#", "#", "#", "#", "#", " ", "#", "#", "#", "#", "#", "#", "#"],
        },
        {"interacoes": {"Chave" : [chave_mapa3_C1], "Porta" : [["porta C1", False, ("piso5", 5)]], "equipamento": [[capacetes["capacete_couro_1"], ("piso2", 8)], [coletes["colete_couro_1"], ("piso2", 1)], [calcas["calca_couro_1"], ("piso7", 1)], [botas["bota_couro_1"], ("piso6", 7)]]}}
    ]
}

numero_mapa_atual= 1
nome_mapa = "mapa1"
mapa_atual= mapas[nome_mapa]
botao_pressed= None
    
while True:
    os.system('cls' if os.name == 'nt' else 'clear')
        
    piso_atual, local_atual= looking_carcter(mapa_atual[0])
    show_map(mapa_atual[0])
        
    threading.Thread(target=tecla_pressionada, daemon=True).start()

    repetidos_na_lista(mapa_atual)

    if keyboard.is_pressed("p"):
        if numero_mapa_atual >= 3:
            pass
    
    if keyboard.is_pressed("w") or keyboard.is_pressed('a') or keyboard.is_pressed('s') or keyboard.is_pressed('d'):
        interacao_mapa= mover(mapa_atual, botao_pressed, piso_atual, local_atual)

        if interacao_mapa == "next map":
            numero_mapa_atual = int(nome_mapa.replace("mapa", ""))
            mapa_atual = mapas["mapa"+str(numero_mapa_atual+1)]

        elif type(interacao_mapa) == list:
            if interacao_mapa[1] == False:
                interacao(interacao_mapa)
                keyboard.read_event()

        elif isinstance(interacao_mapa, Chave):
            interacao(interacao_mapa, mapa_atual)
            time.sleep(1)
            keyboard.read_event()
        
    if "inimigo" in mapa_atual[1]['interacoes']:
        for inimigo in mapa_atual[1]['interacoes']["inimigo"]:
            if isinstance(inimigo, Andarilho):
                if inimigo.mover_andarilho(mapa_atual[0], [("piso4", 6), ("piso5", 6), ("piso4", 8), ("piso5", 9), ("piso6", 7)]) == False:
                    mapa_atual[0][piso_atual][local_atual]= " "
                    mapa_atual[0]["piso2"][4]= "@"
                    time.sleep(1)
                    keyboard.read_event() 
                
    
    time.sleep(0.1)

