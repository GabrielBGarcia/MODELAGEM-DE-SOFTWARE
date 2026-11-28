# Especificação dos Casos de Uso – Plataforma de Reservas de Viagens e Hotéis

  

---

  

### UC01 – Buscar Passagens Aéreas

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Buscar Passagens Aéreas |

| **Atores envolvidos** | Visitante |

| **Descrição** | Permite que o visitante busque passagens aéreas disponíveis informando origem, destino, data de ida, data de volta (opcional) e número de passageiros. |

| **Pré-condições** | O usuário acessou a plataforma pela interface web. |

  

**Fluxo principal**

1. O Visitante seleciona a opção de busca de passagens aéreas.

2. O Visitante informa origem, destino, data de ida, data de volta (opcional) e número de passageiros (de 1 a 9).

3. O sistema valida os campos informados e verifica se a data de volta é igual ou posterior à data de ida.

4. O sistema executa **UC03 – Verificar Disponibilidade**(incluso) para consultar os voos disponíveis em tempo real junto às companhias aéreas parceiras.

5. O sistema exibe os voos disponíveis com horários, número de escalas e preços.

6. Opcionalmente, o Visitante pode acionar **UC04 – Filtrar Resultados** (extensão) para filtrar ou ordenar os resultados exibidos.

  

**Fluxos alternativos / exceção**

- **A1 – Busca somente de ida:** O Visitante não informa data de volta e o sistema realiza a busca considerando apenas o trecho de ida.

- **E1 – Número de passageiros inválido (RN01):** Se o número de passageiros for menor que 1 ou maior que 9, o sistema exibe mensagem de erro e solicita a correção.

- **E2 – Data de volta inválida (RN02):** Se a data de volta for anterior à data de ida, o sistema exibe mensagem de erro e impede o envio da busca.

- **E3 – Nenhum voo encontrado:** Caso não existam voos disponíveis para os critérios informados, o sistema informa ao Visitante e sugere alterar datas ou parâmetros.

  

---

  

### UC02 – Buscar Quartos de Hotel

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Buscar Quartos de Hotel |

| **Atores envolvidos** | Visitante |

| **Descrição** | Permite que o visitante busque quartos de hotel disponíveis informando destino, data de check-in, data de check-out e número de hóspedes. |

| **Pré-condições** | O usuário acessou a plataforma pela interface web. |

  

**Fluxo principal**

1. O Visitante seleciona a opção de busca de hotéis.

2. O Visitante informa destino, data de check-in, data de check-out e número de hóspedes.

3. O sistema valida os campos informados e verifica se a data de check-out é posterior à data de check-in (RN02).

4. O sistema executa **UC03 – Verificar Disponibilidade** (incluso) para consultar os quartos disponíveis em tempo real junto aos hotéis parceiros.

5. O sistema exibe os hotéis e quartos disponíveis com avaliação, localização e diárias.

6. Opcionalmente, o Visitante pode acionar **UC04 – Filtrar Resultados** (extensão) para filtrar ou ordenar os resultados exibidos.

  

**Fluxos alternativos / exceção**

- **E1 – Datas inválidas (RN02):** Se a data de check-out for igual ou anterior à data de check-in, o sistema exibe mensagem de erro e solicita nova seleção de datas.

- **E2 – Campos obrigatórios não preenchidos:** Se o destino ou o número de hóspedes não forem informados, o sistema destaca os campos pendentes.

- **E3 – Nenhum quarto encontrado:** Caso não haja disponibilidade para o período e destino informados, o sistema exibe aviso sugerindo alterar as datas ou o número de hóspedes.

  

---

  

### UC03 – Verificar Disponibilidade

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Verificar Disponibilidade |

| **Atores envolvidos** | Sistema de Inventário do Parceiro |

| **Descrição** | Consulta em tempo real o sistema externo do hotel ou da companhia aérea para confirmar se ainda há assentos ou quartos livres no momento da busca ou da reserva. |

| **Pré-condições** | Uma busca ou uma tentativa de reserva foi iniciada com parâmetros válidos. |

  

**Fluxo principal**

1. O sistema envia uma requisição HTTPS ao **Sistema de Inventário do Parceiro** com os dados da oferta ou dos critérios de busca.

