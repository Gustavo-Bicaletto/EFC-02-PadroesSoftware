from typing import List, Dict, Any

class RepositorioReservas:
    _instancia_unica = None

    def __new__(cls):
        if cls._instancia_unica is None:
            cls._instancia_unica = super(RepositorioReservas, cls).__new__(cls)
            cls._instancia_unica._inicializar_armazenamento()
        return cls._instancia_unica

    def _inicializar_armazenamento(self):
        self.reservas: List[Dict[str, Any]] = []
        self.proximo_codigo = 1

    def adicionar_reserva(self, dados_reserva: Dict[str, Any]) -> int:
        nova_reserva = dados_reserva.copy()
        nova_reserva['codigo'] = self.proximo_codigo
        self.reservas.append(nova_reserva)
        self.proximo_codigo += 1
        return nova_reserva['codigo']

    def buscar_reserva(self, codigo_reserva: int) -> Dict[str, Any] | None:
        for reserva in self.reservas:
            if reserva['codigo'] == codigo_reserva:
                return reserva
        return None

    def atualizar_reserva(self, codigo_reserva: int, atualizacoes: Dict[str, Any]) -> bool:
        reserva = self.buscar_reserva(codigo_reserva)
        if reserva is None:
            return False
        reserva.update(atualizacoes)
        return True

    def listar_todas_reservas(self) -> List[Dict[str, Any]]:
        return list(self.reservas)
