---
name: specdd-feature
description: Planeje uma feature com SpecDD a partir da solicitação do usuário e da arquitetura real do repositório. Gere spec.md, plan.md e tasks.md, com dependências e preparação para futura delegação, sem implementar código. Use para especificar ou planejar features; não para executar tarefas de implementação já definidas.
---

# SpecDD Feature Planning

Transforme a feature descrita na mensagem atual em três documentos coerentes e rastreáveis. Adapte o planejamento ao repositório, sem presumir linguagem, framework, banco, frontend, backend, infraestrutura ou disponibilidade de subagentes. Escreva no idioma do usuário, salvo convenção explícita do projeto.

## Limite desta etapa

Esta skill termina no planejamento. Crie ou atualize somente `spec.md`, `plan.md` e `tasks.md` da feature no destino determinado abaixo. Não altere código de produto, testes, schemas, migrations, dependências, lockfiles, configuração, infraestrutura ou instruções do repositório. Não implemente protótipos nem execute as tarefas geradas.

Inspecione o repositório com operações de leitura. Não instale ferramentas, execute scripts com efeitos colaterais, aplique migrations ou consulte serviços externos com credenciais apenas para descobrir a arquitetura. Planejar testes é suficiente nesta etapa; não execute a implementação para validá-la. Não copie segredos para os documentos.

Uma revisão ou aprovação dos documentos não inicia implementação dentro deste workflow. Uma solicitação posterior explícita de implementação deve usar outro workflow.

## 1. Identifique o contexto e as regras

1. Extraia a ideia, o problema, os resultados desejados e as restrições da solicitação atual e das decisões já confirmadas na conversa. Não use uma feature de exemplo como solicitação real.
2. Localize a raiz do repositório e a área afetada. Em monorepos, identifique os pacotes envolvidos e suas fronteiras. Se houver vários repositórios plausíveis, peça a localização e continue apenas a descoberta que não depende dessa escolha.
3. Leia as instruções aplicáveis: `AGENTS.md` da raiz, dos ancestrais pertinentes e das áreas a inspecionar ou documentar, além de outras instruções apontadas pelo ambiente. Respeite seus escopos e a precedência das instruções do ambiente e do usuário.
4. Leia `specs/constitution.md`, `specs/architecture.md`, decisões arquiteturais, documentação e convenções de SpecDD quando existirem. Procure os equivalentes adotados pelo projeto. Registre ausência; não crie constitution, architecture ou AGENTS para preencher lacunas.
5. Verifique documentos existentes da mesma feature e o estado inicial das alterações locais, quando houver controle de versão. Preserve conteúdo e decisões confirmadas; não sobrescreva mudanças do usuário. Mantenha IDs existentes ao revisar e registre alterações de escopo nos próprios documentos.

Use o destino indicado pelo usuário ou pela convenção do repositório. Sem convenção, use:

```text
specs/features/<slug-da-feature>/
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

Leia e adapte os modelos de [spec.md](assets/spec.md), [plan.md](assets/plan.md) e [tasks.md](assets/tasks.md) ao produzir cada documento. São estruturas de saída, não requisitos de produto. Se o projeto tiver templates próprios, use-os e preserve os campos substantivos abaixo. Remova marcadores de preenchimento; seções condicionais podem ser resumidas como não aplicáveis com justificativa.

### `spec.md`: comportamento e escopo

Inclua problema, objetivo, comportamento atual e esperado, user stories quando úteis, requisitos funcionais e não funcionais fundamentados, edge cases pertinentes, restrições, fora de escopo e critérios de aceitação observáveis. Ligue cada requisito à solicitação ou regra existente e aos seus critérios de aceitação. Quando um requisito ainda não puder ter um critério definido, vincule a pendência que o bloqueia.

Registre explicitamente ambiguidades, decisões abertas/confirmadas/propostas, dependências externas e conflitos arquiteturais. Para dependências externas, diferencie uso existente, necessidade proposta e disponibilidade não confirmada; indique o efeito de indisponibilidade quando conhecido. Não force user stories para ferramentas internas ou mudanças sem interação humana.

### `plan.md`: solução técnica fundamentada

Parta da SPEC e das evidências da descoberta. Inclua componentes afetados, arquitetura proposta, pontos de integração, alternativas relevantes, contratos entre componentes quando aplicáveis, possíveis mudanças de dados, estratégia de testes, arquivos provavelmente afetados e riscos técnicos.

Distinga arquivos existentes de novos arquivos propostos. Para contratos, descreva produtor/consumidor, entradas, saídas, erros e compatibilidade conforme a necessidade; decisões não resolvidas permanecem pendentes. Para mudanças de dados, trate migrations, compatibilidade e recuperação proporcionalmente ao impacto; se não houver persistência afetada, explique isso. Não presuma uma API frontend/backend ou um banco onde não existam.

Associe a estratégia de testes aos ACs: cenário, nível, evidência esperada e comandos existentes, quando identificados. Não invente comandos nem declare testes executados. Marque ferramentas novas como propostas e ambientes externos necessários como dependências.

### `tasks.md`: unidades futuras de execução

Cada tarefa deve conter:

- ID, descrição/resultado e área responsável baseada nos componentes reais.
- Dependências por ID, condições de entrada e bloqueios externos ou decisões pendentes.
- Arquivos/componentes esperados, limites de edição e artefatos a produzir.
- Critério de conclusão verificável, validação planejada e ACs relacionados.
- Contexto mínimo para futura delegação: leituras necessárias, contratos a respeitar, entradas e formato do retorno.

Dimensione tarefas por resultado revisável, sem criar tarefas artificiais por arquivo ou supor uma equipe fixa de frontend/backend/QA. Uma tarefa de investigação ou decisão deve declarar o resultado necessário para desbloquear as seguintes; não finja que ela já resolveu a questão. Tarefas habilitadoras sem AC direto devem identificar as tarefas ou requisitos que habilitam.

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

- Coerência entre escopo, requisitos, contratos, plano e tarefas; propostas e pendências continuam identificadas.
- Cada AC confirmado tem cobertura planejada; cada tarefa tem conclusão verificável e rastreabilidade direta ou habilitadora.
- IDs são únicos no seu tipo, referências existem, o grafo não tem ciclos e a ordem respeita dependências e restrições.
- Nenhuma tarefa dependente de questão bloqueante aparece liberada; ausência de bloqueios não significa autorização de implementação.
- Todo paralelismo proposto apresenta evidências e etapa de integração; sem evidências, a execução permanece sequencial.
- As alterações desta execução se limitam aos três documentos, preservando alterações anteriores e conteúdo do usuário. Quando possível, compare o estado final ao inicial; não atribua mudanças preexistentes à skill.

Apresente links para os três documentos, resumo do escopo e da solução proposta, questões e conflitos pendentes, dependências externas e ordem de execução. Informe se o planejamento está pronto para revisão ou é um rascunho com bloqueios e diga quais decisões ainda faltam.

Termine explicitamente: **“Planejamento concluído. Implementação não iniciada.”** Se houver bloqueios, use **“Rascunho de planejamento concluído com pendências. Implementação não iniciada.”** Encerre o workflow nesse ponto, sem executar tarefas, começar código ou delegar implementação.
