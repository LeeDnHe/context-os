# Context-OS

> Manage your LLM context window like an operating system manages memory

Structure your project documentation as **Register → Cache → RAM → Disk** layers,
so Claude loads only what it needs, when it needs it.

## Why

Stuffing everything into CLAUDE.md wastes thousands of tokens every conversation.
Only ~10% is relevant to any given task.

Context-OS borrows from how operating systems manage memory:

| Layer | OS Analogy | Role | Token Budget |
|-------|-----------|------|-------------|
| L1 | Register | CLAUDE.md — core rules + routing table | ~200 |
| L2 | Cache | index/ — domain summaries + load conditions | ~500/file |
| L3 | RAM | specs/ — detailed specs, API docs | ~2000/file |
| Disk | Disk | store/ — long code, templates, examples | Unlimited |

## Benchmark Results

Measured with fair metrics (token efficiency, information integrity, selective loading, scalability):

| Metric | with Context-OS | without |
|--------|----------------|---------|
| Pass Rate | **100%** | 61% |
| Main doc tokens | 200–260 | 1,000–4,500 |
| Token savings | 91–97% | — |

Biggest difference: **token efficiency** and **selective loading**. Without the skill, the main document keeps growing and everything loads every time.

## Installation

### Claude Code

```bash
# From your project root
mkdir -p .claude/skills/context-os
cp -r * .claude/skills/context-os/
```

### Cowork (Claude Desktop)

Copy the skill folder to a location accessible by Cowork, or install the `.skill` package directly.

## Usage

### New Project Setup

```
"Set up CLAUDE.md and doc structure. It's a React + Next.js full-stack project
with frontend, API, database, and deployment."
```

→ Creates the full L1–L4 hierarchy and outputs an optimization report.

### Restructure Existing Project

```
"My CLAUDE.md has gotten way too long. Clean it up."
```

→ Analyzes current docs, proposes a layered restructuring plan, executes after your approval.

### Periodic Optimization

```
"Check the doc hierarchy for any issues."
```

→ Detects over-budget files and suggests splits/moves.

## Generated Structure

```
project/
├── CLAUDE.md                    ← L1: Always loaded (~200 tokens)
└── .claude/
    ├── index/                   ← L2: Conditionally loaded
    │   ├── architecture.md
    │   ├── conventions.md
    │   └── {domain}.md
    ├── specs/                   ← L3: Loaded on demand
    │   ├── api-design.md
    │   └── {detail}.md
    └── store/                   ← Disk: Loaded as last resort
        ├── scripts/
        ├── templates/
        └── examples/
```

## Included Tools

- `scripts/count_tokens.py` — Estimate token counts for files/directories and generate optimization reports
- `references/layer-guidelines.md` — Detailed writing guidelines with concrete examples for each layer

## License

MIT
