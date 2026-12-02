---
name: "specdd-feature"
description: "Planeje uma feature com SpecDD a partir da solicitação e da arquitetura real do repositório: gera spec.md, plan.md e tasks.md legíveis, com resumo, diagramas de sequência Mermaid e mapa do app, sem implementar código."
---

# SpecDD Feature Planning

Transforme a feature descrita na mensagem atual em três documentos coerentes e rastreáveis. Adapte o planejamento ao repositório, sem presumir linguagem, framework, banco, frontend, backend, infraestrutura ou disponibilidade de subagentes. Escreva no idioma do usuário, salvo convenção explícita do projeto.

## Limite desta etapa

Esta skill termina no planejamento. Crie ou atualize somente `spec.md`, `plan.md` e `tasks.md` da feature no destino determinado abaixo, e a entrada desta feature no mapa do app (`specs/README.md` ou equivalente). Não altere código de produto, testes, schemas, migrations, dependências, lockfiles, configuração, infraestrutura ou instruções do repositório. Não implemente protótipos nem execute as tarefas geradas.

Inspecione o repositório com operações de leitura. Não instale ferramentas, execute scripts com efeitos colaterais, aplique migrations ou consulte serviços externos com credenciais apenas para descobrir a arquitetura. Planejar testes é suficiente nesta etapa; não execute a implementação para validá-la. Não copie segredos para os documentos.

Uma revisão ou aprovação dos documentos não inicia implementação dentro deste workflow. Uma solicitação posterior explícita de implementação deve usar outro workflow.

## Escreva para duas leituras

Cada documento tem uma **camada humana** no topo e uma **camada técnica** abaixo.

- **Camada humana:** linguagem simples, frases curtas, sem tabelas de IDs. Quem lê só essa parte entende o que muda, como funciona (com diagrama) e o que falta decidir.
- **Camada técnica:** tabelas com IDs, evidências e rastreabilidade, usadas por agentes, implementação e revisão.
- Nunca use um ID sozinho em texto corrido: escreva o significado junto, como "o aluno vê só cartões vencidos (AC-001)".
- Na camada humana, chame critérios de aceitação de "Pronto quando" e questões abertas de "O que falta decidir".
- Prefira nomes do domínio do produto ("cartão", "revisão") a nomes genéricos ("entidade", "recurso").

## 1. Identifique o contexto e as regras

1. Extraia a ideia, o problema, os resultados desejados e as restrições da solicitação atual e das decisões já confirmadas na conversa. Não use uma feature de exemplo como solicitação real.
2. Localize a raiz do repositório e a área afetada. Em monorepos, identifique os pacotes envolvidos e suas fronteiras. Se houver vários repositórios plausíveis, peça a localização e continue apenas a descoberta que não depende dessa escolha.
3. Leia as instruções aplicáveis: `AGENTS.md`/`CLAUDE.md` da raiz, dos ancestrais pertinentes e das áreas a inspecionar ou documentar, além de outras instruções apontadas pelo ambiente. Respeite seus escopos e a precedência das instruções do ambiente e do usuário. Regras de arquitetura (camadas, organização de pastas, SOLID) dessas instruções são restrições do plano.
4. Leia `specs/constitution.md`, `specs/architecture.md`, `specs/README.md`, decisões arquiteturais, documentação e convenções de SpecDD quando existirem. Procure os equivalentes adotados pelo projeto. Registre ausência; não crie constitution, architecture ou AGENTS para preencher lacunas.
5. Verifique documentos existentes da mesma feature e o estado inicial das alterações locais, quando houver controle de versão. Preserve conteúdo e decisões confirmadas; não sobrescreva mudanças do usuário. Mantenha IDs existentes ao revisar e registre alterações de escopo nos próprios documentos.

Use o destino indicado pelo usuário ou pela convenção do repositório. Sem convenção, use:

```text
specs/
├── README.md                 # mapa do app (índice vivo)
└── features/<slug-da-feature>/
    ├── spec.md
    ├── plan.md
    └── tasks.md
```

Escolha um slug descritivo em minúsculas com hífens, dentro do repositório. Se já existir uma feature distinta com esse slug, escolha outro sem sobrescrevê-la. Não grave na pasta onde esta skill está instalada. Se não houver acesso ao repositório, peça o caminho/acesso; não apresente uma arquitetura inventada ou um plano técnico como validado. Pode registrar o escopo conhecido como rascunho, deixando explícita a descoberta pendente.

