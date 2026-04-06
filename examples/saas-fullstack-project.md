# Example: Applying Context-OS to a SaaS Full-Stack Project

This example shows Context-OS applied to a multi-tenant B2B analytics platform
built with Next.js, tRPC, Prisma, and PostgreSQL.

## Before (Single CLAUDE.md)

- 180 lines, ~2,500 tokens
- Entire file loaded every conversation
- Coding conventions, API patterns, database schema, auth rules, deployment config — all in one file

## After

### CLAUDE.md (L1 — ~200 tokens)

```markdown
# Acme Analytics

Multi-tenant B2B analytics platform. Next.js 14 + tRPC + Prisma + PostgreSQL.

## Core Rules
- All queries must include tenantId — multi-tenancy is non-negotiable
- TypeScript strict mode — catches null errors at compile time
- Feature flags for all new features — enables safe rollouts

## Routing Table
| Task Type | Reference |
|-----------|-----------|
| Architecture / data flow | → .claude/index/architecture.md |
| TypeScript / coding style | → .claude/index/conventions.md |
| Database / Prisma | → .claude/index/database.md |
| Auth / multi-tenancy | → .claude/index/auth.md |
| API routes / tRPC | → .claude/index/api.md |
| CI/CD / deployment | → .claude/index/workflows.md |
```

### .claude/index/database.md (L2 — ~400 tokens)

```markdown
# Database & Prisma

> Load condition: When working with Prisma schema, database queries, migrations, or data modeling

## Summary
- Every model must have tenantId (multi-tenant isolation)
- Use Prisma transactions for multi-table writes
- Soft delete (deletedAt) for user-facing records

## Rules
- Never use raw SQL unless Prisma can't express the query
- Always index foreign keys and frequently filtered columns
- Migrations require review before merging to main

## Detailed References
| Topic | Document | When |
|-------|----------|------|
| Schema conventions | → ../specs/prisma-schema.md | Modifying schema |
| Query patterns | → ../specs/query-patterns.md | Complex queries |
| Migration workflow | → ../specs/migration-workflow.md | Creating migrations |
```

### .claude/index/auth.md (L2 — ~350 tokens)

```markdown
# Auth & Multi-Tenancy

> Load condition: When implementing authentication, authorization, tenant isolation, or role-based access

## Summary
- JWT tokens carry tenantId + userId + role
- Middleware validates tenant context on every API request
- Row-level security via Prisma middleware

## Rules
- Never trust client-side tenant claims — always verify server-side
- Admin roles scoped per tenant, not global
- Session tokens expire after 24h, refresh tokens after 30d

## Detailed References
| Topic | Document | When |
|-------|----------|------|
| Auth flow diagram | → ../specs/auth-flow.md | Changing auth logic |
| RBAC matrix | → ../specs/rbac-matrix.md | Adding new roles/permissions |
```

## Optimization Report

```
📊 Context-OS Optimization Report
════════════════════════════════════

[Token Efficiency]
  Original context size:    2,500 tokens
  Optimized L1 size:        200 tokens
  Token savings:            ~92% per conversation
  Context density:          3 core rules / 200 tokens

[Layer Composition]
  L1 Register:  200 tokens — OK
  L2 Cache:     6 files, 2,300 tokens total
  L3 RAM:       8 files, 10,400 tokens total
  Disk:         Empty (populate as project grows)

[Estimated Token Load by Task]
  Database migration:    200 + 400 + 800 = ~1,400 tokens
  Auth feature:          200 + 350 + 700 = ~1,250 tokens
  General coding:        200 + 380       = ~580 tokens
  Full context (old):    2,500 tokens (every time)
```

---

# Example: Applying Context-OS to a Python Monorepo

A data engineering team with a Python monorepo containing multiple services,
shared libraries, and data pipelines.

## Before (Single CLAUDE.md)

- 250 lines, ~3,200 tokens
- Service-specific rules mixed with shared conventions
- Pipeline configs, API specs, and infra docs all inline

## After

### CLAUDE.md (L1 — ~180 tokens)

```markdown
# DataCo Platform

Python monorepo: 3 services + shared libs + data pipelines. Python 3.12 + FastAPI + SQLAlchemy + Airflow.

## Core Rules
- Shared code goes in libs/ — never duplicate across services
- Type hints on all public functions — mypy strict mode
- All pipeline DAGs must be idempotent — safe to re-run

## Routing Table
| Task Type | Reference |
|-----------|-----------|
| Monorepo structure | → .claude/index/architecture.md |
| Python style / typing | → .claude/index/conventions.md |
| Data pipelines / Airflow | → .claude/index/pipelines.md |
| API services / FastAPI | → .claude/index/api.md |
| Infrastructure / Docker | → .claude/index/infra.md |
```

### Token Load Comparison

| Task | Before (monolithic) | After (Context-OS) | Savings |
|------|--------------------|--------------------|---------|
| Fix pipeline DAG | 3,200 tokens | 180 + 420 + 900 = **1,500** | 53% |
| Add API endpoint | 3,200 tokens | 180 + 380 + 750 = **1,310** | 59% |
| Update shared lib | 3,200 tokens | 180 + 350 = **530** | 83% |
| Quick style check | 3,200 tokens | 180 + 300 = **480** | 85% |
