from typing import Protocol, List, Any, Dict


class Observador(Protocol):
    def atualizar(self, sujeito: "Reserva", evento: str) -> None:
        ...


class Reserva:
    def __init__(self, codigo_reserva: int, nome_hospede: str, detalhes: List[Dict[str, Any]]):
        self.codigo = codigo_reserva
        self.nome_hospede = nome_hospede
        self.detalhes = detalhes
        self.situacao = "Pendente"
        self._observadores: List[Observador] = []

    def registrar_observador(self, observador: Observador) -> None:
        if observador not in self._observadores:
            self._observadores.append(observador)

    def remover_observador(self, observador: Observador) -> None:
        if observador in self._observadores:
            self._observadores.remove(observador)

    def notificar_observadores(self, evento: str) -> None:
        for obs in list(self._observadores):
            try:
                obs.atualizar(self, evento)
            except Exception:
                pass

    def alterar_situacao(self, nova_situacao: str) -> None:
        self.situacao = nova_situacao
        self.notificar_observadores(evento=f"mudanca_situacao:{nova_situacao}")


class Hospede:
    def __init__(self, nome: str, contato: str):
        self.nome = nome
        self.contato = contato

    def atualizar(self, sujeito: Reserva, evento: str) -> None:
        print(f"[Notificacao para {self.nome}] Reserva #{sujeito.codigo} - situacao atual: {sujeito.situacao} (evento: {evento})")
