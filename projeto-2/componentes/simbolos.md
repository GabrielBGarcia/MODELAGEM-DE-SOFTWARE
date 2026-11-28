# Ferramenta e Tabela de Símbolos

## Ferramenta utilizada

**PlantUML**, ferramenta que gera diagramas UML a partir de código-fonte em texto (arquivos `.puml`). Foi usada nos diagramas de casos de uso e no diagrama de componentes.

Nas colunas "Código no PlantUML", os nomes são exemplos retirados dos diagramas do projeto.

---

## Diagramas de casos de uso

| Símbolo | Significado | Como o PlantUML desenha | Código no PlantUML |
|---------|-------------|-------------------------|--------------------|
| Ator | Papel de uma pessoa ou sistema externo que interage com a plataforma. | Boneco palito com o nome abaixo. | `actor "Cliente" as Cliente` |
| Caso de uso | Funcionalidade que o sistema oferece. | Elipse com o nome no interior. | `usecase "Realizar Reserva" as UC07` |
| Fronteira do sistema | Separa o que pertence ao sistema dos atores externos. | Retângulo de cantos arredondados, com o nome no topo, os casos de uso dentro e os atores fora. | `rectangle "Plataforma ..." { }` |
| Associação | Indica que o ator participa do caso de uso. | Linha contínua, sem ponta de seta. | `Cliente -- UC07` |
| Generalização de atores | O ator especializado herda o comportamento do ator geral. | Linha contínua com triângulo vazado apontando para o ator geral. | `Cliente --\|> Visitante` |
| Inclusão («include») | O caso base sempre executa o comportamento do caso incluído. | Seta tracejada de ponta em V, do caso base para o incluído, com o rótulo «include». | `UC07 ..> UC08 : <<include>>` |
| Extensão («extend») | Comportamento opcional ou condicional acrescentado ao caso base. | Seta tracejada de ponta em V, da extensão para o caso base, com o rótulo «extend». | `UC09 ..> UC07 : <<extend>>` |

---

## Diagrama de componentes

| Símbolo | Significado | Como o PlantUML desenha | Código no PlantUML |
|---------|-------------|-------------------------|--------------------|
| Pacote | Agrupa elementos relacionados (Frontend, Backend, Dados e Serviços Externos). | Figura em forma de pasta, com o nome na aba superior. | `package "Backend" { }` |
| Componente | Parte modular do sistema com responsabilidade definida. | Retângulo de cantos arredondados, com o ícone de componente no canto superior direito. | `component MotorDeBusca` |
| Interface | Conjunto de serviços oferecido por um componente e usado por outros. | Círculo pequeno com o nome abaixo. | `interface IBusca` |
| Interface fornecida (pirulito) | O componente implementa e oferece a interface. | Círculo ligado ao componente, ou à sua porta, por linha contínua. | `IBusca -- MotorDeBusca` |
| Interface requerida (soquete) e dependência | O componente precisa da interface para funcionar. | Linha tracejada que sai do componente, ou da porta, e termina em um semicírculo voltado para o círculo da interface, sem ponta de seta. | `InterfaceWebCliente ..( IBusca` |
| Porta | Ponto de interação entre o componente e o ambiente externo a ele. | Quadrado pequeno na borda do componente, com o nome ao lado, acima ou abaixo. | `portin pApiReservas` ou `portout pGateway` |

> No PlantUML, a quantidade de pontos ou traços de uma ligação, como em `..(` ou `....(`, ajusta o comprimento da linha no desenho e não muda o significado.
