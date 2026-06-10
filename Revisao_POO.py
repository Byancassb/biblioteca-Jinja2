import time

class VeiculoAereo:
    def __init__(self, capacidade, motores, categoria):
        self.capacidade = capacidade
        self.motores = motores
        self.categoria = categoria

class Aeronave(VeiculoAereo):
    def __init__(self, modelo, registro, pax, propulsores, tipo):
        super().__init__(pax, propulsores, tipo)
        self.modelo = modelo
        self.id = registro
        
        self.status = {
            "combustivel_ok": False,
            "pax_a_bordo": False,
            "no_ar": False
        }

    def realizar_reabastecimento(self):
        print(f">>> {self.id}: Tanques cheios.")
        self.status["combustivel_ok"] = True

    def iniciar_embarque(self):
        print(f">>> {self.id}: Processando entrada de {self.capacidade} passageiros.")
        self.status["pax_a_bordo"] = True

    def executar_decolagem(self):
        if self.status["combustivel_ok"] and self.status["pax_a_bordo"]:
            print(f"Torre: {self.id} autorizado para decolagem. Subindo...")
            self.status["no_ar"] = True
            time.sleep(0.8)
        else:
            print(f"ALERTA {self.id}: Check-list incompleto para voo!")

    def manter_cruzeiro(self):
        if self.status["no_ar"]:
            print(f"Aeronave {self.id} estabilizada em altitude de cruzeiro.")

    def procedimento_pouso(self):
        if self.status["no_ar"]:
            print(f"Torre: {self.id} tocando a pista. Reduzindo velocidade.")
            self.status["no_ar"] = False
            time.sleep(0.4)

    def finalizar_desembarque(self):
        self.status["pax_a_bordo"] = False
        print(f"Aeronave {self.id}: Passageiros liberados.")

    def recolher_ao_hangar(self):
        print(f"Status Final: {self.modelo} ({self.id}) guardado com segurança.")
        print("." * 30)


if __name__ == "__main__":

    frota = [
        Aeronave("Airbus A320", "PR-GOL", 170, 2, "Comercial"),
        Aeronave("Piper Arrow", "PT-KDS", 4, 1, "Particular"),
        Aeronave("Gulfstream G650", "PS-JET", 15, 2, "Executivo")
    ]

    print("=== CONTROLE DE TRÁFEGO AÉREO ATIVO ===\n")

    for nave in frota:
        nave.realizar_reabastecimento()
        nave.iniciar_embarque()
        nave.executar_decolagem()
        nave.manter_cruzeiro()
        nave.procedimento_pouso()
        nave.finalizar_desembarque()
        nave.recolher_ao_hangar()

    print("Relatório: Fluxo de operações finalizado sem ocorrências.")