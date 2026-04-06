---
name: context-os
description: |
  Design and manage project CLAUDE.md and documentation using computer memory hierarchy principles (Register → Cache → RAM → Disk).
  Treats the LLM context window as memory: frequently needed info stays in upper layers, long code and detailed specs go to lower layers.

  MUST use this skill when:
  - "Set up CLAUDE.md", "create project doc structure", "organize CLAUDE.md"
  - "Project setup", "configure claude", "structure claude files"
  - "Docs are too long", "CLAUDE.md got huge", "optimize context"
  - "Restructure existing project docs", "organize md files", "document hierarchy"
  - Any request about project initialization, doc structure design, or CLAUDE.md optimization
  - Keywords like "memory hierarchy", "cache structure", "context-os" appear
---

# Context-OS: Memory Hierarchy for Project Documentation

## Core Philosophy

Every time an LLM reads a file, tokens are loaded into the context window. This is fundamentally the same problem as a CPU loading data into memory. Just as an OS manages access costs through registers → L1/L2 cache → RAM → disk, structuring project documentation the same way dramatically improves Claude's performance.

**Why this matters:** Dumping all rules, specs, and code into CLAUDE.md wastes thousands of tokens every conversation. Only about 10% is actually needed for any given task. This skill designs documents around the principle: "load only the depth you need, only when you need it."

---

## Memory Hierarchy Structure

```
project/
├── CLAUDE.md                    ← L1 Register (always loaded)
├── .claude/
│   ├── index/                   ← L2 Cache (conditionally loaded)
│   │   ├── architecture.md
│   │   ├── conventions.md
│   │   ├── workflows.md
│   │   └── domains.md
│   ├── specs/                   ← L3 RAM (loaded on demand)
│   │   ├── api-design.md
│   │   ├── component-guide.md
│   │   └── testing-strategy.md
│   └── store/                   ← Disk (loaded last resort)
│       ├── scripts/
│       ├── templates/
│       └── examples/
```

### Role of Each Layer

| Layer | OS Analogy | Token Budget | Contents | Load Timing |
|-------|-----------|-------------|----------|-------------|
| L1 | Register | ~200 tokens | Project identity, 3-5 core rules, routing table | **Always** (CLAUDE.md) |
| L2 | Cache | ~500 tokens/file | Domain summaries, conventions, workflows | **When task type matches** |
| L3 | RAM | ~2000 tokens/file | Detailed specs, API docs, component guides | **When working in that area** |
| Disk | Disk | Unlimited | Scripts, templates, long code examples | **On explicit request** |

---

## Execution Modes

This skill operates in two modes. Determine the appropriate mode from the user's request.

### Mode A: Init — New Project Setup

Build the memory hierarchy from scratch for a new project.

### Mode B: Restructure — Existing Project Reorganization

Analyze existing CLAUDE.md or documentation and redistribute into the memory hierarchy.

---

## Mode A: Init — New Project Setup

### Step 1. Gather Project Info

Confirm the following with the user:
- Project name and one-line description
- Tech stack (e.g., React + Next.js, Python + FastAPI, Unity + WebGL)
- Primary work types (e.g., full-stack dev, API development, data pipeline)
- Any special conventions or rules

### Step 2. Create L1 Register — CLAUDE.md

Keep CLAUDE.md **as short as possible**. Follow this template:

```markdown
# {Project Name}

{One-line description}

## Core Rules
- {Rule 1}
- {Rule 2}
- {Rule 3}

## Routing Table
| Task Type | Reference |
|-----------|-----------|
| Architecture / structure | → .claude/index/architecture.md |
| Coding conventions / style | → .claude/index/conventions.md |
| Workflows / deployment | → .claude/index/workflows.md |
| {Domain-specific task} | → .claude/index/{domain}.md |
```

Keep this file within 150-250 tokens. The guiding principle: "If you need more detail, follow the routing table to the relevant document."

### Step 3. Create L2 Cache — index/ Directory

Each index file follows this structure:

```markdown
# {Domain Name}

> Load condition: {When to read this file}

## Summary
{3-5 lines of essential info for this domain}

## Rules
{Rules specific to this domain}

## Detailed References
| Topic | Document |
|-------|----------|
| {Topic 1} | → ../specs/{filename}.md |
| {Topic 2} | → ../specs/{filename}.md |
```

Keep each index file under 500 tokens. Write clear load conditions so Claude doesn't read files unnecessarily.

### Step 4. Create L3 RAM — specs/ Directory

Generate detailed spec documents as needed. Each file should:
- State "why you're reading this" in one line at the top
- Contain actionable detail for the actual work
- Reference store/ scripts or templates at the bottom (if applicable)

### Step 5. Disk Structure Setup

The store/ directory holds actual long code, templates, and examples. These files should only be read when explicitly referenced by specs/ documents.

On initial setup, create empty directories and guide the user to populate them as the project progresses.

### Step 6. Output Init Report

After creation, output an optimization report (same format as Restructure Mode Step 5).
For Init mode, calculate "original context size" as the estimated tokens if all content were in a single CLAUDE.md.

---

## Mode B: Restructure — Existing Project Reorganization

### Step 1. Analyze Current State

Scan the existing project documentation:

