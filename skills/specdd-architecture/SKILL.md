---
name: "specdd-architecture"
description: "Planeje a fundação ou reestruturação arquitetural com SpecDD: descubra o estado real, compare alternativas e produza proposta legível com diagramas Mermaid (hoje vs. proposta), plano de transição e tarefas, sem implementar."
---

# SpecDD Architecture Planning

Transforme o problema arquitetural informado pelo usuário em uma proposta fundamentada e um caminho incremental de execução futura. Esta skill também atende a projetos sem arquitetura implementada, distinguindo fundação inicial de migração. Não presuma stack, serviços, banco, infraestrutura ou ferramentas de subagentes.

## Escopo e limites

Este workflow é de descoberta e planejamento. Escreva apenas os três documentos da proposta (`architecture.md`, `plan.md` e `tasks.md`) e a entrada desta proposta no mapa do app (`specs/README.md` ou equivalente). Não mova arquivos, implemente código, crie testes ou migrations, instale dependências, altere configurações ou execute tarefas geradas. Não abra PRs, publique serviços nem faça operações externas de escrita.

Inspecione o repositório com operações de leitura. Não execute comandos do projeto com efeitos colaterais apenas para descobrir seu funcionamento. Não exponha segredos. Registre estratégias de verificação, sem declarar testes que não foram executados.

Mantenha o comportamento existente como restrição por padrão. Mudanças de comportamento só entram no plano quando solicitadas ou confirmadas pelo usuário; diferencie-as das mudanças estruturais. Revisar ou aprovar a proposta não inicia implementação neste workflow. Uma solicitação explícita posterior de execução deve usar outro workflow.

## Escreva para duas leituras

Cada documento tem uma **camada humana** no topo e uma **camada técnica** abaixo.

- **Camada humana:** linguagem simples, frases curtas, diagramas e nenhuma tabela de IDs. Quem lê só essa parte entende o problema, como é hoje, como fica, por que essa escolha e o que falta decidir.
- **Camada técnica:** tabelas com IDs, evidências, contratos e rastreabilidade, usadas por agentes, implementação e revisão.
- Nunca use um ID sozinho em texto corrido: escreva o significado junto.
- Na camada humana, chame critérios de aceitação de "Pronto quando" e questões abertas de "O que falta decidir".

## 1. Delimite o problema e descubra as regras

- Extraia da solicitação o problema, o resultado pretendido, as restrições e as escolhas explícitas. Exemplos e ideias exploratórias são propostas, não decisões obrigatórias. Não volte a perguntar sobre escolhas já confirmadas.
- Localize a raiz e os componentes envolvidos. Se o repositório não estiver disponível ou houver várias localizações plausíveis, peça o caminho; não invente o estado atual. Continue apenas o escopo conceitual que não dependa dessa descoberta e marque-o como rascunho.
- Leia `AGENTS.md`/`CLAUDE.md` e instruções aplicáveis aos ancestrais, áreas afetadas e destino da documentação, respeitando seus escopos. Leia `specs/constitution.md`, `specs/architecture.md`, `specs/README.md`, ADRs, documentação, convenções e equivalentes quando existirem. Registre ausências; não crie regras permanentes para preenchê-las.
- Registre o estado inicial de alterações locais quando houver controle de versão. Leia propostas existentes para o mesmo objetivo, preserve decisões e edições do usuário e mantenha os IDs ao revisar.
- Defina se o pedido é **reestruturação**, **fundação inicial** ou **misto**. Um repositório pequeno ou sem documentação não é necessariamente vazio: verifique os arquivos. No modo misto, identifique separadamente o que será criado e o que precisará migrar.

Use os caminhos definidos pelo usuário ou pelo projeto. Sem convenção, grave:

```text
Reestruturação: specs/architecture-changes/<slug>/
Fundação inicial: specs/foundation/<slug>/

architecture.md
plan.md
tasks.md
```

