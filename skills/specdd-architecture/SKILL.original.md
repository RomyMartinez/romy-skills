---
name: specdd-architecture
description: Planeje a fundação ou reestruturação arquitetural com SpecDD. Descubra o estado real, compare alternativas e produza proposta, plano de transição e tarefas. Use para planejar mudanças de serviços, camadas, dados e integrações, sem implementar.
---

# SpecDD Architecture Planning

Transforme o problema arquitetural informado pelo usuário em uma proposta fundamentada e um caminho incremental de execução futura. Esta skill também atende a projetos sem arquitetura implementada, distinguindo fundação inicial de migração. Não presuma stack, serviços, banco, infraestrutura ou ferramentas de subagentes.

## Escopo e limites

Este workflow é de descoberta e planejamento. Escreva apenas os três documentos da proposta: `architecture.md`, `plan.md` e `tasks.md`. Não mova arquivos, implemente código, crie testes ou migrations, instale dependências, altere configurações ou execute tarefas geradas. Não abra PRs, publique serviços nem faça operações externas de escrita.

Inspecione o repositório com operações de leitura. Não execute comandos do projeto com efeitos colaterais apenas para descobrir seu funcionamento. Não exponha segredos. Registre estratégias de verificação, sem declarar testes que não foram executados.

Mantenha o comportamento existente como restrição por padrão. Mudanças de comportamento só entram no plano quando solicitadas ou confirmadas pelo usuário; diferencie-as das mudanças estruturais. Revisar ou aprovar a proposta não inicia implementação neste workflow. Uma solicitação explícita posterior de execução deve usar outro workflow.

## 1. Delimite o problema e descubra as regras

- Extraia da solicitação o problema, o resultado pretendido, as restrições e as escolhas explícitas. Exemplos e ideias exploratórias são propostas, não decisões obrigatórias. Não volte a perguntar sobre escolhas já confirmadas.
- Localize a raiz e os componentes envolvidos. Se o repositório não estiver disponível ou houver várias localizações plausíveis, peça o caminho; não invente o estado atual. Continue apenas o escopo conceitual que não dependa dessa descoberta e marque-o como rascunho.
- Leia `AGENTS.md` e instruções aplicáveis aos ancestrais, áreas afetadas e destino da documentação, respeitando seus escopos. Leia `specs/constitution.md`, `specs/architecture.md`, ADRs, documentação, convenções e equivalentes quando existirem. Registre ausências; não crie regras permanentes para preenchê-las.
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

Leia e adapte [architecture.md](assets/architecture.md). Se houver template do projeto, use-o preservando os campos substantivos.

Documente problema, objetivos e ACs, estado atual, alternativas, recomendação, arquitetura alvo, responsabilidades e dependências, decisões, restrições, fora de escopo, riscos e pendências. Diferencie componentes existentes, modificados, novos e candidatos a remoção. Relacione as mudanças aos objetivos; evite diagramas ou catálogos sem consequência para a decisão.

Defina contratos entre componentes conforme necessário: produtor/consumidor, entradas e saídas, erros, compatibilidade e tratamento de falhas. Nomeie interfaces como propostas quando ainda não existirem. Não invente endpoints ou formatos de dados para completar uma tabela.

Para serviços separados, registre quem autentica a identidade, quem autoriza cada operação, como se comunicam e quais fronteiras são confiáveis. Segurança não pertence exclusivamente ao serviço de autenticação. Para dados compartilhados, defina proprietário de leitura/escrita, invariantes, consistência e propriedade de migrations. Não deixe múltiplos escritores implícitos.

Inclua infraestrutura, entrega e observabilidade somente na medida em que a proposta as afete. Marque seções como não aplicáveis ou não confirmadas, com motivo, sem transformar toda mudança arquitetural em auditoria geral de segurança ou operação.

## 5. Planeje uma transição verificável

Leia e adapte [plan.md](assets/plan.md). Parta dos objetivos, decisões e evidências da proposta.

