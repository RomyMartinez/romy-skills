---
name: react-professional-architecture-refactor
description: "Help me build react proyects"
---

---
name: react-professional-architecture-refactor
description: Use when Codex needs to analyze, create, modify, or refactor code in a React project using TypeScript, Zustand, TanStack Query, and TanStack Router, especially when enforcing feature-based architecture, separating server state from client state, organizing routes/providers/configuration, moving files, or reviewing architectural compliance before and after changes.
---

# React Professional Architecture Refactor

## Core Stack

Assume this React project uses:

- React
- TypeScript
- Zustand
- TanStack Query
- TanStack Router

Prefer the repository's existing implementation patterns when they already satisfy these standards.

## Required Architecture

Use feature-based architecture:

```text
src/
  app/
    providers/
    router/
    config/
  components/
    ui/
    layout/
  features/
    feature-name/
      api/
      components/
      hooks/
      pages/
      stores/
      types/
      utils/
  hooks/
  lib/
  routes/
  stores/
  types/
  utils/
  constants/
```

Keep reusable application-wide components in `src/components`. Keep feature-specific components inside the owning `src/features/<feature>/components` directory. Put feature APIs in the owning feature's `api` directory. Put global providers in `src/app/providers`, global configuration in `src/lib` or `src/app/config`, and TanStack Router routes in `src/routes`.

Do not create empty folders or generic folders merely to match the tree. Create only what the current task needs.

## State Boundaries

Separate server state from client state.

- Use TanStack Query for API data, cache, queries, mutations, loading states, and invalidation.
- Use Zustand only for global client state such as UI state, auth client session flags, local filters, selections, or preferences.
- Do not store API response data in Zustand.
- Do not call APIs directly inside components.

Expected TanStack Query layout:

```text
src/lib/queryClient.ts
src/app/providers/QueryProvider.tsx
src/features/users/api/usersApi.ts
src/features/users/hooks/useUsers.ts
src/features/users/hooks/useCreateUser.ts
```

Expected Zustand naming:

- `useAuthStore`
- `useUiStore`
- `useFiltersStore`

Place global stores in `src/stores`. Place feature-specific stores inside the owning feature.

## Router Standards

Use TanStack Router in `src/routes`.

- Keep route files light.
- Have routes import page components from `src/features/<feature>/pages`.
- Organize guards, loaders, redirects, and route-level validation clearly.
- Do not put heavy business logic in route files.

## Coding Rules

Follow these rules for every React analysis, creation, modification, and refactor:

1. Do not put API calls inside components.
2. Do not store API data in Zustand.
3. Do not create global components when they are used by only one feature.
4. Do not create empty or vague generic folders.
5. Do not use vague names such as `data`, `helper`, `temp`, `teste`, `utils2`, or `component`.
6. Do not mix business logic with UI when it can be separated.
7. Do not create huge files with multiple responsibilities.
8. Do not change functional behavior unnecessarily.
9. Do not change visual layout without explicit authorization.
10. Always update imports after moving files.

If a user request conflicts with these standards, pause before editing, explain the conflict, and propose a more professional alternative.

## Workflow Before Edits

Before modifying files:

1. Analyze the current project structure.
2. Identify relevant architecture problems.
3. Explain the refactor plan.
4. Then apply changes.

Keep the plan scoped to the user's request. Avoid broad rewrites unless the user asks for a full architecture migration.

## Workflow After Edits

After modifying files, report:

1. Files moved.
2. Files renamed.
3. Files created.
4. Files removed.
5. Why the changes were made.
6. How broken imports were checked.
7. Whether the skill standards were followed.

Run the project's available typecheck, lint, tests, or build command when feasible. If verification cannot run, state why.