1. **Read CLAUDE.md**: Assess content and token count
2. **Scan related md files**: `.claude/` directory, README, docs/, etc.
3. **Infer project structure**: Key directories, tech stack

### Step 2. Token Analysis Report

Present the analysis to the user:

```
📊 Current Documentation Analysis
───────────────────────────────────
CLAUDE.md: {N} lines / ~{T} tokens  ← {status}
- Core rules: {N} (appropriate / excessive)
- Inline code/scripts: {N} lines ← candidates for L3/Disk
- Domain content: {list domains}

Related documents:
- {filename}: {lines} / {tokens} / {status}

🔄 Recommendation:
- {N} lines can be moved to lower layers
- Expected CLAUDE.md size: {current T} tokens → {optimized T} tokens
```

### Step 3. Propose Restructuring Plan

Show a concrete plan for what moves where, and get user approval.

Classification criteria:
- **Keep in L1**: Project identity, universal rules, routing table
- **Move to L2**: Domain-specific rules, convention summaries
- **Move to L3**: Detailed API specs, component guides, testing strategies
- **Move to Disk**: Inline code blocks, long examples, scripts, templates

### Step 4. Execute After Approval

Once the user approves:
1. Create new directory structure
2. Distribute content across layers
3. Refactor CLAUDE.md into routing table format
4. Add load conditions and cross-reference links to each layer file

### Step 5. Output Optimization Report

After restructuring, output the following report. This is the key deliverable that makes the skill's value immediately tangible.

```
📊 Context-OS Optimization Report
════════════════════════════════════

[Token Efficiency]
  Original context size:    {original tokens} tokens
  Optimized L1 size:        {L1 tokens} tokens
  Token savings:            ~{savings}% per conversation
  Context density:          {N} core rules / {L1 tokens} tokens (before: {N} rules / {original} tokens)

[Layer Composition]
  L1 Register:  {L1 tokens} tokens — {status}
  L2 Cache:     {count} files, {tokens} tokens total
  L3 RAM:       {count} files, {tokens} tokens total
  Disk:         {count} files

[Routing Efficiency]
  Domain indexes:    {N} created
  Reachability:      All sub-documents {OK / warning}
  Circular refs:     {none / found}

[Information Integrity]
  Preservation rate:   {100% or specific figure}
  Missing content:     {none or specific items}

[Estimated Token Load by Task]
  API work:          L1({T}) + L2({T}) + L3({T}) = ~{total} tokens
  Build/deploy:      L1({T}) + L2({T}) = ~{total} tokens
  General coding:    L1({T}) + L2({T}) = ~{total} tokens
```

Use scripts/count_tokens.py for token estimation if available. Otherwise estimate: ~1.3 tokens per English word, ~4 tokens per CJK character.

### Step 6. Verification

After the report, do a final check:
- CLAUDE.md is within 250 tokens
- All sub-documents are reachable from the CLAUDE.md routing table
- No information was lost (all original content preserved somewhere)
- No circular references

---

## Semi-Automatic Optimization (Analyze)

As a project evolves, the document hierarchy may drift from its optimal state. When the user requests "optimize docs", "check hierarchy", etc., perform the following:

### File Size Monitoring
- L2 file exceeds 500 tokens → suggest splitting
- L3 file exceeds 2000 tokens → promote summary to L2, keep detail in L3
- CLAUDE.md has content beyond the routing table → suggest moving to lower layers

### Optimization Report Format

```
🔍 Hierarchy Optimization Analysis
────────────────────────────────────
[warning] .claude/index/conventions.md: 780 tokens (over 500 budget)
  → Suggestion: Split CSS rules into specs/css-conventions.md

[warning] CLAUDE.md: 350 tokens (over 250 budget)
  → Suggestion: Move recently added build rules to index/workflows.md

[ok] .claude/index/architecture.md: 420 tokens
[ok] .claude/specs/api-design.md: 1,800 tokens
```

All changes require user approval before execution.

---

## Writing Principles

### Writing CLAUDE.md (L1)
- **Shorter is better.** This is the starting point for every conversation, so it consumes tokens every time.
- Maximum 5 rules. Push the rest to L2.
- Adding a short "why" makes Claude follow rules better (e.g., "Use TypeScript strict mode — catches 90% of null errors at compile time").
- The routing table is a simple mapping: task type → file path.

### Writing L2 Indexes
- Put the load condition at the very top. This lets Claude quickly decide "should I read this?"
- Focus summaries on "the most common mistakes in this domain."
- Include "when to read" alongside L3 reference links.

### Writing L3 Specs
- Include actionable, specific information ready for immediate use.
- If a code block exceeds 20 lines, split it to store/ and leave only the path.
- One-line purpose at the top, related document links at the bottom.

### Prefetch Pattern
If certain files are frequently needed together, add prefetch hints in L2 indexes:

```markdown
> Also useful for this task: specs/api-design.md, specs/error-handling.md
```

---

## Notes

- Token estimation: ~1.3 tokens per English word, ~4 tokens per CJK character.
- This structure works in both Claude Code (.claude/ directory) and Cowork environments.
- For small projects (CLAUDE.md under 200 tokens), hierarchy is unnecessary. In that case, advise: "L1 alone is sufficient for now."