2. O **Sistema de Inventário do Parceiro** consulta seu inventário atual e retorna a quantidade de assentos ou quartos disponíveis e os valores atualizados.

3. O sistema recebe a resposta e repassa a disponibilidade atualizada para o caso de uso chamador (UC01, UC02 ou UC07).

  

**Fluxos alternativos / exceção**

- **A1 – Bloqueio temporário na reserva (RN03):** Quando acionado a partir de **UC07 – Realizar Reserva**, além de confirmar a disponibilidade, o sistema solicita o bloqueio temporário da oferta por 15 minutos durante o pagamento.

- **E1 – Inventário esgotado:** Se o parceiro informar que não há mais vagas ou assentos disponíveis, o sistema sinaliza a indisponibilidade ao caso de uso chamador.

- **E2 – Sistema do parceiro indisponível ou tempo esgotado:** Se o Sistema de Inventário do Parceiro não responder ou retornar erro, o sistema registra a falha e informa que não foi possível verificar a disponibilidade daquela oferta no momento.

  

---

  

### UC04 – Filtrar Resultados

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Filtrar Resultados |

| **Atores envolvidos** | Visitante |

| **Descrição** | Permite ao visitante aplicar filtros e critérios de ordenação aos resultados retornados por uma busca de voos ou hotéis (extensão de caso de uso 1 e 2). |

| **Pré-condições** | O Visitante realizou uma busca (UC01 ou UC02) e há resultados exibidos na tela. |

  

**Fluxo principal**

1. O Visitante seleciona os filtros desejados (preço, horário, avaliação ou número de escalas, conforme RF04) e/ou o critério de ordenação.

2. O sistema aplica os filtros e a ordenação sobre os resultados da busca atual.

3. O sistema atualiza a listagem na tela exibindo apenas as ofertas compatíveis na ordem escolhida.

  

**Fluxos alternativos / exceção**

- **A1 – Limpar filtros:** O Visitante limpa os filtros aplicados e o sistema volta a exibir todos os resultados originais da busca.

- **E1 – Nenhum resultado após filtragem:** Caso nenhuma oferta atenda à combinação de filtros escolhida, o sistema exibe aviso informando que não há correspondências e sugere remover ou ajustar os filtros.

  

---

  

### UC05 – Cadastrar Cliente

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Cadastrar Cliente |

| **Atores envolvidos** | Visitante |

| **Descrição** | Permite que um visitante crie uma conta de cliente na plataforma para poder realizar e gerenciar reservas. |

| **Pré-condições** | O usuário acessou a tela de cadastro na plataforma e não possui conta com o e-mail informado. |

  

**Fluxo principal**

1. O Visitante seleciona a opção de criar conta.

2. O Visitante informa seus dados cadastrais (nome, e-mail, documento, telefone e senha).

3. O sistema valida o formato dos dados e verifica se o e-mail já não está cadastrado.

4. O sistema registra o novo cliente no banco de dados com a senha protegida e trafegada via HTTPS.

5. O sistema confirma a criação da conta e libera o acesso do usuário como Cliente.

  

**Fluxos alternativos / exceção**

- **E1 – E-mail já cadastrado:** Se já existir uma conta com o e-mail informado, o sistema bloqueia o cadastro e orienta o usuário a fazer login ou recuperar a senha.

- **E2 – Dados inválidos ou incompletos:** Se algum campo obrigatório estiver vazio, com formato inválido ou a senha não atender aos critérios mínimos, o sistema exibe mensagem de erro indicando os campos a corrigir.

  

---

  

### UC06 – Autenticar Usuário

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Autenticar Usuário |

| **Atores envolvidos** | Cliente, Parceiro |

| **Descrição** | Valida as credenciais (login e senha) de clientes e parceiros antes de permitir operações protegidas, como reservar, consultar reservas ou acessar o portal do parceiro. |

| **Pré-condições** | O usuário possui um cadastro prévio ativo como Cliente ou Parceiro. |

  

**Fluxo principal**

1. O usuário (Cliente ou Parceiro) informa seu login (e-mail) e senha, ou o sistema solicita a autenticação ao iniciar uma operação protegida (como UC07, UC11, UC13 ou UC14).