## 2. Descubra a arquitetura real antes de planejar

Comece pelo inventário de arquivos e por fontes de alto valor: README, manifests, configurações, scripts, pontos de entrada, documentação e testes. Depois siga o fluxo relacionado à feature no código: chamadas, módulos, contratos, persistência e integrações, conforme existirem. Evite leitura indiscriminada de dependências, arquivos gerados e partes sem relação com a solicitação.

Identifique com evidência:

- Linguagens, bibliotecas, gerenciadores de pacotes e versões relevantes declaradas.
- Componentes afetados, responsabilidades, direção das dependências e fluxo atual.
- Organização de pastas e camadas adotada (por feature, por camada, mista), para que os arquivos propostos sigam o mesmo padrão.
- Interfaces, APIs, eventos, formatos, modelos e fronteiras compartilhadas existentes.
- Persistência, autenticação, autorização e serviços externos, quando presentes.
- Convenções, testes existentes, comandos documentados e restrições de entrega pertinentes.

Registre caminhos e símbolos ou seções que sustentam as conclusões; inclua linhas quando verificadas. Diferencie **observado no repositório**, **informado pelo usuário**, **proposta técnica** e **não confirmado**. A presença de uma dependência no manifest não prova seu uso em um fluxo: procure a implementação pertinente.

Documentação e código podem divergir. Descreva o comportamento observado e a regra documentada separadamente, com evidências, e registre o conflito. Não interprete o código como autorização para violar a constitution nem reescreva a documentação para ocultar a divergência. Não proponha substituição de stack ou refactor amplo sem necessidade demonstrada para a feature.

Só avance para decisões técnicas nas áreas suficientemente conhecidas. Onde faltar evidência, registre a investigação necessária e mantenha as decisões dependentes em aberto.

## 3. Trate lacunas sem inventar requisitos

Atribua IDs estáveis, usando a convenção local ou, na ausência dela: `RF-001`, `RNF-001`, `AC-001`, `Q-001` (questão/ambiguidade), `D-001` (decisão), `EXT-001` (dependência externa), `CON-001` (conflito), `RISK-001` e `T-001`.

Para cada lacuna, registre pergunta ou decisão necessária, evidência disponível, impacto, responsável provável quando conhecido e os itens bloqueados. Marque-a como bloqueante ou não bloqueante, com justificativa.

- Não invente atores, regras de negócio, permissões, campos, integrações, metas de desempenho, SLAs ou requisitos para completar seções.
- Uma sugestão pode aparecer como proposta ou alternativa, com motivo e consequências; não a trate como requisito confirmado.
- Faça perguntas pontuais quando a resposta mudar escopo, contrato, segurança, dados ou viabilidade. Continue o planejamento das partes independentes.
- Se a resposta não chegar, mantenha a pendência e os itens dependentes bloqueados. Silêncio não decide nem aprova.
- Use `não se aplica`, `não encontrado` ou `não confirmado` com explicação, conforme o caso. Ausência de evidência não prova inexistência.

Entregue os três documentos com o que pode ser sustentado. Se houver bloqueios, marque-os como rascunhos e não invente detalhes para fazê-los parecer prontos. Um projeto sem processo SpecDD prévio pode usar este workflow sem instalar outra ferramenta.

## 4. Escreva a SPEC, depois o plano, depois as tarefas

Adapte os modelos `spec.md`, `plan.md` e `tasks.md` (veja "Modelos de saída" ao final) ao produzir cada documento. São estruturas de saída, não requisitos de produto. Se o projeto tiver templates próprios, use-os, preservando os campos substantivos abaixo e acrescentando a camada humana no topo. Remova marcadores de preenchimento; seções condicionais podem ser resumidas como não aplicáveis com justificativa.

### `spec.md`: comportamento e escopo

Comece pela camada humana: **Resumo** (até 3 frases), **Como funciona** (diagrama de sequência do fluxo principal + explicação curta), **Pronto quando** (critérios em linguagem simples) e **O que falta decidir**. Depois, em "Detalhes técnicos", inclua problema, objetivo, comportamento atual e esperado, user stories quando úteis, requisitos funcionais e não funcionais fundamentados, edge cases pertinentes, restrições, fora de escopo e critérios de aceitação observáveis. Ligue cada requisito à solicitação ou regra existente e aos seus critérios de aceitação. Quando um requisito ainda não puder ter um critério definido, vincule a pendência que o bloqueia.

