class Inimigo:
    def __init__(self, vida_maxima, energia_maxima):
        self.vida_maxima= vida_maxima
        self.vida_atual= vida_maxima
        self.energia_maxima= energia_maxima
        self.energia_atual= energia_maxima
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

class Andarilho(Inimigo):
    def __init__(self):
        super().__init__(vida_maxima= 50, energia_maxima= 30)
        self.nome= "Andarilho"
        self.ataque= 5
        self.defesa= 2
        self.velocidade= 0.8
        self.movimento = None

    def looking_for(self, mapa, alvo):
        for piso in mapa:
            for local in range(len(mapa[piso])-1):
                if mapa[piso][local] == alvo or mapa[piso][local] in alvo:
                    match mapa[piso][local]:
                        case ">":
                            return piso, local, ">"
                        case "<":
                            return piso, local, "<"
                        case "^":
                            return piso, local, "^"
                        case "v":
                            return piso, local, "v"
                    return piso, local
    
    def mover_andarilho(self, mapa, coordenadas):
        #por enquanto os andarilhos não devem colidir com paredes ou qualquer outra coisa
        piso_atual_seta, local_atual_seta, direcao_seta= self.looking_for(mapa, (">", "<", "^", "v"))
        movimentos= {
            "^": ("piso", -1, 0),
            "v": ("piso", 1, 0),
            "<": ("local", 0, -1),
            ">": ("local", 0, 1),
        }
        tipo_movimento, next_piso, next_local = movimentos[direcao_seta]
        if tipo_movimento == "local":
            piso_destino_seta = piso_atual_seta
            local_destino_seta = local_atual_seta + next_local

        elif tipo_movimento == "piso":
            piso_numero_seta = int(piso_atual_seta.replace("piso", ""))
            piso_destino_seta = "piso" + str(piso_numero_seta + next_piso)
            local_destino_seta = local_atual_seta
            
        def mover(nova_direcao, piso_atual_seta, local_atual_seta, piso_destino_seta, local_destino_seta):
            mapa[piso_atual_seta][local_atual_seta] = " "
            mapa[piso_destino_seta][local_destino_seta] = nova_direcao
            return
        
        if mapa[piso_destino_seta][local_destino_seta] == "@":
            print("Você foi visto")
            return False
        if mapa[piso_destino_seta][local_destino_seta] == " ":
            if (piso_atual_seta, local_atual_seta) == coordenadas[0]:
                self.movimento= ">"
            elif (piso_atual_seta, local_atual_seta) == coordenadas[1]:
                self.movimento= ">"
            elif (piso_atual_seta, local_atual_seta) == coordenadas[2]:
                self.movimento= "v"
            elif (piso_atual_seta, local_atual_seta) == coordenadas[3]:
                self.movimento= "<"
            elif (piso_atual_seta, local_atual_seta) == coordenadas[4]:
                self.movimento= "^"
        
        return mover(self.movimento, piso_atual_seta, local_atual_seta, piso_destino_seta, local_destino_seta)
        
        