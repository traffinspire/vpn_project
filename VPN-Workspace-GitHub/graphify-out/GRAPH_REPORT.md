# Graph Report - VPN  (2026-12-30)

## Corpus Check
- 12 files · ~7,677 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 145 nodes · 337 edges · 8 communities (7 shown, 1 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.8)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Python · Git
- Android · Outline
- PostgreSQL · Management API
- can_connect() · AccessTest
- Google Play · Apple
- Казахстан · Турция
- 01 · Рамки пилота · Dot · координатор проекта 
- STATUS.md · Состояние учебной ветки

## God Nodes (most connected - your core abstractions)
1. `can_connect()` - 15 edges
2. `AccessTest` - 11 edges
3. `Grant` - 3 edges
4. `Offline exercise. All inputs must come from trusted server-side state.` - 1 edges
5. `Deny missing or mismatched identity and ambiguous local timestamps.` - 1 edges

## Surprising Connections (you probably didn't know these)
- `01 · Рамки пилота` --related_topic--> `Dot`  [INFERRED]
  docs/plan.json → docs/AI-Engineering.md
- `01 · Рамки пилота` --mentions--> `Git`  [EXTRACTED]
  docs/plan.json → docs/AI-Engineering.md
- `02 · Среда и учебный цикл` --related_topic--> `Antigravity`  [INFERRED]
  docs/plan.json → docs/Decisions.md
- `02 · Среда и учебный цикл` --related_topic--> `ChatGPT`  [INFERRED]
  docs/plan.json → docs/AI-Engineering.md
- `02 · Среда и учебный цикл` --mentions--> `Windows`  [EXTRACTED]
  docs/plan.json → docs/AI-Engineering.md

## Import Cycles
- None detected.

## Communities (8 total, 1 thin omitted)

### Community 0 - "Python · Git"
Cohesion: 0.14
Nodes (29): Graphify, GitHub, Git, Codex, Antigravity, Dot, n8n, Langfuse (+21 more)

### Community 1 - "Android · Outline"
Cohesion: 0.16
Nodes (31): Outline, FastAPI, Capacitor, DNS, IPv6, APK, Android, iPhone (+23 more)

### Community 2 - "PostgreSQL · Management API"
Cohesion: 0.10
Nodes (20): PostgreSQL, Management API, Grafana, Prometheus, Sentry, pytest, Gitleaks, OpenAPI (+12 more)

### Community 3 - "can_connect() · AccessTest"
Cohesion: 0.18
Nodes (3): can_connect(), Grant, AccessTest

### Community 4 - "Google Play · Apple"
Cohesion: 0.15
Nodes (17): Google Play, Apple, D-U-N-S, Split Tunneling, Multi-Path, Multi-Hop, Xray-core, WireGuard (+9 more)

### Community 5 - "Казахстан · Турция"
Cohesion: 0.24
Nodes (12): VPS, PWA, Telegram, Казахстан, Турция, Узбекистан, Историческая модель роста и KPI, Прежние бюджеты и сроки · не суммировать (+4 more)

### Community 6 - "01 · Рамки пилота · Dot · координатор проекта "
Cohesion: 0.25
Nodes (6): Dot · координатор проекта VPN, Ограничения, Ритм, если владелец отдельно настроит поручения, 01 · Рамки пилота, 03 · Право и размещение, 05 · Спецификация VPS

## Knowledge Gaps
- **16 isolated node(s):** `Ограничения`, `Историческая модель роста и KPI`, `Docker`, `Xray-core`, `WireGuard` (+11 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 19 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `21 · Продажи и подписки` connect `PostgreSQL · Management API` to `Казахстан · Турция`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **What connects `Ограничения`, `Историческая модель роста и KPI`, `Docker` to the rest of the system?**
  _16 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Python · Git` be split into smaller, more focused modules?**
  _Cohesion score 0.13825757575757575 - nodes in this community are weakly interconnected._
- **Why does `18 · Закрытый пилот` connect `PostgreSQL · Management API` to `Python · Git`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `PostgreSQL · Management API` be split into smaller, more focused modules?**
  _Cohesion score 0.1 - nodes in this community are weakly interconnected._