Registre explicitamente ambiguidades, decisões abertas/confirmadas/propostas, dependências externas e conflitos arquiteturais. Para dependências externas, diferencie uso existente, necessidade proposta e disponibilidade não confirmada; indique o efeito de indisponibilidade quando conhecido. Não force user stories para ferramentas internas ou mudanças sem interação humana.

### `plan.md`: solução técnica fundamentada

Comece por uma **Visão geral**: 2 a 3 frases da abordagem e um diagrama de sequência do mesmo fluxo da spec, agora no nível dos componentes reais. Depois, parta da SPEC e das evidências da descoberta. Inclua componentes afetados, arquitetura proposta, pontos de integração, alternativas relevantes, contratos entre componentes quando aplicáveis, possíveis mudanças de dados, estratégia de testes, arquivos provavelmente afetados e riscos técnicos.

Distinga arquivos existentes de novos arquivos propostos. Novos arquivos seguem a organização de pastas e camadas do projeto e as regras de arquitetura das instruções aplicáveis; o nome e o local de cada arquivo devem deixar claro seu objetivo (ex.: um caso de uso por arquivo, nomeado com verbo). Para contratos, descreva produtor/consumidor, entradas, saídas, erros e compatibilidade conforme a necessidade; decisões não resolvidas permanecem pendentes. Para mudanças de dados, trate migrations, compatibilidade e recuperação proporcionalmente ao impacto; se não houver persistência afetada, explique isso. Não presuma uma API frontend/backend ou um banco onde não existam.

Associe a estratégia de testes aos ACs: cenário, nível, evidência esperada e comandos existentes, quando identificados. Não invente comandos nem declare testes executados. Marque ferramentas novas como propostas e ambientes externos necessários como dependências.

### `tasks.md`: unidades futuras de execução

Comece por um **Resumo das tarefas**: tabela curta na ordem de execução, com o que será feito em linguagem simples, de qual tarefa depende (pelo nome) e a situação (pronta para começar ou bloqueada e por quê). Depois, as fichas completas. Cada tarefa deve conter:

- ID, título em linguagem natural (verbo + resultado), descrição e área responsável baseada nos componentes reais.
- Dependências por ID, condições de entrada e bloqueios externos ou decisões pendentes.
- Arquivos/componentes esperados, limites de edição e artefatos a produzir.
- Critério de conclusão verificável, validação planejada e ACs relacionados.
- Contexto mínimo para futura delegação: leituras necessárias, contratos a respeitar, entradas e formato do retorno.

O título da tarefa será reaproveitado como título de issue; escreva-o para ser entendido sem o ID. Dimensione tarefas por resultado revisável, sem criar tarefas artificiais por arquivo ou supor uma equipe fixa de frontend/backend/QA. Uma tarefa de investigação ou decisão deve declarar o resultado necessário para desbloquear as seguintes; não finja que ela já resolveu a questão. Tarefas habilitadoras sem AC direto devem identificar as tarefas ou requisitos que habilitam.

### Diagramas de sequência

