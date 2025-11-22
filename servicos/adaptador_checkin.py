from typing import Dict, Any


class ServicoCheckinExterno:
    def criar_entrada_hospede(self, dados_completos: Dict[str, Any]) -> Dict[str, Any]:
        print("[ServicoExterno] Processando entrada de hospede:", dados_completos)
        return {"protocolo_checkin": "CHK789012", "previsao_horas": 2}


class InterfaceCheckin:
    def realizar_checkin(self, codigo_reserva: int, dados_hospede: str) -> Dict[str, Any]:
        raise NotImplementedError


class AdaptadorCheckinExterno(InterfaceCheckin):
    def __init__(self, servico_externo: ServicoCheckinExterno):
        self.servico = servico_externo

    def realizar_checkin(self, codigo_reserva: int, dados_hospede: str) -> Dict[str, Any]:
        dados_completos = {
            "hospede": {"reserva_id": codigo_reserva, "informacoes": dados_hospede},
            "tipo_acomodacao": {"categoria": "standard"}
        }
        resultado = self.servico.criar_entrada_hospede(dados_completos)
        adaptado = {
            "codigo_reserva": codigo_reserva,
            "protocolo": resultado.get("protocolo_checkin"),
            "tempo_estimado_horas": resultado.get("previsao_horas")
        }
        print(f"[AdaptadorCheckin] Check-in adaptado para reserva #{codigo_reserva}: protocolo={adaptado['protocolo']}")
        return adaptado