2. O sistema envia as credenciais via HTTPS para validação.

3. O sistema verifica as credenciais no banco de dados e confirma a identidade e o perfil do usuário (Cliente ou Parceiro).

4. O sistema inicia ou valida a sessão autenticada e redireciona o usuário para a operação solicitada.

  

**Fluxos alternativos / exceção**

- **A1 – Sessão já ativa:** Se o usuário já possuir uma sessão válida, o sistema valida a sessão automaticamente e prossegue sem exigir novo login.

- **E1 – Credenciais inválidas:** Se o login ou a senha estiverem incorretos, o sistema exibe mensagem de erro genérica e solicita nova tentativa.

- **E2 – Usuário não autenticado tentando acessar área restrita:** Se um Visitante tentar acessar uma funcionalidade protegida (RF06), o sistema interrompe a ação e exige a autenticação (ou direciona para **UC05 – Cadastrar Cliente**).

  

---

  

### UC07 – Realizar Reserva

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Realizar Reserva |

| **Atores envolvidos** | Cliente |

| **Descrição** | Permite que um cliente autenticado realize a reserva de uma passagem aérea ou de um quarto de hotel, informando os dados dos passageiros ou hóspedes, confirmando a disponibilidade, efetuando o pagamento e recebendo o voucher. |

| **Pré-condições** | O usuário selecionou uma reserva válida na busca. |

  

**Fluxo principal**

1. O sistema executa **UC06 – Autenticar Usuário** (incluso) para garantir que o usuário está autenticado como Cliente .

2. O Cliente informa os dados dos passageiros ou hóspedes da reserva.

3. Opcionalmente, o Cliente aciona **UC09 – Aplicar Cupom de Desconto** (extensão) para aplicar um cupom ao valor total.

4. O sistema executa **UC03 – Verificar Disponibilidade** (incluso) para confirmar em tempo real junto ao parceiro se a oferta continua disponível.

5. O sistema realiza o bloqueio temporário da oferta por **15 minutos** (RN03) e registra a reserva com status pendente.

6. O sistema executa **UC08 – Processar Pagamento** (incluso) para cobrar o valor da reserva.

7. Com o pagamento aprovado, o sistema confirma a reserva no banco de dados e executa **UC10 – Emitir Voucher** (incluso, conforme RN04).

  

**Fluxos alternativos / exceção**

- **E1 – Oferta indisponível no momento da reserva:** Se na etapa 4 o parceiro informar que não há mais disponibilidade, o sistema interrompe a reserva e orienta o Cliente a escolher outra oferta.

- **E2 – Tempo de bloqueio expirado (RN03):** Se o pagamento não for concluído em até 15 minutos, o sistema libera o bloqueio temporário do inventário e cancela a reserva pendente.

- **E3 – Falha no pagamento:** Se o pagamento for recusado em UC08, o sistema informa o Cliente, permitindo nova tentativa dentro dos 15 minutos ou o cancelamento com liberação do bloqueio.

  

---

  

### UC08 – Processar Pagamento

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Processar Pagamento |

| **Atores envolvidos** | Gateway de Pagamento |

| **Descrição** | Envia os dados de pagamento da reserva ao gateway externo via HTTPS e recebe a confirmação ou recusa da transação, sem armazenar dados de cartão na plataforma. |

| **Pré-condições** | Uma reserva foi iniciada em UC07 e a oferta encontra-se bloqueada temporariamente (RN03). |

  

**Fluxo principal**

1. O Cliente informa os dados de pagamento (cartão ou meio aceito) na interface da plataforma.

2. O sistema encaminha os dados diretamente ao **Gateway de Pagamento** via HTTPS , sem armazenar dados do cartão na plataforma.

3. O **Gateway de Pagamento** processa a cobrança e retorna a autorização da transação.

4. O sistema registra a aprovação do pagamento (sem os dados sensíveis do cartão) e retorna o sucesso para **UC07 – Realizar Reserva**.

  

**Fluxos alternativos / exceção**

- **E1 – Pagamento recusado:** Se o Gateway de Pagamento recusar a transação (saldo insuficiente, dados inválidos ou bloqueio), o sistema notifica a recusa ao caso de uso chamador.

