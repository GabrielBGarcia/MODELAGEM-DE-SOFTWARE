# Dicionário de Componentes – Plataforma de Reservas de Viagens e Hotéis

Descreve os componentes do diagrama (`componentes.puml`): a função de cada um, as interfaces que fornece e requer e o motivo de cada dependência.

- **Fornece:** interface que o componente implementa e oferece aos demais (pirulito).
- **Requer:** interface de que o componente precisa para funcionar (soquete).

---

## Pacote Frontend

### InterfaceWebCliente

**Função:** telas de busca, reserva, pagamento e "Minhas reservas", usadas por visitantes e clientes em navegadores de computador e celular (RNF04).

**Fornece:** nenhuma interface.

| Requer | Por que depende |
|--------|-----------------|
| IBusca | Para buscar voos e quartos e filtrar os resultados (UC01, UC02 e UC04). |
| IReserva | Para criar, listar e cancelar reservas e aplicar cupons (UC07, UC09, UC11 e UC12). |
| IAutenticacao | Para cadastrar o cliente, autenticá-lo e validar a sessão antes das operações protegidas (UC05, UC06 e RF06). |

### PortalDoParceiro

**Função:** telas usadas por hotéis e companhias aéreas para gerenciar ofertas e tarifas.

**Fornece:** nenhuma interface.

| Requer | Por que depende |
|--------|-----------------|
| IGestaoOfertas | Para salvar e desativar ofertas e salvar tarifas (UC13 e UC14). |
| IAutenticacao | Para autenticar o parceiro, pois o acesso ao portal exige login (UC06 e RF06). |

---

## Pacote Backend

### ModuloDeAutenticacao

**Função:** cadastro de clientes, login e validação de sessão.

| Fornece | Operações |
|---------|-----------|
| IAutenticacao | `cadastrar`, `autenticar`, `validarSessao` |

| Requer | Por que depende |
|--------|-----------------|
| IPersistencia | Para gravar novos clientes e consultar os dados de login de clientes e parceiros (UC05 e UC06). |

### MotorDeBusca

**Função:** executa as buscas de voos e quartos e aplica filtros e ordenação.

| Fornece | Operações |
|---------|-----------|
| IBusca | `buscarVoos`, `buscarQuartos`, `filtrarResultados` |

| Requer | Por que depende |
|--------|-----------------|
| IDisponibilidade | Para confirmar em tempo real, durante a busca, quais ofertas estão disponíveis (RF03 e RNF01). |
| IPersistencia | Para consultar os dados das ofertas e tarifas armazenadas na plataforma (UC01 e UC02). |

### ModuloDeDisponibilidade

**Função:** consulta o inventário dos parceiros em tempo real e controla o bloqueio temporário de 15 minutos (RN03).

**Porta:** `pInventario`, ponto de comunicação com a API de inventário do parceiro.

| Fornece | Operações |
|---------|-----------|
| IDisponibilidade | `consultarDisponibilidade`, `bloquearOferta`, `liberarBloqueio` |

| Requer | Por que depende |
|--------|-----------------|
| IInventarioParceiro | Para consultar e reservar o inventário no sistema do parceiro, onde está a disponibilidade real (UC03). |
| IPersistencia | Para registrar e consultar os dados usados no controle dos bloqueios temporários (RN03). |

### ModuloDeReservas

**Função:** cria, consulta e cancela reservas, aplica cupons e orquestra o pagamento e a emissão do voucher.

**Porta:** `pApiReservas`, ponto pelo qual a interface IReserva é oferecida ao Frontend.

| Fornece | Operações |
|---------|-----------|
| IReserva | `criarReserva`, `aplicarCupom`, `listarReservas`, `cancelarReserva` |

| Requer | Por que depende |
|--------|-----------------|
| IAutenticacao | Para validar a sessão do cliente, já que reservar e consultar reservas exigem autenticação (RF06). |
| IDisponibilidade | Para confirmar novamente a oferta no momento da reserva, bloqueá-la durante o pagamento e liberar o bloqueio se ele não for concluído (RNF01 e RN03). |
| IPagamento | Para cobrar a reserva e solicitar o estorno no cancelamento, quando houver valor a devolver (UC08 e UC12). |
| IVoucher | Para solicitar o voucher depois que o pagamento for aprovado (UC10 e RN04). |
| IPersistencia | Para gravar e consultar reservas e seus status, e consultar cupons e políticas de cancelamento (UC07, UC09, UC11 e UC12). |

### ModuloDePagamento

**Função:** integra a plataforma ao gateway para autorizar pagamentos e realizar estornos. Os dados de cartão não são armazenados (RNF02).

**Porta:** `pGateway`, ponto de comunicação com o gateway de pagamento.

| Fornece | Operações |
|---------|-----------|
| IPagamento | `pagar`, `estornar` |

| Requer | Por que depende |
|--------|-----------------|
| IGatewayPagamento | Porque a autorização das cobranças e os estornos são feitos pelo serviço externo de pagamento (RF08 e RF12). |

### GeradorDeVouchers

**Função:** gera o voucher da reserva confirmada e solicita seu envio por e-mail.

**Porta:** `pEmail`, ponto de comunicação com o serviço de e-mail.

| Fornece | Operações |
|---------|-----------|
| IVoucher | `emitirVoucher` |

| Requer | Por que depende |
|--------|-----------------|
| IEnvioEmail | Para enviar o voucher ao e-mail do cliente (RF10). |
| IPersistencia | Para consultar os dados da reserva e salvar o voucher associado a ela (UC10). |

### ModuloDeParceiros

**Função:** aplica as regras de negócio das ofertas e tarifas cadastradas pelos parceiros.

| Fornece | Operações |
|---------|-----------|
| IGestaoOfertas | `salvarOferta`, `desativarOferta`, `salvarTarifa` |

| Requer | Por que depende |
|--------|-----------------|
| IAutenticacao | Para validar a sessão do parceiro antes de permitir alterações (RF06). |
| IPersistencia | Para gravar e consultar ofertas, tarifas e políticas de cancelamento (UC13 e UC14). |

---

## Pacote Dados

### BancoDeDados

**Função:** armazena clientes, parceiros, ofertas, tarifas, reservas e vouchers.

| Fornece | Operações |
|---------|-----------|
| IPersistencia | `ler`, `gravar` |

**Requer:** nenhuma interface.

---

## Pacote Serviços Externos

### GatewayDePagamento

**Função:** serviço externo que autoriza pagamentos e realiza estornos.

| Fornece | Operações |
|---------|-----------|
| IGatewayPagamento (API externa) | `autorizar`, `estornar` |

**Requer:** nenhuma interface representada no diagrama.

### APIInventarioParceiro

**Função:** API dos sistemas de hotéis e companhias aéreas, que dá acesso ao inventário de quartos e assentos.

| Fornece | Operações |
|---------|-----------|
| IInventarioParceiro (API externa) | `consultarInventario`, `reservarInventario` |

**Requer:** nenhuma interface representada no diagrama.

### ServicoDeEmail

**Função:** serviço externo de envio de e-mails.

| Fornece | Operações |
|---------|-----------|
| IEnvioEmail (API externa) | `enviarEmail` |

**Requer:** nenhuma interface representada no diagrama.
