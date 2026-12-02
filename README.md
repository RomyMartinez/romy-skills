# Skills da Romy

Cópia das skills locais do Codex, do Agents e do Claude, incluindo os arquivos de apoio.

## Skills incluídas

### `~/.codex/skills`

- [analizar-reel](codex/analizar-reel/SKILL.md)
- [ascii2img](codex/ascii2img/SKILL.md)
- [fal-img](codex/fal-img/SKILL.md)
- [plan-screen-with-ascii](codex/plan-screen-with-ascii/SKILL.md)
- [to-img](codex/to-img/SKILL.md)

### `~/.agents/skills`

- [orca-cli](agents/orca-cli/SKILL.md)
- [orca-computer-use](agents/orca-computer-use/SKILL.md)
- [orchestration](agents/orchestration/SKILL.md)
- [specdd-architecture](agents/specdd-architecture/SKILL.md)
- [specdd-feature](agents/specdd-feature/SKILL.md)
- [specdd-handoff](agents/specdd-handoff/SKILL.md)
- [specdd-implement](agents/specdd-implement/SKILL.md)
- [specdd-linear](agents/specdd-linear/SKILL.md)
- [specdd-review](agents/specdd-review/SKILL.md)

### Claude

Skills sincronizadas pelo Claude. Quando o `SKILL.md` coincide com a cópia do Codex ou do Agents, o link aponta para essa cópia.

- [ascii2img](codex/ascii2img/SKILL.md)
- [criar-app-mobile-sem-js](claude/criar-app-mobile-sem-js/SKILL.md)
- [deep-research](claude/deep-research/SKILL.md)
- [fal-img](codex/fal-img/SKILL.md)
- [iniciar-backend](claude/iniciar-backend/SKILL.md)
- [iniciar-frontend](claude/iniciar-frontend/SKILL.md)
- [iniciar-fullstack](claude/iniciar-fullstack/SKILL.md)
- [morning](claude/morning/SKILL.md)
- [plan-screen-with-ascii](codex/plan-screen-with-ascii/SKILL.md)
- [react-professional-architecture-refactor](claude/react-professional-architecture-refactor/SKILL.md)
- [specdd-architecture](agents/specdd-architecture/SKILL.md)
- [specdd-feature](agents/specdd-feature/SKILL.md)
- [specdd-handoff](claude/specdd-handoff/SKILL.md)
- [specdd-implement](claude/specdd-implement/SKILL.md)
- [specdd-linear](agents/specdd-linear/SKILL.md)
- [specdd-review](claude/specdd-review/SKILL.md)
- [to-img](codex/to-img/SKILL.md)
- [video-documental-remotion](claude/video-documental-remotion/SKILL.md)

Skills vinculadas em `~/.claude/skills` à instalação do Agents.

- [orca-cli](agents/orca-cli/SKILL.md)
- [orca-computer-use](agents/orca-computer-use/SKILL.md)
- [orchestration](agents/orchestration/SKILL.md)

## Como restaurar

Copie a pasta inteira da skill desejada de `codex/` para `~/.codex/skills/` ou de `agents/` para `~/.agents/skills/`.

Para o Claude Code, copie a pasta da skill indicada na lista para `~/.claude/skills/`. Para restaurar os vínculos com o Agents, instale as pastas correspondentes em `~/.agents/skills/` e recrie os links simbólicos em `~/.claude/skills/` apontando para elas.

Algumas skills dependem de ferramentas, plugins ou configurações locais descritas no respectivo `SKILL.md`.

Skills de sistema e de plugins são distribuídas pelos próprios provedores.