- **E2 – Indisponibilidade do gateway:** Se o Gateway de Pagamento não responder ou ocorrer erro de comunicação, o sistema informa a falha temporária sem confirmar a reserva.

  

---

  

### UC09 – Aplicar Cupom de Desconto

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Aplicar Cupom de Desconto |

| **Atores envolvidos** | Cliente |

| **Descrição** | Permite que o cliente aplique um cupom promocional válido para obter desconto no valor da reserva (estende caso de uso 7). |

| **Pré-condições** | O Cliente está na etapa de preenchimento/revisão de **UC07 – Realizar Reserva** e ainda não aplicou nenhum cupom nesta reserva (RN06). |

  

**Fluxo principal**

1. O Cliente informa o código do cupom de desconto.

2. O sistema consulta o banco de dados para verificar se o cupom existe, está dentro do prazo de validade e ainda não foi utilizado nesta reserva (RN06).

3. O sistema calcula o desconto, atualiza o valor total da reserva e exibe o novo valor ao Cliente.

  

**Fluxos alternativos / exceção**

- **E1 – Cupom inválido ou expirado (RN06):** Se o código não existir ou estiver fora da validade, o sistema exibe mensagem informando que o cupom não pode ser aplicado e mantém o valor original.

- **E2 – Cupom já utilizado na reserva (RN06):** Se o Cliente tentar aplicar mais de um cupom na mesma reserva, o sistema impede a ação e informa que apenas um cupom por reserva é permitido.

  

---

  

### UC10 – Emitir Voucher

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Emitir Voucher |

| **Atores envolvidos** | Serviço de E-mail |

| **Descrição** | Gera o voucher de confirmação da reserva após a aprovação do pagamento e solicita seu envio por e-mail ao cliente. |

| **Pré-condições** | A reserva está confirmada e o pagamento foi aprovado (RN04). |

  

**Fluxo principal**

1. O sistema gera o voucher com o código da reserva, dados dos passageiros/hóspedes, detalhes do voo ou hospedagem e política de cancelamento.

2. O sistema salva o voucher associado à reserva no banco de dados.

3. O sistema aciona o **Serviço de E-mail** enviando o voucher para o endereço cadastrado do Cliente.

4. O **Serviço de E-mail** confirma o despacho da mensagem e o sistema disponibiliza o voucher também na área de reservas do Cliente.

  

**Fluxos alternativos / exceção**

- **E1 – Falha no envio de e-mail:** Se o Serviço de E-mail retornar erro no envio, o sistema registra a falha para reenvio automático posterior, mantendo o voucher disponível para consulta em **UC11 – Consultar Reservas**.

  

---

  

### UC11 – Consultar Reservas

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Consultar Reservas |

| **Atores envolvidos** | Cliente |

| **Descrição** | Permite que o cliente autenticado visualize suas reservas realizadas, seus respectivos status e detalhes. |

| **Pré-condições** | O usuário acessou a seção "Minhas reservas" na interface web. |

  

**Fluxo principal**

1. O sistema executa **UC06 – Autenticar Usuário** (incluso) para validar a sessão do Cliente (RF06).

2. O sistema consulta no banco de dados as reservas associadas ao Cliente.

3. O sistema exibe a lista de reservas com código, datas, oferta contratada, status (confirmada, pendente ou cancelada) e acesso ao voucher.

4. Opcionalmente, a partir de uma reserva listada, o Cliente pode acionar **UC12 – Cancelar Reserva** (extensão).

  

**Fluxos alternativos / exceção**

- **A1 – Nenhuma reserva encontrada:** Caso o Cliente ainda não possua reservas cadastradas, o sistema exibe uma mensagem informativa na tela.

  

---

  

### UC12 – Cancelar Reserva

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Cancelar Reserva |

| **Atores envolvidos** | Cliente, Gateway de Pagamento |

| **Descrição** | Permite que o cliente cancele uma reserva existente e receba o estorno calculado conforme a política da tarifa (estende caso de uso 11). |

| **Pré-condições** | O Cliente visualiza uma reserva ativa em **UC11 – Consultar Reservas**. |

  

