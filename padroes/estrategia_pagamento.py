from abc import ABC, abstractmethod


class MetodoPagamento(ABC):
    @abstractmethod
    def processar_pagamento(self, valor: float, informacoes: dict) -> bool:
        pass


class PagamentoPix(MetodoPagamento):
    def processar_pagamento(self, valor: float, informacoes: dict) -> bool:
        chave = informacoes.get("chave_pix")
        if not chave:
            print("[Pix] Erro: chave Pix nao informada.")
            return False
        print(f"[Pix] Pagamento de R$ {valor:.2f} processado via Pix (chave={chave}).")
        return True


class PagamentoCartao(MetodoPagamento):
    def processar_pagamento(self, valor: float, informacoes: dict) -> bool:
        numero_cartao = informacoes.get("numero_cartao", "")
        if len(numero_cartao) < 12:
            print("[Cartao] Erro: numero do cartao invalido.")
            return False
        print(f"[Cartao] Pagamento de R$ {valor:.2f} aprovado. Cartao final {numero_cartao[-4:]}.")
        return True


class PagamentoTransferencia(MetodoPagamento):
    def processar_pagamento(self, valor: float, informacoes: dict) -> bool:
        print(f"[Transferencia] Transferencia bancaria de R$ {valor:.2f} registrada. Aguardando confirmacao.")
        return True
