# ✈️🏨 Plataforma de Reservas de Viagens e Hotéis – Modelagem UML

**Tema escolhido:** Plataforma de Reservas de Viagens e Hotéis
**Artefatos:** Diagrama de Casos de Uso e Diagrama de Componentes

---

## 👥 Integrantes e divisão

| Integrante | Matrícula | Responsabilidade | Pasta |
|------------|-----------|------------------|-------|
| Gabriel Borges Garcia | 202201691 | Coordenação do GitHub; requisitos, atores, casos de uso, componentes e interfaces (modelagem do sistema); revisão e montagem do PDF final | [`modelagem-do-sistema.md`](modelagem-do-sistema.md) e [`entrega/`](entrega/) |
| Luis Henrique Oliveira de Jesus | 202603247 | Desenhar o **Diagrama de Casos de Uso** | [`casos-de-uso/`](casos-de-uso/) |
| Heitor Gonçalves Costa | 202605510 | Escrever a **especificação textual** de cada caso de uso | [`casos-de-uso/`](casos-de-uso/) |
| Rafael Barbosa da Silva | 202302628 | Desenhar o **Diagrama de Componentes** | [`componentes/`](componentes/) |
| Carlos Antônio Rodrigues Soares | 202009548 | Escrever o **dicionário de componentes** e a **tabela de símbolos** | [`componentes/`](componentes/) |

> ⚠️ **Antes de começar, leiam [`modelagem-do-sistema.md`](modelagem-do-sistema.md).** Todos os nomes (atores, casos de uso, componentes, interfaces) já estão definidos lá. Não inventem nomes novos: se precisar mudar algo, falem com o Gabriel para atualizar o documento primeiro.

---

## 🛠️ Ferramenta de modelagem

**PlantUML** (igual ao projeto 1), nos dois diagramas. Os arquivos-fonte `.puml` **são entregáveis** e estão nas pastas `casos-de-uso/` e `componentes/`.

---

## 📁 Estrutura

```
projeto-2/
├── README.md                  ← este arquivo
├── modelagem-do-sistema.md    ← LEIA PRIMEIRO (Gabriel)
├── casos-de-uso/              ← Integrantes 2 e 3
├── componentes/               ← Integrantes 4 e 5
└── entrega/                   ← PDF e .zip (Gabriel)
```

Cada pasta tem um `README.md` explicando o que colocar nela.

---

## ✅ Checklist do enunciado

**Casos de uso**
- [x] Fronteira do sistema com o nome do sistema
- [x] Atores principais e secundários
- [x] Associações ator ↔ caso de uso
- [x] Generalização de atores (Visitante → Cliente; Parceiro → Hotel Parceiro / Companhia Aérea Parceira)
- [x] `<<include>>` e `<<extend>>`
- [x] Especificação de cada caso de uso: nome, atores, pré-condições, fluxo principal, fluxos alternativos/exceção

**Componentes**
- [x] Componentes agrupados em pacotes (Frontend, Backend, Dados, Serviços Externos)
- [x] Interfaces fornecidas (pirulito) e requeridas (soquete)
- [x] Dependências com setas tracejadas
- [x] Portas (recomendado)
- [x] Dicionário de componentes justificando dependências e interfaces

**Entrega**
- [x] PDF: capa (nomes, matrículas, tema), visão geral, seção de casos de uso, seção de componentes, tabela de símbolos e ferramenta usada
- [x] Arquivos-fonte da ferramenta
- [x] `.zip` nomeado `Tema_NomeDoGrupo.zip`
- [ ] **Todos os integrantes enviam** o trabalho no ambiente virtual (senão, penalidade individual)