Use Mermaid (`sequenceDiagram` dentro de um bloco ` ```mermaid `), que renderiza no GitHub, no VS Code e em mermaid.live.

- **Na spec:** um diagrama do fluxo principal no nível de comportamento: ator, app e sistemas externos. Sem detalhes de implementação.
- **No plano:** o mesmo fluxo no nível dos componentes reais (ex.: rota → caso de uso → repositório → banco/serviço externo), com os nomes encontrados no repositório. Componentes propostos recebem o sufixo `(novo)`.
- Use `alt`/`else` para o caminho de erro mais relevante. Diagramas adicionais só quando outro fluxo mudar a compreensão.
- Até ~8 participantes por diagrama; divida se passar disso.
- Não invente endpoints, campos ou mensagens. Use rótulos descritivos ("envia resposta do cartão") ou "a definir" quando o contrato estiver pendente.
- Acompanhe cada diagrama de 1 a 3 frases explicando o fluxo. Diagrama e texto devem dizer a mesma coisa; se divergirem, corrija.

### `specs/README.md`: mapa do app

O mapa é o índice vivo do projeto: onde se olha para saber o que existe e o que está acontecendo. Se existir (ou um equivalente do projeto), atualize somente a entrada desta feature, preservando o restante. Se não existir, crie-o pelo modelo, preenchendo "O que o app faz" apenas com o que estiver sustentado pelo README/documentação ou pelo usuário; caso contrário, deixe "a definir".

A entrada da feature contém: nome, uma frase do que faz para o usuário, estado (`planejada`, `rascunho com pendências`, `em implementação`, `pronta`) e link para a pasta. Sem IDs. Nesta skill, o estado é sempre `planejada` ou `rascunho com pendências`.

## 5. Modele dependências e execução

Use **sequential-by-default** e **parallel-by-evidence**. O plano de execução é sequencial até que haja evidência concreta de independência; títulos diferentes de tarefas não bastam.

Modele um grafo dirigido acíclico: `depende_de: [T-...]` em cada tarefa, com arestas significando que o predecessor precisa terminar antes da sucessora. Registre bloqueios `Q`, `D`, `EXT` ou `CON` separadamente, com condição de liberação. Represente o grafo por tabela ou lista de arestas; diagramas são opcionais. Mostre uma ordem topológica padrão que respeite também a serialização necessária por recursos compartilhados.

Só proponha um grupo paralelo quando demonstrar:

1. Ausência de dependência direta ou transitiva entre as tarefas do grupo.
2. Contratos compartilhados suficientemente definidos e predecessores concluídos antes do grupo.
3. Escopos de escrita sem sobreposição ou coordenação concreta de propriedade que elimine edições concorrentes.
4. Ausência de disputa por migrations, lockfiles, configuração, estado ou ambientes de teste compartilhados.
5. Validação independente e uma etapa posterior responsável por integrar e verificar o conjunto.

Documente essas evidências em `tasks.md`, incluindo arquivos, contratos, recursos e condição de entrada. Se não houver evidência suficiente, mantenha a sequência. Uma fronteira desconhecida bloqueia o paralelismo até a investigação. Não invente dependências funcionais apenas para serializar; explique a restrição de execução separadamente.

Prepare tarefas para futura delegação a subagentes, sem iniciá-la nesta etapa. Para candidatos à delegação, especifique escopo, leituras, entradas, dependências, ACs, arquivos permitidos e retorno esperado (alterações, validações e bloqueios). Não pressuponha ferramentas de subagentes nem crie chats, worktrees ou agentes para executar o plano. Uma futura execução pode ser realizada por um único agente e só delegará quando autorizada e suportada pelo ambiente.

## 6. Revise e encerre sem implementar

Antes de entregar, verifique:

- A camada humana de cada documento é compreensível sozinha, sem IDs soltos, e não contradiz a camada técnica.
- Os diagramas da spec e do plano descrevem o mesmo fluxo, usam componentes reais ou marcados `(novo)` e não inventam contratos.
- Coerência entre escopo, requisitos, contratos, plano e tarefas; propostas e pendências continuam identificadas.
- Cada AC confirmado tem cobertura planejada; cada tarefa tem conclusão verificável e rastreabilidade direta ou habilitadora.
- IDs são únicos no seu tipo, referências existem, o grafo não tem ciclos e a ordem respeita dependências e restrições.
- Nenhuma tarefa dependente de questão bloqueante aparece liberada; ausência de bloqueios não significa autorização de implementação.
- Todo paralelismo proposto apresenta evidências e etapa de integração; sem evidências, a execução permanece sequencial.
- O mapa do app tem a entrada desta feature atualizada, sem alterar outras entradas.
- As alterações desta execução se limitam aos três documentos e à entrada no mapa, preservando alterações anteriores e conteúdo do usuário. Quando possível, compare o estado final ao inicial; não atribua mudanças preexistentes à skill.

Apresente primeiro o resumo humano (o que muda, como funciona, o que falta decidir), depois links para os documentos e o mapa, a ordem de execução em linguagem simples e as dependências externas. Informe se o planejamento está pronto para revisão ou é um rascunho com bloqueios e diga quais decisões ainda faltam.

Termine explicitamente: **“Planejamento concluído. Implementação não iniciada.”** Se houver bloqueios, use **“Rascunho de planejamento concluído com pendências. Implementação não iniciada.”** Encerre o workflow nesse ponto, sem executar tarefas, começar código ou delegar implementação.

---

# Modelos de saída

## Modelo: spec.md

~~~~markdown
# {{Nome da feature em linguagem natural}}

> Modelo: substitua os marcadores por conteúdo fundamentado. Não transforme os exemplos de IDs em requisitos. Use os IDs já existentes quando houver.

**Estado:** {{pronto para revisão | rascunho com pendências}}

## Resumo

{{Até 3 frases: o que muda para quem usa e por quê.}}

## Como funciona

```mermaid
sequenceDiagram
    actor U as {{ator}}
    participant App as {{app}}
    participant Ext as {{sistema externo, se houver}}
    U->>App: {{ação do usuário}}
    App->>Ext: {{pedido, se houver}}
    Ext-->>App: {{resposta}}
    alt {{erro relevante}}
        App-->>U: {{o que o usuário vê}}
    else sucesso
        App-->>U: {{resultado}}
    end
```

{{1 a 3 frases explicando o fluxo.}}

## Pronto quando

- {{resultado observável em linguagem simples}}
- {{...}}

## O que falta decidir

- {{pergunta em linguagem simples — quem decide — o que fica travado enquanto isso}}
- {{ou: "Nada pendente."}}

---

# Detalhes técnicos

## Estado e origem

- Solicitação e decisões confirmadas: {{síntese fiel}}.
- Repositório/área e referência da revisão, se disponível: {{contexto}}.
- Regras aplicáveis: {{AGENTS/CLAUDE.md, constitution e outras fontes ou ausências}}.

## Problema e objetivo

{{Problema, quem/processo afetado quando conhecido e resultado desejado.}}

## Contexto observado

| Fato ou fluxo atual | Evidência no repositório | Limitação ou divergência |
| --- | --- | --- |
| {{observação}} | {{caminho e símbolo/seção}} | {{limite da descoberta}} |

## Comportamento esperado

{{Fluxo esperado, entradas, saídas e mudanças visíveis, sem escolher stack.}}

## User stories, quando aplicáveis

{{Atores e benefícios confirmados; caso contrário, justificativa de não aplicação.}}

## Requisitos

| ID | Tipo | Requisito | Origem | Estado | ACs ou pendência |
| --- | --- | --- | --- | --- | --- |
| {{RF-001 ou RNF-001}} | {{funcional/não funcional}} | {{requisito sustentado}} | {{usuário/regra e fonte}} | {{confirmado/pendente}} | {{ACs ou Q}} |

## Edge cases

{{Casos pertinentes, comportamento confirmado e questões ainda abertas. Não invente regras para respostas desconhecidas.}}

## Restrições e fora de escopo

{{Restrições confirmadas e fronteira desta feature. Diferencie exclusões acordadas de propostas de exclusão.}}

## Critérios de aceitação

| ID | Requisitos | Condição e ação | Resultado verificável | Estado/pendência |
| --- | --- | --- | --- | --- |
| {{AC-001}} | {{RF/RNF}} | {{cenário}} | {{observação mensurável}} | {{confirmado ou Q}} |

## Ambiguidades e decisões

| ID | Questão/decisão | Estado e origem | Impacto | Bloqueante? Por quê? | Itens afetados | Responsável/condição de resolução |
| --- | --- | --- | --- | --- | --- | --- |
| {{Q-001 ou D-001}} | {{pergunta ou decisão}} | {{aberta/proposta/confirmada e fonte}} | {{efeito}} | {{sim/não + motivo}} | {{IDs}} | {{conhecido ou não definido}} |

## Dependências externas

| ID | Dependência | Uso existente ou proposto | Disponibilidade/evidência | Efeito da indisponibilidade | Itens bloqueados e liberação |
| --- | --- | --- | --- | --- | --- |
| {{EXT-001}} | {{serviço, acesso, equipe ou recurso}} | {{classificação}} | {{evidência ou não confirmado}} | {{efeito conhecido ou pendência}} | {{IDs e condição}} |

## Conflitos com regras ou arquitetura

| ID | Regra documentada | Comportamento observado/solicitação | Evidências | Impacto e resolução pendente |
| --- | --- | --- | --- | --- |
| {{CON-001}} | {{regra e fonte}} | {{divergência}} | {{fontes}} | {{decisão necessária}} |

{{Se não houver itens nas tabelas de pendências, dependências ou conflitos, indique o resultado da investigação e seus limites.}}
~~~~

## Modelo: plan.md

~~~~markdown
# Plano — {{nome da feature}}

> Modelo: adapte à arquitetura descoberta e à SPEC. Substitua marcadores por conteúdo ou uma ausência/não aplicação justificada. Este plano não autoriza implementação.

**Estado:** {{pronto para revisão | rascunho com pendências}} · SPEC: [spec.md](spec.md)

## Visão geral

{{2 a 3 frases: abordagem e componentes principais, em linguagem simples.}}

```mermaid
sequenceDiagram
    actor U as {{ator}}
    participant API as {{rota/controller real}}
    participant UC as {{caso de uso}} (novo)
    participant Repo as {{repositório/adaptador}}
    participant DB as {{banco ou serviço}}
    U->>API: {{ação}}
    API->>UC: {{chamada}}
    UC->>Repo: {{operação}}
    Repo->>DB: {{consulta/escrita}}
    DB-->>Repo: {{dados}}
    UC-->>API: {{resultado}}
    API-->>U: {{resposta}}
```

{{1 a 3 frases: o que cada participante faz neste fluxo.}}

---

# Detalhes técnicos

## Referências e bloqueios

- Regras e decisões arquiteturais aplicáveis: {{fontes}}.
- Bloqueios e decisões ainda abertos: {{IDs e impactos}}.

## Arquitetura atual e componentes afetados

| Componente/área real | Responsabilidade e fluxo atual | Evidência | Efeito esperado |
| --- | --- | --- | --- |
| {{componente}} | {{comportamento}} | {{caminho/símbolo}} | {{mudança proposta}} |

## Solução proposta

{{Fluxo técnico, direção das dependências, pontos de integração e reutilização das convenções existentes. Identifique as propostas e suas premissas não confirmadas.}}

| Decisão | Justificativa e evidência | Alternativas relevantes | Estado e pendência |
| --- | --- | --- | --- |
| {{D}} | {{razão}} | {{alternativas ou não necessário}} | {{proposta/confirmada/aberta}} |

## Contratos, quando aplicáveis

| Contrato | Produtor/consumidor | Entradas/saídas | Erros/validação | Compatibilidade | Estado/pendência |
| --- | --- | --- | --- | --- | --- |
| {{interface real ou proposta}} | {{componentes}} | {{formato fundamentado ou pendente}} | {{comportamento}} | {{estratégia pertinente}} | {{D/Q}} |

## Dados e persistência, quando aplicáveis

{{Modelos afetados, mudanças propostas, migrations, compatibilidade, recuperação e decisões pendentes conforme impacto. Não crie migrations nesta etapa.}}

## Arquivos provavelmente afetados

| Caminho/componente | Existente ou novo proposto | Objetivo do arquivo | Requisitos/decisões relacionados |
| --- | --- | --- | --- |
| {{caminho seguindo a organização do projeto}} | {{classificação}} | {{responsabilidade única}} | {{IDs}} |

## Estratégia de testes e validação futura

| AC | Cenário | Nível/forma de verificação | Evidência de sucesso | Local/comando existente ou proposta | Dependências |
| --- | --- | --- | --- | --- | --- |
| {{AC}} | {{cenário}} | {{nível apropriado}} | {{resultado}} | {{fonte do comando ou proposta identificada}} | {{ambiente/EXT ou nenhuma}} |

{{Inclua regressões relevantes à mudança. Os testes acima são planejados, não executados.}}

## Riscos técnicos

| ID | Risco e evidência | Impacto | Mitigação proposta | Decisão/dependência |
| --- | --- | --- | --- | --- |
| {{RISK-001}} | {{risco pertinente}} | {{efeito}} | {{ação proporcional}} | {{IDs ou nenhuma}} |

## Estratégia de execução

{{Sequência padrão, contratos que precisam ser definidos antes dos consumidores, recursos compartilhados e integração. Remeta ao grafo e às evidências de paralelismo em tasks.md.}}

## Condições para futura implementação

{{Questões bloqueantes, decisões, acessos e verificações que precisam ser resolvidos. Mesmo sem bloqueios, a implementação exige solicitação posterior e não começa aqui.}}
~~~~

## Modelo: tasks.md

~~~~markdown
# Tarefas — {{nome da feature}}

> Modelo: são tarefas futuras, não executadas. Remova marcadores e exemplos sem uso. Um item não bloqueado não significa autorização para implementá-lo.

[SPEC](spec.md) · [Plano](plan.md)

## Resumo das tarefas

| # | O que será feito | Depende de | Situação | ID |
| --- | --- | --- | --- | --- |
| 1 | {{verbo + resultado em linguagem simples}} | — | {{pronta para começar}} | {{T-001}} |
| 2 | {{...}} | {{nome da tarefa 1}} | {{bloqueada: decisão sobre X}} | {{T-002}} |

---

# Detalhes técnicos

## Convenção

- `depende_de`: IDs de tarefas que precisam terminar antes desta tarefa.
- `bloqueado_por`: questões, decisões, conflitos ou dependências externas com condição explícita de liberação.
- Execução: sequential-by-default; parallel-by-evidence.

## Catálogo de tarefas

Repita a ficha abaixo para cada resultado revisável:

### {{T-001}} — {{verbo + resultado em linguagem natural}}

- **Descrição:** {{trabalho futuro e resultado}}.
- **Área responsável:** {{componente real ou investigação/decisão pertinente}}.
- **Estado de planejamento:** {{proposta sem bloqueio identificado | bloqueada}}.
- **Depende de:** {{lista de IDs ou []}}.
- **Bloqueada por:** {{Q/D/EXT/CON ou nenhuma; condição de liberação}}.
- **Condições de entrada:** {{artefatos e contratos necessários}}.
- **Leituras/contexto mínimo:** {{instruções aplicáveis, seções da SPEC/plano e fontes de código}}.
- **Arquivos/componentes esperados:** {{existentes ou novos propostos}}.
- **Limites de edição:** {{arquivos sob responsabilidade e interfaces a preservar}}.
- **Artefatos/saídas:** {{resultado esperado}}.
- **Critério de conclusão:** {{verificação objetiva do resultado}}.
- **Validação planejada:** {{cenários/comandos existentes ou proposta}}.
- **ACs relacionados:** {{ACs; para habilitadora, tarefas/requisitos que habilita}}.
- **Candidata à futura delegação:** {{sim/não e justificativa; não delegar agora}}.
- **Retorno esperado do executor:** {{resumo, arquivos alterados, evidências de validação e bloqueios}}.

## Grafo de dependências

| Tarefa | Depende de | Bloqueios externos/decisões | Justificativa das dependências |
| --- | --- | --- | --- |
| {{T}} | {{IDs ou []}} | {{IDs e condição de liberação}} | {{artefato necessário}} |

{{Uma aresta A → B significa que B depende da conclusão de A. Referências de tarefa devem existir e o grafo não pode conter ciclos.}}

## Ordem padrão sequencial

{{Ordem topológica com justificativa das restrições de recursos. Separe dependências funcionais de serialização por arquivos/ambiente compartilhados. Mostre onde os bloqueios interrompem a sequência.}}

## Paralelismo sustentado por evidência

{{Se nenhum grupo puder ser demonstrado, declare execução sequencial e o que falta investigar. Caso exista um grupo, preencha uma ficha para ele:}}

- **Grupo/tarefas:** {{IDs}}.
- **Condição de entrada:** {{predecessores concluídos e bloqueios resolvidos}}.
- **Independência no grafo:** {{ausência de dependências diretas/transitivas entre membros}}.
- **Contratos estabilizados:** {{contratos/decisões e evidências}}.
- **Propriedade de escrita:** {{arquivos por tarefa e ausência de concorrência}}.
- **Recursos compartilhados:** {{migrations, lockfiles, configuração, estado e ambientes; evidência de independência ou coordenação}}.
- **Validação independente:** {{por tarefa}}.
- **Integração posterior:** {{tarefa responsável que depende de todos os membros e valida o conjunto}}.

## Rastreabilidade

| AC confirmado | Tarefas que o atendem/validam | Cobertura e pendências |
| --- | --- | --- |
| {{AC}} | {{T-...}} | {{verificação ou bloqueio}} |

## Encerramento

{{Estado do planejamento e pendências restantes.}}

{{Use a frase aplicável: “Planejamento concluído. Implementação não iniciada.” ou “Rascunho de planejamento concluído com pendências. Implementação não iniciada.”}}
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
| {{nome}} | {{uma frase}} | {{planejada / rascunho com pendências / em implementação / pronta}} | [{{slug}}](features/{{slug}}/) |

## Propostas de arquitetura

| Proposta | Objetivo | Estado | Pasta |
| --- | --- | --- | --- |
| {{nome}} | {{uma frase}} | {{estado}} | {{link}} |

## Arquitetura vigente

{{Link para specs/architecture.md, se existir.}}
~~~~