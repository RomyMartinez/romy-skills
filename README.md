# Skills da Romy

As skills para Codex, Agents e Claude ficam em [`skills/`](skills/). Cada skill tem uma pasta com `SKILL.md` e os arquivos de apoio.

## Skills

- [analizar-reel](skills/analizar-reel/SKILL.md)
- [ascii2img](skills/ascii2img/SKILL.md)
- [criar-app-mobile-sem-js](skills/criar-app-mobile-sem-js/SKILL.md)
- [deep-research](skills/deep-research/SKILL.md)
- [fal-img](skills/fal-img/SKILL.md)
- [iniciar-backend](skills/iniciar-backend/SKILL.md)
- [iniciar-frontend](skills/iniciar-frontend/SKILL.md)
- [iniciar-fullstack](skills/iniciar-fullstack/SKILL.md)
- [morning](skills/morning/SKILL.md)
- [orca-cli](skills/orca-cli/SKILL.md)
- [orca-computer-use](skills/orca-computer-use/SKILL.md)
- [orchestration](skills/orchestration/SKILL.md)
- [plan-screen-with-ascii](skills/plan-screen-with-ascii/SKILL.md)
- [react-professional-architecture-refactor](skills/react-professional-architecture-refactor/SKILL.md)
- [specdd-architecture](skills/specdd-architecture/SKILL.md)
- [specdd-feature](skills/specdd-feature/SKILL.md)
- [specdd-handoff](skills/specdd-handoff/SKILL.md)
- [specdd-implement](skills/specdd-implement/SKILL.md)
- [specdd-linear](skills/specdd-linear/SKILL.md)
- [specdd-review](skills/specdd-review/SKILL.md)
- [to-img](skills/to-img/SKILL.md)
- [video-documental-remotion](skills/video-documental-remotion/SKILL.md)

## Coleções externas

- [Matt Pocock Skills](skills/matt-pocock/README.md) — 27 skills da coleção publicada, versão 1.3.2. [Commit de origem](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643) · [Licença MIT](skills/matt-pocock/LICENSE)
- [pstack, de Lauren Tan](skills/lauren-tan-pstack/README.md) — 59 skills, versão 0.15.50. [Commit de origem](https://github.com/cursor/plugins/tree/398a4386fc824cb5e5aa538b156fccc93c73857a/pstack) · [Licença MIT](skills/lauren-tan-pstack/LICENSE)

As pastas preservam a estrutura original das skills e os arquivos de apoio. Para restaurar no Codex, copie cada coleção para `~/.codex/skills/`. Ao usar as duas juntas, copie `tdd` e `teach` apenas da coleção do Matt para evitar nomes duplicados. O repositório guarda as duas versões. Fluxos do pstack como `recall` e `setup-pstack` consultam caminhos e recursos próprios do Cursor.

## Como instalar

Copie a pasta inteira de `skills/<nome>/` para a pasta usada pela sua ferramenta.

- Codex: `~/.codex/skills/`
- Agents: `~/.agents/skills/`
- Claude Code: `~/.claude/skills/`

Se uma instalação já usa um link simbólico para outra, atualize o destino do link. Consulte o `SKILL.md` para verificar as dependências e configurações de cada skill.

Para sincronização automática, monitore mudanças em `skills/<nome>/`, incluindo os arquivos de apoio, e copie a skill para os destinos em que você a utiliza.