Para **reestruturação**, organize etapas incrementais com estado anterior/posterior, pré-condições, arquivos e contratos afetados, critério de avanço e falhas relevantes. Planeje coexistência e compatibilidade quando necessárias; remoções e desativação vêm depois da validação dos consumidores e dados afetados.

Para mudanças de dados, trate evolução de schema, migração/backfill, validação, propriedade de escrita e consequências de escritas durante a transição quando aplicáveis. Não apresente rollback como possível se a mudança perder dados ou for irreversível: indique a limitação e uma recuperação realista. Defina gatilhos para interrupção e recuperação proporcionalmente ao risco.

Para **fundação inicial**, substitua migração por etapas de criação e integração mínima, guiadas por um fluxo representativo do produto. Não invente coexistência, dados legados ou procedimentos de rollback de uma aplicação inexistente. A construção completa de todas as capacidades do produto fica fora do plano de fundação, salvo pedido explícito.

Associe ACs às validações futuras: comportamento preservado, compatibilidade de contratos, invariantes de dados e fluxo entre componentes conforme o impacto. Use comandos existentes quando encontrados, cite a origem e identifique qualquer ferramenta ou teste novo como proposta. Registre dependências de ambientes externos e não afirme validações executadas.

## 6. Prepare tarefas e dependências para execução futura

Leia e adapte [tasks.md](assets/tasks.md). Cada tarefa deve produzir um resultado revisável e indicar ID, descrição, área real, dependências, entradas, arquivos/componentes, limites de edição, saída, critério de conclusão, validação e ACs. Tarefas habilitadoras devem apontar os objetivos ou tarefas que habilitam, mesmo sem AC direto.

Modele um grafo dirigido acíclico e uma ordem topológica. `depende_de` contém IDs de tarefas predecessoras. Registre bloqueios de decisão, acesso ou dependência externa separadamente, com condição de liberação. Não declare liberadas tarefas dependentes de bloqueios não resolvidos.

Use **sequential-by-default** e **parallel-by-evidence**. Só proponha paralelismo com ausência de dependência direta/transitiva, contratos definidos, propriedade de edição sem sobreposição e recursos independentes ou coordenação explícita. Considere migrations, lockfiles, configuração, estado e ambientes compartilhados. Documente evidências e uma tarefa posterior de integração que dependa dos resultados do grupo. Se não houver evidência, mantenha a sequência. Distinga dependência funcional de simples serialização por recurso compartilhado.

Prepare candidatos à futura delegação com leituras necessárias, entradas, contratos, arquivos permitidos, ACs e retorno esperado: alterações, evidências de validação e bloqueios. Não crie agentes, chats ou worktrees para executar o plano agora. A futura execução pode ser feita por um único agente; não presuma delegação disponível ou autorizada.

## 7. Revise e encerre

Verifique coerência entre objetivos, decisões, arquitetura alvo, etapas e tarefas; evidência para conclusões; rastreabilidade dos ACs; referências de IDs; ausência de ciclos; ordem válida; e paralelismo sustentado por evidências. Confira que preservação de comportamento, compatibilidade e recuperação foram consideradas onde necessárias, sem prometer o que não é possível.

Remova marcadores dos modelos. Preserve conteúdo e alterações anteriores do usuário. Confirme, quando possível, que as mudanças desta execução se limitam aos três documentos da proposta. Não promova a proposta a arquitetura vigente nem altere constitution ou AGENTS nesta etapa.

Entregue links para os três documentos, diagnóstico, recomendação e razões, etapas propostas, decisões pendentes e limites da descoberta. Informe se o planejamento está pronto para revisão ou é um rascunho com bloqueios.

Termine explicitamente com **“Planejamento arquitetural concluído. Implementação e migração não iniciadas.”** Se houver bloqueios, use **“Rascunho de planejamento arquitetural concluído com pendências. Implementação e migração não iniciadas.”** Encerre sem executar tarefas.
