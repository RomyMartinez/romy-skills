# Bibliotecas recomendadas

**Núcleo** (o script já instala): shadcn/ui + Tailwind, TanStack Query, Zod, React Hook Form, Zustand, next-themes, lucide-react, Prettier, Vitest + Testing Library.

Recomende as demais **conforme a necessidade aparecer**, explicando o problema que cada uma resolve. Não instale preventivamente: dependência parada é superfície de bug e de atualização.

| Necessidade | Escolha | Por que / quando | Alternativa |
|---|---|---|---|
| Chat / streaming com IA | **Vercel AI SDK** (`ai`, `@ai-sdk/react` → `useChat`) | Consome stream do backend LangChain/FastAPI com estado de mensagens pronto | `fetch` + `ReadableStream` manual |
| Estado na URL (filtros, abas, paginação) | **nuqs** | Estado tipado na query string; link compartilhável e botão voltar funcionando | `useSearchParams` puro |
| Tabelas com ordenação/filtro | **TanStack Table** | Headless: combina com shadcn (`data-table`) | AG Grid (pesado, para planilhas) |
| Gráficos | **Recharts** (via `shadcn chart`) | Já tem tema integrado aos tokens | Tremor, ECharts |
| Animação | **Motion** (`motion/react`) | API declarativa, layout animations | CSS puro para casos simples |
| Toasts | **sonner** (já vem com shadcn) | | |
| Datas | **date-fns** | Funções puras, tree-shakeable, `locale/pt-BR` | Day.js |
| Autenticação | **Auth.js** ou **Better Auth** | Se o backend não cuidar de auth. Se cuidar (JWT do FastAPI), guarde o token em cookie httpOnly | Clerk (pago, rápido) |
| Testes E2E | **Playwright** | Navegador real, roda no CI | Cypress |
| Mock de API em dev/teste | **MSW** | Intercepta `fetch`; desenvolve o front sem o back pronto | |
| Lint + format numa ferramenta | **Biome** | Muito mais rápido. Troca ESLint+Prettier, mas perde regras específicas do Next | manter ESLint |
| Internacionalização | **next-intl** | Integra com App Router e Server Components | |
| Ícones | **lucide-react** (já incluído) | Padrão do shadcn | |

## Como explicar uma recomendação

Formato curto: **problema → biblioteca → por que ela e não a alternativa → custo**. Exemplo:

> Os filtros da tabela somem quando você recarrega a página. O **nuqs** guarda filtro na URL com tipo seguro, então recarregar ou mandar o link mantém o estado. A alternativa (`useSearchParams`) exige converter string↔número na mão em todo lugar. Custo: +1 dependência pequena.
