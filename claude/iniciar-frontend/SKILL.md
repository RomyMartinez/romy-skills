---
name: iniciar-frontend
description: Cria a pasta frontend/ de um projeto com Next.js (App Router, TypeScript, Tailwind v4, shadcn/ui, pnpm), estrutura por feature, TanStack Query, Zod, design system com tokens e CLAUDE.md próprio, já rodando e conectado ao backend. Use sempre que a Romy pedir para iniciar, criar, montar ou scaffoldar um frontend, front, app Next ou interface web num projeto, mesmo sem citar Next.js, e também quando a skill iniciar-fullstack mandar.
---

# Iniciar frontend (Next.js)

Cria `frontend/` dentro do projeto atual com uma base pronta para crescer: estrutura por feature, cliente HTTP único, design system por tokens e um exemplo real (`features/health`) mostrando o fluxo `component → hook → api → backend`.

A Romy quer **entender** as escolhas, não só copiar. Ao final, explique em poucas linhas o porquê das decisões principais (veja a seção "O que explicar").

## Entradas

| Parâmetro | Padrão | Observação |
|---|---|---|
| raiz do projeto | pasta atual | A Romy já roda a skill de dentro da pasta do projeto; o nome da pasta é o nome do projeto. Não pergunte o nome. |
| `--dir` | `frontend` | |
| `--port` | `3000` | |
| `--api-url` | `http://localhost:8000` | Precisa bater com a porta do backend. |

Quando chamada pela `iniciar-fullstack`, use os valores recebidos e **não pergunte nada**. Usada sozinha, só pergunte se houver algo ambíguo (ex.: o backend roda em outra porta).

## Passos

1. **Pré-requisitos.** Confira `node --version` (>= 20.9) e `pnpm --version`. Se faltar pnpm, sugira `corepack enable pnpm` e pare. Instalar ferramenta global na máquina dela é decisão dela.
2. **Git.** Se a pasta atual não estiver num repositório (`git rev-parse --is-inside-work-tree` falha), rode `git init -b main` antes. Se já estiver (caso da fullstack), não mexa.
3. **Scaffold.** Rode, a partir da raiz do projeto:
   ```
   python <caminho-desta-skill>/scripts/init_frontend.py --port 3000 --api-url http://localhost:8000
   ```
   O script é idempotente no sentido seguro: se `frontend/` já existir com arquivos, ele aborta sem alterar nada. Ele faz:
   - `create-next-app` com TS, Tailwind, ESLint, App Router, `src/`, Turbopack, pnpm e `--disable-git` (o git é da raiz);
   - instala TanStack Query, Zod, React Hook Form, Zustand, next-themes, lucide-react, Prettier e Vitest;
   - roda `shadcn init` + `button input label card sonner` (passo **não fatal**);
   - cria a estrutura por feature, `config/env.ts`, `lib/api-client.ts`, providers, a feature `health`, a página `/design-system`, `.env.local` e o `CLAUDE.md`;
   - roda `typecheck` e `test` no final.
   A última linha da saída é um JSON com `start`, `port` e `health_url`. A `iniciar-fullstack` usa isso.
4. **Se o shadcn falhar** (rede/proxy corporativo), o projeto roda mesmo assim. Avise a Romy e mostre o comando para rodar depois: `pnpm dlx shadcn@latest init` dentro de `frontend/`.
5. **Rodar e conferir** (só quando usada sozinha; a fullstack faz isso para os dois). Suba `pnpm dev` em segundo plano, confirme que `http://localhost:3000` responde 200 e encerre o processo.
6. **Commit** (só quando usada sozinha): `git add frontend && git commit -m "feat(frontend): scaffold Next.js"`.

## Sobre o CLAUDE.md do frontend

O Next 16 já gera `CLAUDE.md` contendo `@AGENTS.md`, e o `next dev` reescreve o bloco dentro do `AGENTS.md` com regras da versão instalada. O script mantém a linha `@AGENTS.md` no topo e acrescenta as regras do projeto embaixo. Não remova essa linha: é ela que faz o Claude ler a documentação da versão certa do Next.

## O que explicar no final

Breve, em português, focando no porquê:
- **Por feature:** tudo de uma funcionalidade numa pasta; apagar ou mover uma feature mexe num lugar só.
- **TanStack Query vs Zustand:** dado que vem do servidor tem cache, revalidação e loading, e isso é trabalho do Query. Zustand fica só para estado de interface.
- **`lib/api-client.ts`:** um único ponto de saída HTTP. Auth, headers e erro (`ApiError`, que lê o envelope `{ error: { code, message } }` do backend) ficam num lugar só.
- **Design system por tokens:** as cores são variáveis CSS em `globals.css`. Componentes usam `bg-primary`, não `bg-blue-500`, então trocar a marca é mudar um arquivo.
- **`config/env.ts` com Zod:** falha cedo e com mensagem clara se faltar variável.

Para recomendar bibliotecas além do núcleo, ou detalhar a estrutura, leia:
- `references/estrutura.md`: regras de pastas, exemplos de feature completa, Server vs Client Components.
- `references/bibliotecas.md`: bibliotecas recomendadas por necessidade, com prós e contras.
