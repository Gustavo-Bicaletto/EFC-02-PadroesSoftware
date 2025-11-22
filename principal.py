from padroes.repositorio_unico import RepositorioReservas
from padroes.estrategia_pagamento import PagamentoPix, PagamentoCartao, PagamentoTransferencia, MetodoPagamento
from padroes.notificador_observador import Reserva, Hospede
from servicos.adaptador_checkin import ServicoCheckinExterno, AdaptadorCheckinExterno

def simular_fluxo_reserva():
    repositorio = RepositorioReservas()

    dados_reserva = {
        "nome_hospede": "Maria Silva",
        "itens_reserva": [{"tipo": "Quarto Duplo", "quantidade": 1, "valor_diaria": 250.0}],
        "valor_total": 250.0,
        "situacao": "Pendente"
    }
    codigo = repositorio.adicionar_reserva(dados_reserva)
    print(f"Reserva criada com codigo {codigo}.")

    reserva_obj = Reserva(codigo_reserva=codigo, nome_hospede=dados_reserva["nome_hospede"], detalhes=dados_reserva["itens_reserva"])
    hospede = Hospede(nome="Maria Silva", contato="maria.silva@email.com")
    contato_recepcao = Hospede(nome="Recepcao", contato="recepcao@hotel.com")

    reserva_obj.registrar_observador(hospede)
    reserva_obj.registrar_observador(contato_recepcao)

    metodo: MetodoPagamento = PagamentoPix()
    sucesso = metodo.processar_pagamento(valor=dados_reserva["valor_total"], informacoes={"chave_pix": "maria@pix"})

    if sucesso:
        repositorio.atualizar_reserva(codigo, {"situacao": "Confirmada"})
        reserva_obj.alterar_situacao("Confirmada")

    servico_externo = ServicoCheckinExterno()
    adaptador_checkin = AdaptadorCheckinExterno(servico_externo)

    info_checkin = adaptador_checkin.realizar_checkin(codigo_reserva=codigo, dados_hospede="Maria Silva - CPF 123.456.789-00")
    repositorio.atualizar_reserva(codigo, {"checkin": info_checkin})
    reserva_obj.alterar_situacao("Aguardando chegada")

    reserva_obj.alterar_situacao("Hospede presente")
    reserva_obj.alterar_situacao("Check-in realizado")

    print("\nReservas armazenadas no repositorio:")
    for r in repositorio.listar_todas_reservas():
        print(r)


if __name__ == "__main__":
    simular_fluxo_reserva()
