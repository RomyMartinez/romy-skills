# Estrutura do frontend (por feature)

Inspirada no **bulletproof-react** (github.com/alan2207/bulletproof-react) e em boilerplates Next 16 que adotam a mesma regra: *se é de uma feature, mora na feature; se todas usam, é compartilhado.*

## Árvore

```
src/
├── app/                      # rotas do App Router
│   ├── (marketing)/          # route group: agrupa sem mudar a URL
│   ├── (app)/dashboard/page.tsx
│   ├── (dev)/design-system/page.tsx
│   ├── layout.tsx            # Server Component + <AppProviders>
│   └── globals.css           # tokens do design system
├── features/
│   └── tasks/
│       ├── api/              # get-tasks.ts, create-task.ts → usam apiFetch
│       ├── hooks/            # use-tasks.ts (useQuery), use-create-task.ts (useMutation)
│       ├── components/       # task-list.tsx, task-form.tsx
│       ├── schemas/          # task-schema.ts (Zod; vira o tipo do form)
│       ├── stores/           # (opcional) estado de UI com Zustand
│       └── types.ts
├── components/ui/            # shadcn: primitivos sem regra de negócio
├── components/layout/
├── lib/                      # api-client.ts, utils.ts (cn)
├── hooks/                    # use-debounce.ts, use-media-query.ts
├── providers/
├── config/env.ts
└── types/
```

## Regras e o porquê

1. **`app/` só roteia.** A página importa componentes da feature e monta o layout. Lógica na rota acaba duplicada quando duas rotas precisam da mesma coisa.
2. **Sem import entre features.** `features/a` não importa de `features/b`. Isso evita dependência circular e deixa cada feature removível. Precisou compartilhar? Mova para `components/`, `lib/` ou `hooks/`.
3. **Fluxo de dados em camadas:** `component → hook → api → lib/api-client`. É o mesmo princípio do backend (responsabilidade única). Trocar REST por GraphQL muda só `api/`.
4. **Server Components por padrão.** `"use client"` só em quem usa estado, efeito ou evento. Deixe o client boundary o mais "embaixo" possível na árvore para mandar menos JS ao navegador.
5. **Feature com uma tela só?** Não precisa criar todas as subpastas. Comece com `components/` e `api/` e crie as outras quando aparecer a necessidade.

## Exemplo de feature completa (tarefas)

```ts
// features/tasks/schemas/task-schema.ts
export const taskSchema = z.object({ title: z.string().min(1, "Obrigatório") });
export type TaskInput = z.infer<typeof taskSchema>;

// features/tasks/api/create-task.ts
export const createTask = (input: TaskInput) =>
  apiFetch<Task>("/api/v1/tasks", { method: "POST", body: JSON.stringify(input) });

// features/tasks/hooks/use-create-task.ts
export function useCreateTask() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: createTask,
    onSuccess: () => qc.invalidateQueries({ queryKey: ["tasks"] }),
  });
}

// features/tasks/components/task-form.tsx  ("use client")
const form = useForm<TaskInput>({ resolver: zodResolver(taskSchema) });
```

## Quando usar Server Actions em vez de API externa

Este projeto tem um backend separado (FastAPI/Fastify), então a regra de negócio mora lá. Server Actions do Next fazem sentido para coisas **do próprio front**: revalidar cache, setar cookie, proxy fino que esconde uma chave. Não duplique regra de negócio no Next.
