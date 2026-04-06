# Detailed Layer Writing Guidelines

This document supplements SKILL.md's writing principles with concrete examples.
Refer to this when you need specific examples for each layer.

---

## L1 Register — CLAUDE.md Detailed Guide

### Good Example

```markdown
# Acme SaaS Platform

Multi-tenant B2B analytics platform. Next.js + tRPC + Prisma + PostgreSQL.

## Core Rules
- All API routes must validate tenant context — multi-tenancy is non-negotiable
- TypeScript strict mode everywhere — catches null errors at compile time
- Feature flags for all new features — enables safe rollouts

## Routing Table
| Task Type | Reference |
|-----------|-----------|
| Architecture / data flow | → .claude/index/architecture.md |
| TypeScript / coding style | → .claude/index/conventions.md |
| CI/CD / deployment | → .claude/index/workflows.md |
| Database / migrations | → .claude/index/database.md |
| Auth / multi-tenancy | → .claude/index/auth.md |
```

### Bad Example (avoid this)

```markdown
# Acme SaaS Platform

## Project Overview
This project is a multi-tenant B2B analytics platform built with Next.js...
We use tRPC for type-safe API communication between frontend and backend...
The database layer uses Prisma ORM with PostgreSQL...
(50 lines of verbose introduction)

## Coding Conventions
- Naming: PascalCase for components, camelCase for functions...
- Folder structure: src/app, src/components, src/lib, src/server...
(100 lines of detailed rules)

## API Design
- All tRPC routes follow this pattern...
(200 lines of API documentation)
```

Why this is bad: The entire document loads every conversation. Coding conventions are only needed when coding, API design only when working on APIs — yet they always consume tokens.

---

## L2 Cache — index/ File Detailed Guide

### Writing Load Conditions

Load conditions are triggers that help Claude decide "should I read this file or not?"
Too broad causes unnecessary loading. Too narrow causes misses.

**Good load condition:**
```
> Load condition: When writing, modifying, or reviewing API route handlers
```

**Too broad:**
```
> Load condition: When doing anything code-related
```

**Too narrow:**
```
> Load condition: When creating a new tRPC router with Zod validation
```

### Index File Example

```markdown
# Database & Migrations

> Load condition: When working with Prisma schema, database queries, migrations, or data modeling

## Summary
- All models must include tenantId for multi-tenant isolation
- Use Prisma transactions for multi-table writes
- Migrations require review before merging to main

## Rules
- Never use raw SQL unless Prisma can't express the query
- Always add indexes for foreign keys and frequently filtered columns
- Soft delete (deletedAt) for user-facing records, hard delete for system records

## Detailed References
| Topic | Document | When |
|-------|----------|------|
| Schema conventions | → ../specs/prisma-schema.md | Modifying the schema |
| Query patterns | → ../specs/query-patterns.md | Writing complex queries |
| Migration guide | → ../specs/migration-workflow.md | Running or creating migrations |
```

---

## L3 RAM — specs/ File Detailed Guide

### Structure Pattern

```markdown
# Prisma Schema Conventions

> Purpose: Ensure consistent schema design across all database models

## Required Fields for Every Model
{detailed content}

## Naming Conventions
{specific examples}

## Anti-Patterns
{what to avoid and why}

## Related Documents
- Database overview: → ../index/database.md
- Migration template: → ../store/templates/migration-template.sql
```

### Code Block Separation Rule

If an inline code block exceeds 20 lines, split it to store/:

**Before separation (in specs/):**
```markdown
## Seed Data Script
Use the seed template for initial data setup:
→ store/scripts/seed-template.ts
```

**After separation (actual file in store/):**
```typescript
// store/scripts/seed-template.ts
import { PrismaClient } from '@prisma/client'

const prisma = new PrismaClient()

async function main() {
  // 50+ lines of seed logic
}

main()
```

---

## Disk — store/ Directory Detailed Guide

### Directory Structure

```
store/
├── scripts/       # Build scripts, automation tools, utilities
├── templates/     # Code templates, boilerplate
└── examples/      # Reference examples, pattern samples
```

### Access Pattern

Files in store/ must always be explicitly referenced from an upper layer document.
Don't read them "just in case" — only access when a specs/ document says "read this file."

---

## Recommended Structure by Project Size

### Small (CLAUDE.md under 200 tokens)
No hierarchy needed. A single CLAUDE.md is sufficient.

### Medium (200-1000 tokens)
L1 + L2 two-tier is enough. Add specs/ and store/ only when needed.

### Large (1000+ tokens)
Use all four layers. Regular optimization recommended.
