# Plano — {{nome-da-feature}}

> Modelo: adapte à arquitetura descoberta e à SPEC. Substitua marcadores por conteúdo ou uma ausência/não aplicação justificada. Este plano não autoriza implementação.

## Estado e referências

- Estado: rascunho com pendências | pronto para revisão.
- SPEC: [spec.md](spec.md).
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

| Caminho/componente | Existente ou novo proposto | Mudança prevista | Requisitos/decisões relacionados |
| --- | --- | --- | --- |
| {{caminho}} | {{classificação}} | {{efeito}} | {{IDs}} |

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