Escolha um slug descritivo em minúsculas com hífens, dentro do repositório. Não sobrescreva outra proposta com o mesmo nome. Não escreva na pasta onde a skill está instalada. O `architecture.md` gerado é uma **proposta**, não uma substituição automática de `specs/architecture.md` ou das decisões vigentes. Atualizar a referência oficial após uma futura migração pode ser uma tarefa do plano, mas não uma ação desta skill.

## 2. Mapeie o estado atual com evidências

Comece pelo inventário, README, manifests, configurações, scripts, pontos de entrada e documentação. Aprofunde os fluxos relevantes ao problema, seguindo chamadas, contratos, dados e testes. Evite leitura indiscriminada de arquivos gerados e dependências.

Identifique conforme existirem:

- Componentes, responsabilidades, fronteiras e direção das dependências.
- Organização de pastas e camadas (por feature, por camada, mista) e se ela deixa claro o objetivo de cada pasta/arquivo.
- Fluxos representativos do produto, interfaces e consumidores internos ou externos.
- Modelos de dados, proprietários de escrita, schemas e estratégia atual de migrations.
- Autenticação, autorização e fronteiras de confiança.
- Integrações, infraestrutura, entrega, observabilidade e restrições operacionais relevantes.
- Testes e comandos de validação documentados; comportamento e contratos que devem ser preservados.

Cite caminhos e símbolos ou seções para as conclusões; use linhas somente quando verificadas. Separe **observado no repositório**, **informado pelo usuário**, **proposta** e **não confirmado**. Dependência declarada não prova uso real. Ausência de evidência não prova inexistência.

Se código e documentação divergirem, registre os dois e o conflito; não escolha silenciosamente um como descrição de toda a arquitetura. Respeite as regras aplicáveis e não apague divergências reescrevendo documentação. Em projeto vazio, documente precisamente o que existe e as informações de produto ainda necessárias, sem inventar serviços já implementados.

## 3. Defina os objetivos e compare alternativas

Relacione a mudança ao problema e aos fluxos do produto. Não escolha microserviços, dois backends, novas linguagens ou outra stack por preferência genérica. Avalie complexidade operacional, manutenção, implantação, comunicação, consistência dos dados e necessidade real de isolamento conforme o escopo.

Para reestruturação, considere uma alternativa de manter o desenho atual ou melhorá-lo com mudança menor, salvo quando uma escolha explícita do usuário a excluir. Para fundação, considere a solução mais simples que atenda aos objetivos conhecidos. Compare somente alternativas plausíveis e explique a recomendação. Se a arquitetura alvo já foi escolhida, foque nas opções de transição em vez de reabrir a decisão sem evidência nova.

Não invente usuários, escala, carga, orçamento, SLAs, metas de desempenho ou regras de negócio. Critérios de sucesso devem ser verificáveis e sustentados pelo pedido ou pelas regras existentes. Se faltar uma meta numérica, registre a decisão necessária em vez de criar um número.

Use IDs locais existentes ou, na ausência deles: `OBJ-001`, `AC-001`, `D-001`, `Q-001`, `CON-001`, `EXT-001`, `RISK-001` e `T-001`. Registre para questões, decisões, conflitos e dependências: origem, estado, impacto, itens afetados, caráter bloqueante, responsável quando conhecido e condição de resolução. Sugestões técnicas permanecem propostas até confirmação ou decisão autorizada pelo contexto.

Pergunte quando a resposta alterar fronteiras, dados, contratos, segurança ou viabilidade, continuando as partes independentes. Sem resposta, mantenha o bloqueio; não trate silêncio como aprovação. Entregue rascunhos úteis sem fazer decisões dependentes parecerem resolvidas.

## 4. Descreva a arquitetura alvo

Adapte o modelo `architecture.md` (veja "Modelos de saída" ao final). Se houver template do projeto, use-o preservando os campos substantivos e acrescentando a camada humana no topo.

