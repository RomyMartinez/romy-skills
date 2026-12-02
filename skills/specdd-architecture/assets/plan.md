# Plano de transição ou fundação — {{nome}}

> Modelo de saída: não implica execução. Ajuste ao modo definido; não invente migração ou dados legados em projeto vazio.

## Referências e estado

- [Proposta arquitetural](architecture.md).
- Modo e estado: {{modo; rascunho com pendências/pronto para revisão}}.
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