**Fluxo principal**

1. O Cliente seleciona a reserva que deseja cancelar e clica em cancelar.

2. O sistema verifica a política de cancelamento da tarifa cadastrada para aquela oferta (RN05) e exibe o valor previsto de estorno (total, parcial ou sem reembolso).

3. O Cliente confirma o cancelamento.

4. Quando houver valor a restituir, o sistema envia a solicitação de estorno ao **Gateway de Pagamento** via HTTPS.

5. O **Gateway de Pagamento** confirma o estorno, e o sistema atualiza o status da reserva para cancelada no banco de dados e notifica o Cliente.

  

**Fluxos alternativos / exceção**

- **A1 – Desistência do cancelamento:** Na etapa 3, caso o Cliente não concorde com a política/valor de estorno e desista, a reserva permanece ativa.

- **A2 – Tarifa não reembolsável (RN05):** Se a política da tarifa não prever reembolso, o sistema informa que não haverá estorno e, após confirmação do Cliente, cancela a reserva sem acionar o Gateway de Pagamento.

- **E1 – Falha no gateway ao estornar:** Se o Gateway de Pagamento falhar ao processar o estorno, o sistema informa o erro ao Cliente e registra a pendência para reprocessamento.

  

---

  

### UC13 – Gerenciar Ofertas

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Gerenciar Ofertas |

| **Atores envolvidos** | Parceiro (Hotel Parceiro ou Companhia Aérea Parceira) |

| **Descrição** | Permite que parceiros autenticados cadastrem, editem e desativem suas ofertas de quartos de hotel ou voos no portal do parceiro. |

| **Pré-condições** | O usuário(Parceiro) acessou o Portal do Parceiro. |

  

**Fluxo principal**

1. O sistema executa **UC06 – Autenticar Usuário** (incluso) para validar o acesso do Parceiro (RF06).

2. O Parceiro visualiza suas ofertas cadastradas e escolhe cadastrar uma nova oferta, editar uma existente ou desativar uma oferta.

3. O Parceiro preenche ou altera os dados da oferta (quarto ou voo, datas/rotas e detalhes).

4. O sistema valida os dados informados e grava as alterações no banco de dados.

5. O sistema confirma a atualização e exibe a lista de ofertas atualizada.

  

**Fluxos alternativos / exceção**

- **A1 – Desativação de oferta:** O Parceiro seleciona desativar uma oferta ativa, o sistema marca a oferta como inativa para novas buscas, preservando reservas já existentes.

- **E1 – Dados inválidos ou obrigatórios ausentes:** Se algum campo obrigatório da oferta estiver inválido ou vazio, o sistema exibe mensagem de erro e não salva as alterações.

  

---

  

### UC14 – Gerenciar Tarifas

  

| Campo | Conteúdo |

|-------|----------|

| **Nome** | Gerenciar Tarifas |

| **Atores envolvidos** | Parceiro (Hotel Parceiro ou Companhia Aérea Parceira) |

| **Descrição** | Permite que parceiros autenticados definam e atualizem preços, períodos de vigência e políticas de cancelamento das suas ofertas. |

| **Pré-condições** | O usuário(Parceiro) acessou o Portal do Parceiro e possui ao menos uma oferta cadastrada. |

  

**Fluxo principal**

1. O sistema executa **UC06 – Autenticar Usuário** (incluso) para validar o acesso do Parceiro (RF06).

2. O Parceiro seleciona uma de suas ofertas e acessa a configuração de tarifas.

3. O Parceiro define ou edita o valor da tarifa, o período de vigência e a política de cancelamento/estorno aplicável (RN05).

4. O sistema valida os valores e datas informados e salva a tarifa associada à oferta no banco de dados.

5. O sistema confirma que a tarifa e a política de cancelamento foram atualizadas.

  

**Fluxos alternativos / exceção**

- **E1 – Valor ou período inválido:** Se o preço informado for negativo/zero ou o período de vigência estiver inconsistente, o sistema exibe mensagem de erro e solicita correção.

- **E2 – Política de cancelamento não informada:** Se o Parceiro tentar salvar uma tarifa sem definir a política de cancelamento, o sistema impede a gravação e solicita o preenchimento.