Comece pela camada humana: **Resumo**, **Hoje** (diagrama + 2 frases; em fundação inicial, o que existe de fato), **Como fica** (diagrama + 2 frases), **Por que essa escolha**, **Pronto quando** e **O que falta decidir**. Na camada técnica, documente problema, objetivos e ACs, estado atual, alternativas, recomendação, arquitetura alvo, responsabilidades e dependências, decisões, restrições, fora de escopo, riscos e pendências. Diferencie componentes existentes, modificados, novos e candidatos a remoção. Relacione as mudanças aos objetivos; evite diagramas ou catálogos sem consequência para a decisão.

Quando a proposta envolver organização de código, mostre a estrutura de pastas alvo em árvore, com um comentário curto do objetivo de cada pasta, e explicite a regra de direção das dependências entre camadas.

Defina contratos entre componentes conforme necessário: produtor/consumidor, entradas e saídas, erros, compatibilidade e tratamento de falhas. Nomeie interfaces como propostas quando ainda não existirem. Não invente endpoints ou formatos de dados para completar uma tabela.

Para serviços separados, registre quem autentica a identidade, quem autoriza cada operação, como se comunicam e quais fronteiras são confiáveis. Segurança não pertence exclusivamente ao serviço de autenticação. Para dados compartilhados, defina proprietário de leitura/escrita, invariantes, consistência e propriedade de migrations. Não deixe múltiplos escritores implícitos.

Inclua infraestrutura, entrega e observabilidade somente na medida em que a proposta as afete. Marque seções como não aplicáveis ou não confirmadas, com motivo, sem transformar toda mudança arquitetural em auditoria geral de segurança ou operação.

### Diagramas

