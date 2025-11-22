# Sistema de Gerenciamento de Reservas Hoteleiras

## Visao Geral
Sistema que demonstra a aplicacao pratica de 4 padroes de projeto em um contexto de reservas de hotel:
- **Singleton** (padroes/repositorio_unico.py) - gerenciamento centralizado das reservas
- **Strategy** (padroes/estrategia_pagamento.py) - processamento flexivel de pagamentos (Pix, Cartao, Transferencia)
- **Observer** (padroes/notificador_observador.py) - sistema de notificacoes automaticas para hospedes
- **Adapter** (servicos/adaptador_checkin.py) - integracao com sistema externo de check-in

## Estrutura do Projeto
```
EFC-02-Arquitetura/
├── padroes/
│   ├── repositorio_unico.py
│   ├── estrategia_pagamento.py
│   └── notificador_observador.py
├── servicos/
│   └── adaptador_checkin.py
├── principal.py
├── README.md
└── RESUMO.md
```

## Requisitos
- Python 3.8 ou superior
- Nenhuma biblioteca externa necessaria

## Como Executar
1. Navegue ate o diretorio do projeto
2. Execute o arquivo principal:
```bash
python principal.py
```

## Padroes Implementados

### 1. Singleton
Localizado em `padroes/repositorio_unico.py`, a classe `RepositorioReservas` garante que exista apenas uma instancia do repositorio de dados, fornecendo acesso centralizado a todas as reservas do sistema.

### 2. Strategy
Implementado em `padroes/estrategia_pagamento.py`, permite a selecao dinamica de diferentes metodos de pagamento (Pix, Cartao, Transferencia) sem alterar a estrutura do codigo cliente.

### 3. Observer
Presente em `padroes/notificador_observador.py`, possibilita que hospedes sejam notificados automaticamente quando o status de suas reservas e alterado, mantendo todos os interessados informados.

### 4. Adapter
Desenvolvido em `servicos/adaptador_checkin.py`, adapta a interface de um sistema externo de check-in para o formato esperado pelo sistema interno, permitindo integracao transparente.