Use Mermaid em blocos ` ```mermaid `, que renderizam no GitHub, no VS Code e em mermaid.live.

- **Componentes e dependências (Hoje / Como fica):** `flowchart` com setas no sentido "depende de". Destaque componentes novos com `(novo)` e candidatos a remoção com `(remover)`. Em fundação inicial, omita "Hoje" se não houver nada relevante.
- **Fluxo representativo:** um `sequenceDiagram` do principal fluxo do produto na arquitetura alvo, com os componentes reais ou propostos. Use `alt`/`else` para o caminho de falha mais relevante.
- Até ~8 nós/participantes por diagrama; divida se passar.
- Não invente endpoints, campos ou mensagens: use rótulos descritivos ou "a definir".
- Acompanhe cada diagrama de 1 a 3 frases. Diagrama e texto devem dizer a mesma coisa.

## 5. Planeje uma transição verificável

Adapte o modelo `plan.md` (veja "Modelos de saída"). Comece por um **Resumo das etapas**: lista numerada, uma linha por etapa em linguagem simples, dizendo o que fica diferente ao fim de cada uma. Depois, parta dos objetivos, decisões e evidências da proposta.

Para **reestruturação**, organize etapas incrementais com estado anterior/posterior, pré-condições, arquivos e contratos afetados, critério de avanço e falhas relevantes. Planeje coexistência e compatibilidade quando necessárias; remoções e desativação vêm depois da validação dos consumidores e dados afetados.

Para mudanças de dados, trate evolução de schema, migração/backfill, validação, propriedade de escrita e consequências de escritas durante a transição quando aplicáveis. Não apresente rollback como possível se a mudança perder dados ou for irreversível: indique a limitação e uma recuperação realista. Defina gatilhos para interrupção e recuperação proporcionalmente ao risco.

Para **fundação inicial**, substitua migração por etapas de criação e integração mínima, guiadas por um fluxo representativo do produto. Não invente coexistência, dados legados ou procedimentos de rollback de uma aplicação inexistente. A construção completa de todas as capacidades do produto fica fora do plano de fundação, salvo pedido explícito.

Associe ACs às validações futuras: comportamento preservado, compatibilidade de contratos, invariantes de dados e fluxo entre componentes conforme o impacto. Use comandos existentes quando encontrados, cite a origem e identifique qualquer ferramenta ou teste novo como proposta. Registre dependências de ambientes externos e não afirme validações executadas.

## 6. Prepare tarefas e dependências para execução futura

Adapte o modelo `tasks.md` (veja "Modelos de saída"). Comece por um **Resumo das tarefas**: tabela curta na ordem de execução, com o que será feito em linguagem simples, de qual tarefa depende (pelo nome) e a situação. Depois, as fichas. Cada tarefa deve ter título em linguagem natural (verbo + resultado, reaproveitável como título de issue) e indicar ID, descrição, área real, dependências, entradas, arquivos/componentes, limites de edição, saída, critério de conclusão, validação e ACs. Tarefas habilitadoras devem apontar os objetivos ou tarefas que habilitam, mesmo sem AC direto.

Modele um grafo dirigido acíclico e uma ordem topológica. `depende_de` contém IDs de tarefas predecessoras. Registre bloqueios de decisão, acesso ou dependência externa separadamente, com condição de liberação. Não declare liberadas tarefas dependentes de bloqueios não resolvidos.

Use **sequential-by-default** e **parallel-by-evidence**. Só proponha paralelismo com ausência de dependência direta/transitiva, contratos definidos, propriedade de edição sem sobreposição e recursos independentes ou coordenação explícita. Considere migrations, lockfiles, configuração, estado e ambientes compartilhados. Documente evidências e uma tarefa posterior de integração que dependa dos resultados do grupo. Se não houver evidência, mantenha a sequência. Distinga dependência funcional de simples serialização por recurso compartilhado.

Prepare candidatos à futura delegação com leituras necessárias, entradas, contratos, arquivos permitidos, ACs e retorno esperado: alterações, evidências de validação e bloqueios. Não crie agentes, chats ou worktrees para executar o plano agora. A futura execução pode ser feita por um único agente; não presuma delegação disponível ou autorizada.

### `specs/README.md`: mapa do app

Se o mapa existir (ou um equivalente), atualize somente a linha desta proposta em "Propostas de arquitetura", preservando o restante. Se não existir, crie-o pelo modelo, preenchendo "O que o app faz" apenas com conteúdo sustentado; caso contrário, "a definir". A linha contém nome, objetivo em uma frase, estado (`planejada` ou `rascunho com pendências`) e link. Sem IDs.

## 7. Revise e encerre

Verifique: camada humana compreensível sozinha e coerente com a técnica; diagramas "Hoje", "Como fica" e o fluxo representativo consistentes entre si e com o texto; coerência entre objetivos, decisões, arquitetura alvo, etapas e tarefas; evidência para conclusões; rastreabilidade dos ACs; referências de IDs; ausência de ciclos; ordem válida; e paralelismo sustentado por evidências. Confira que preservação de comportamento, compatibilidade e recuperação foram consideradas onde necessárias, sem prometer o que não é possível.

Remova marcadores dos modelos. Preserve conteúdo e alterações anteriores do usuário. Confirme, quando possível, que as mudanças desta execução se limitam aos três documentos da proposta e à entrada no mapa. Não promova a proposta a arquitetura vigente nem altere constitution ou AGENTS nesta etapa.

Apresente primeiro o resumo humano (problema, como fica, por que, o que falta decidir), depois links para os documentos e o mapa, as etapas em linguagem simples e os limites da descoberta. Informe se o planejamento está pronto para revisão ou é um rascunho com bloqueios.

Termine explicitamente com **“Planejamento arquitetural concluído. Implementação e migração não iniciadas.”** Se houver bloqueios, use **“Rascunho de planejamento arquitetural concluído com pendências. Implementação e migração não iniciadas.”** Encerre sem executar tarefas.

---

# Modelos de saída

Estruturas de saída, não requisitos de produto. Adapte ao caso; se o projeto tiver templates próprios, use-os.

## Modelo: architecture.md

~~~~markdown
# {{Nome da proposta em linguagem natural}}

> Modelo de saída: substitua marcadores por conteúdo sustentado ou por não aplicação/pendência justificada. Esta proposta não substitui automaticamente a arquitetura vigente.

**Modo:** {{reestruturação / fundação inicial / misto}} · **Estado:** {{pronto para revisão / rascunho com pendências}}

## Resumo

{{Até 3 frases: qual problema, o que muda e o ganho esperado.}}

## Hoje

```mermaid
flowchart LR
    A[{{componente}}] --> B[{{componente}}]
    B --> C[({{banco}})]
```

{{1 a 2 frases: como funciona hoje e onde está o problema. Em fundação inicial, o que existe de fato ou omitir.}}

## Como fica

```mermaid
flowchart LR
    A[{{componente}}] --> N[{{componente}} (novo)]
    N --> C[({{banco}})]
```

{{1 a 2 frases: o que muda e quem depende de quem.}}

{{Se a proposta envolver organização de código, incluir a árvore de pastas alvo com um comentário curto do objetivo de cada pasta e a regra de direção das dependências.}}

### Fluxo principal na nova arquitetura

```mermaid
sequenceDiagram
    actor U as {{ator}}
    participant A as {{componente}}
    participant B as {{componente}} (novo)
    U->>A: {{ação}}
    A->>B: {{chamada}}
    alt {{falha relevante}}
        B-->>A: {{erro}}
    else sucesso
        B-->>A: {{resultado}}
    end
    A-->>U: {{resposta}}
```

## Por que essa escolha

{{2 a 4 frases comparando com a alternativa mais simples (manter/mudar pouco) e dizendo por que esta foi recomendada.}}

## Pronto quando

- {{resultado verificável em linguagem simples}}

## O que falta decidir

- {{pergunta em linguagem simples — quem decide — o que fica travado}}
- {{ou: "Nada pendente."}}

---

# Detalhes técnicos

## Contexto e fontes

- Solicitação, escolhas e restrições confirmadas: {{síntese}}.
- Repositório/áreas e referência da revisão quando disponível: {{contexto}}.
- Instruções, constitution, arquitetura e ADRs aplicáveis: {{fontes ou ausências}}.

## Problema, objetivos e critérios de sucesso

| Objetivo | Origem | Resultado pretendido | AC verificável |
| --- | --- | --- | --- |
| {{OBJ-001}} | {{usuário/regra e fonte}} | {{resultado}} | {{AC-001 e condição observável}} |

## Arquitetura atual e evidências

| Componente/fluxo | Responsabilidade e dependências atuais | Evidência | Limitação da descoberta |
| --- | --- | --- | --- |
| {{componente}} | {{comportamento}} | {{caminho/símbolo/seção}} | {{limite}} |

{{Distinguir documentação e implementação. Para projeto vazio, descrever o inventário real sem preencher uma arquitetura fictícia.}}

## Restrições, invariantes e fora de escopo

{{Comportamentos e contratos a preservar, restrições confirmadas, escolhas obrigatórias e capacidades fora desta proposta. Identificar mudanças de comportamento solicitadas separadamente.}}

## Alternativas e recomendação

| Alternativa | Adequação aos objetivos | Custos/complexidade | Riscos | Evidências e incertezas |
| --- | --- | --- | --- | --- |
| {{alternativa plausível}} | {{benefícios e limites}} | {{trade-offs fundamentados}} | {{riscos}} | {{fontes ou pendências}} |

## Arquitetura alvo proposta

| Componente | Existente/modificado/novo/remoção candidata | Responsabilidade | Dependências permitidas | Objetivos relacionados |
| --- | --- | --- | --- | --- |
| {{componente}} | {{estado}} | {{fronteira}} | {{direção de chamadas}} | {{OBJ}} |

## Contratos e fronteiras de confiança

| Contrato | Produtor/consumidor | Entradas/saídas e erros | Identidade/autorização, se pertinente | Compatibilidade/falhas | Estado |
| --- | --- | --- | --- | --- | --- |
| {{existente ou proposto}} | {{componentes}} | {{definido ou pendente}} | {{responsabilidades}} | {{efeito}} | {{D/Q}} |

## Propriedade e evolução dos dados

{{Leitores, escritores, invariantes, consistência e responsável por migrations quando houver dados afetados. Incertezas ficam explícitas.}}

## Entrega e operação afetadas

{{Infraestrutura, implantação e observabilidade necessárias à mudança, ou justificativa de não aplicação.}}

## Decisões, ambiguidades, conflitos e dependências externas

| ID/tipo | Item e origem | Estado | Impacto/itens afetados | Bloqueante? Por quê? | Responsável e condição de resolução |
| --- | --- | --- | --- | --- | --- |
| {{D/Q/CON/EXT}} | {{descrição e evidência}} | {{aberto/proposto/confirmado}} | {{IDs}} | {{justificativa}} | {{conhecido ou não definido}} |

## Riscos

| ID | Risco e evidência | Impacto | Mitigação proposta | Pendência relacionada |
| --- | --- | --- | --- | --- |
| {{RISK-001}} | {{risco}} | {{consequência}} | {{ação proporcional}} | {{IDs ou nenhuma}} |

## Próxima etapa planejada

{{Síntese da transição/fundação. Referenciar plan.md e tasks.md. Implementação não iniciada.}}
~~~~

## Modelo: plan.md

~~~~markdown
# Plano de transição ou fundação — {{nome}}

> Modelo de saída: não implica execução. Ajuste ao modo definido; não invente migração ou dados legados em projeto vazio.

[Proposta arquitetural](architecture.md) · **Estado:** {{rascunho com pendências/pronto para revisão}}

## Resumo das etapas

1. {{Etapa em linguagem simples — o que fica diferente ao final dela.}}
2. {{...}}

---

# Detalhes técnicos

## Referências

- Objetivos e ACs: {{IDs}}.
- Decisões e bloqueios: {{IDs e condições de liberação}}.

## Estratégia

{{Abordagem incremental recomendada e justificativa. Para reestruturação, tratar coexistência/compatibilidade conforme necessário; para fundação, definir construção mínima e primeiro fluxo de integração.}}

## Etapas

| Etapa | Pré-condições | Estado anterior → posterior | Mudança proposta | Contratos/arquivos afetados | Critério de avanço/ACs |
| --- | --- | --- | --- | --- | --- |
| {{etapa}} | {{decisões e artefatos}} | {{estados}} | {{resultado}} | {{existentes ou novos propostos}} | {{verificação}} |

## Dados e compatibilidade, quando aplicáveis

{{Evolução de schema, migração/backfill, validação, propriedade de escrita e comportamento durante coexistência. Contratos antigos e consumidores precisam ser considerados antes da desativação.}}

## Interrupção e recuperação

| Etapa com risco | Sinal para interromper | Recuperação/rollback possível | Limitação ou irreversibilidade | Pré-requisito de recuperação |
| --- | --- | --- | --- | --- |
| {{etapa}} | {{condição observável}} | {{ação realista}} | {{restrição}} | {{artefato/decisão}} |

{{Se não se aplicar, justificar. Não prometer reversão de perda de dados.}}

## Validação futura

| AC/invariante | Cenário | Verificação e evidência de sucesso | Comando/local existente ou novo proposto | Dependências |
| --- | --- | --- | --- | --- |
| {{AC ou invariante}} | {{comportamento, contrato, dados ou fluxo}} | {{resultado esperado}} | {{origem ou proposta identificada}} | {{EXT/Q ou nenhuma}} |

{{As validações são planejadas; não afirmar que foram executadas.}}

## Remoções e documentação futura

{{Somente para itens afetados: condições para retirar componentes/contratos antigos e atualizar a arquitetura oficial. Não executar remoções ou substituir documentos vigentes nesta etapa.}}

## Riscos e condições para futura execução

{{Relacionar RISK, Q, D, CON e EXT. Indicar etapas bloqueadas e o que precisa ser resolvido. Remeter ao grafo de tasks.md.}}
~~~~

## Modelo: tasks.md

~~~~markdown
# Tarefas futuras — {{nome}}

> Modelo de saída: as tarefas não foram executadas. Ausência de bloqueios não autoriza implementação.

[Proposta arquitetural](architecture.md) · [Plano](plan.md)

## Resumo das tarefas

| # | O que será feito | Depende de | Situação | ID |
| --- | --- | --- | --- | --- |
| 1 | {{verbo + resultado em linguagem simples}} | — | {{pronta para começar}} | {{T-001}} |
| 2 | {{...}} | {{nome da tarefa 1}} | {{bloqueada: decisão sobre X}} | {{T-002}} |

---

# Detalhes técnicos

Política: sequential-by-default; parallel-by-evidence.

## Fichas de tarefas

Repita para cada resultado revisável:

### {{T-001}} — {{verbo + resultado em linguagem natural}}

- **Descrição/área responsável:** {{trabalho e componente real}}.
- **Estado de planejamento:** {{proposta sem bloqueio identificado/bloqueada}}.
- **Depende de:** {{T-... ou []}}.
- **Bloqueada por:** {{Q/D/CON/EXT ou nenhuma; condição de liberação}}.
- **Condições de entrada:** {{artefatos e decisões necessários}}.
- **Leituras e contexto:** {{instruções, proposta, plano e fontes relevantes}}.
- **Arquivos/componentes esperados:** {{existentes/novos propostos}}.
- **Limites de edição e contratos:** {{propriedade e fronteiras}}.
- **Saída esperada:** {{resultado revisável}}.
- **Critério de conclusão:** {{verificação objetiva}}.
- **Validação futura:** {{cenários/comandos existentes ou propostos}}.
- **Objetivos/ACs:** {{IDs; habilitadoras apontam também tarefas habilitadas}}.
- **Delegação futura:** {{candidata e justificativa; não delegar agora}}.
- **Retorno do executor:** {{alterações, evidências de validação e bloqueios}}.

## Grafo de dependências

| Tarefa | Depende de | Bloqueios e condição de liberação | Justificativa |
| --- | --- | --- | --- |
| {{T}} | {{IDs ou []}} | {{IDs ou nenhum}} | {{resultado predecessor necessário}} |

{{A → B significa que A precisa terminar antes de B. Todas as referências devem existir e o grafo deve ser acíclico.}}

## Ordem padrão sequencial

{{Ordem topológica válida, com pontos bloqueados. Indicar separadamente a serialização por recurso compartilhado.}}

## Grupos paralelos, somente com evidência

{{Se não houver evidências, declarar sequência. Para cada grupo proposto, registrar:}}

- **Tarefas e pré-condições:** {{IDs e predecessores concluídos}}.
- **Independência:** {{ausência de dependência direta/transitiva}}.
- **Contratos definidos:** {{fontes e decisões}}.
- **Propriedade de escrita:** {{arquivos por tarefa, sem concorrência}}.
- **Recursos compartilhados:** {{migrations, lockfiles, configuração, estado, ambientes; independência ou coordenação}}.
- **Validação independente:** {{por tarefa}}.
- **Integração posterior:** {{tarefa que depende dos membros e verifica o conjunto}}.

## Rastreabilidade e encerramento

| Objetivo/AC | Tarefas e validações | Pendência |
| --- | --- | --- |
| {{OBJ/AC}} | {{T-...}} | {{ID ou nenhuma}} |

{{Estado do planejamento e decisões restantes.}}

{{Encerrar com: “Planejamento arquitetural concluído. Implementação e migração não iniciadas.” ou “Rascunho de planejamento arquitetural concluído com pendências. Implementação e migração não iniciadas.”}}
~~~~

## Modelo: specs/README.md (mapa do app)

~~~~markdown
# Mapa do app — {{nome do projeto}}

> Índice vivo: o que existe, o que está em andamento e onde ler mais. Cada skill atualiza só a própria entrada.

## O que o app faz

{{Um parágrafo sustentado pelo README/documentação ou pelo usuário; caso contrário, "a definir".}}

## Features

| Feature | O que faz para o usuário | Estado | Pasta |
| --- | --- | --- | --- |
| {{nome}} | {{uma frase}} | {{estado}} | {{link}} |

## Propostas de arquitetura

| Proposta | Objetivo | Estado | Pasta |
| --- | --- | --- | --- |
| {{nome}} | {{uma frase}} | {{planejada / rascunho com pendências / em implementação / pronta}} | {{link}} |

## Arquitetura vigente

{{Link para specs/architecture.md, se existir.}}
~~~~