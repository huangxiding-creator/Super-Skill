# Super-Skill Integration Matrix

## 51 Specialized Skills

### Core Skills (Always Available)

| Skill | Purpose |
|-------|---------|
| `verification-gate` | Read-only challenge pass (cc-harness-skills) |
| `memory-pipeline` | Extract + consolidate memories (cc-harness-skills) |
| `context-compressor` | 9-part session handoff (cc-harness-skills) |
| `autonomous-loop` | Infinite experiment loop (karpathy/autoresearch) |
| `pre-run-upgrade` | Sub-skill upgrade + best-practices search (session-start) |
| `post-run-evolution` | Review + self-evolution after completion (session-end) |
| `high-agency` | Iron rules + methodology router + anti-rationalization (PUA V2) |
| `cognitive-modes` | 6 development perspectives (gstack) |
| `anatomy-scanner` | Project file indexing with token estimates (OpenWolf) |
| `cerebrum` | Cross-session learning with Do-Not-Repeat (OpenWolf) |
| `token-tracker` | Session token tracking + waste detection (OpenWolf) |
| `buglog` | Auto bug detection + Jaccard similarity matching (OpenWolf) |
| `design-qc` | Visual regression with sectioned screenshots (OpenWolf) |

### Idea Factory (V4.0 front-end — run before Phase 0 on a raw idea)

| Skill | Purpose | Stage Usage |
|-------|---------|-------------|
| `idea-intake` | Ambiguity scoring + Hybrid Clarification Gate | Stage 1 |
| `research-orchestrator` | 9-channel research + gap analysis + dedup + quality gate | Stage 2 |
| `proposal-forge` | Maturity/ten×/pricing/scorecard + Proposal Approval Gate | Stage 3 |
| `monetization-scaffold` | Stripe/Docker/CI-CD/deploy template generator | Phase 11 |

### AI Mastery (V4.1 — Boris Cherny's 7 disciplines)

| Skill | Purpose | When to Use |
|-------|---------|-------------|
| `ai-mastery-7` | 7 disciplines: plan-first, KB onboarding, rationale mining (`rationale_mining.py`), weekly retrospective (`weekly_retrospective.py`), verifier>generator, long-term memory | Onboarding, "why does this code exist", weekly retro, before "just build X" |

### Real Engineering (V4.1.4 — mattpocock/skills)

| Skill | Purpose | When to Use |
|-------|---------|-------------|
| `real-engineering` | Grilling design-tree interviews; CONTEXT.md glossary + ADRs (`context_lint.py`); tracer-bullet tickets with blocking edges (+ expand–contract); human-only-step wizards (`wizard_template.sh`); red-first bug diagnosis; two-axis review; smart-zone phase boundaries | Stress-test a plan; fuzzy jargon; split work into tickets; manual-only steps; hard bugs; diff review vs spec |

### Core Development Skills

| Skill | Purpose | Phase Usage |
|-------|---------|-------------|
| `darwin-evolution` | GEP Protocol self-evolution | Phase 12 |
| `multi-agent-orchestration` | LangGraph/AutoGen/CrewAI | Phase 8 |
| `advanced-reasoning` | CoT/ToT/GoT reasoning | All phases |
| `brainstorming` | Systematic exploration | Phase 0, 4, 5 |
| `systematic-debugging` | 4-phase debugging | Phase 8, 9 |
| `get-api-docs` | Context Hub curated docs | Phase 3, 5, 8 |

### Infrastructure Skills

| Skill | Purpose | Phase Usage |
|-------|---------|-------------|
| `mcp-integration` | Model Context Protocol | Phase 5, 8 |
| `cicd-automation` | GitHub Actions patterns | Phase 7, 11 |
| `auto-git-create` | Repository automation | Phase 7, 11 |
| `security-scanning` | SAST/SCA/Secret scanning | Phase 9 |
| `clash-proxy` | Clash proxy manager (GFW bypass): Clash REST API layer (mode switch, node pin, DNS-residue cleanup) + one-command `push` recipe | Phase 2, 11 (any GitHub/foreign-network op) |

### Development Skills

| Skill | Purpose | Phase Usage |
|-------|---------|-------------|
| `testing-automation` | TDD/E2E/Mutation testing | Phase 8, 9 |
| `code-transformation` | AST-based refactoring | Phase 8 |
| `automated-documentation` | Docstring generation | Phase 8 |
| `error-recovery` | Retry/Circuit breaker | Phase 8 |
| `context-management` | Token budget management | All phases |

### Architecture Skills

| Skill | Purpose | Phase Usage |
|-------|---------|-------------|
| `data-patterns` | SQL/NoSQL patterns | Phase 5, 8 |
| `api-patterns` | REST/GraphQL patterns | Phase 5, 8 |
| `state-management` | React Query/Zustand | Phase 5, 8 |
| `performance-optimization` | Frontend/Backend/DB | Phase 9, 10 |

### Operations Skills

| Skill | Purpose | Phase Usage |
|-------|---------|-------------|
| `monitoring-observability` | Logging/Metrics/Tracing | Phase 11 |
| `feature-flags` | LaunchDarkly patterns | Phase 8, 11 |
| `file-storage` | S3/GCS/R2 patterns | Phase 5, 8 |

### User Experience Skills

| Skill | Purpose | Phase Usage |
|-------|---------|-------------|
| `accessibility-a11y` | WCAG 2.1 compliance | Phase 8, 9 |
| `internationalization-i18n` | i18next/RTL support | Phase 8 |
| `real-time-websockets` | Socket.io/SSE | Phase 5, 8 |

### Specialized Skills

| Skill | Purpose | Phase Usage |
|-------|---------|-------------|
| `search-indexing` | Elasticsearch/pgvector | Phase 5, 8 |
| `prompt-engineering` | CoT/Structured output | All phases |

### Shoulders Skills (V4.2 — Two-Shoulders Doctrine)

| Skill | Purpose | Phase Usage |
|-------|---------|-------------|
| `github-discovery` | 肩A: search, verify, score open-source projects; record both shoulder decisions | Phase 2 Leg A |
| `feasibility-check` | CC-FPS score with evidence cap and weakest-link floor (`cc_fps.py`) | Phase 1 |
| `reverse-arsenal` | 超级逆向工具六链 (+ E leanrea / F zword 快路): 四链: REA static (200+ MCP tools) / ReArk dynamic (package triage, Frida, emulation, dump, repack+sign) / rea-tools arsenal (ghidra/jdk/adb/7zip/innoextract/upx/ffdec/pwntools) / Craft Anything (315 tools + clean-room rebuild loop); closed-source protocol/format/algorithm/UX extraction → clean-room `replica/` | Phase 2 Leg B; Phase 8 closed-source blockers |

### Discovery Skills

| Skill | Purpose | Phase Usage |
|-------|---------|-------------|
| `find-skills` | Skills ecosystem search | Phase 2b |

---

## Skill Invocation Patterns

### Automatic Invocation
Skills are automatically invoked based on phase requirements:
```
Phase 8: Autonomous Development
├── testing-automation (for TDD)
├── api-patterns (for API development)
├── data-patterns (for database work)
└── code-transformation (for refactoring)
```

### Manual Invocation
Skills can be manually invoked via skill system:
```bash
/skill-name [arguments]
```

### Conditional Invocation
Skills invoked based on detected needs:
```
IF real_time_required → real-time-websockets
IF search_required → search-indexing
IF i18n_required → internationalization-i18n
```

---

## External Skill Dependencies

### Required External Skills
`feasibility-check` and `github-discovery` are bundled since V5.2 (Phase 1 and Phase 2 Leg A); Phase 3 uses the bundled
`get-api-docs`, `real-engineering` and `memory-pipeline`.

| Skill | Source | Install Command |
|-------|--------|-----------------|
| `ai-native-vision` | Vercel Labs | `npx skills add ai-native-vision` |
| `capability-evolver` | Vercel Labs | `npx skills add capability-evolver` |
| `skill-version-manager` | Vercel Labs | `npx skills add skill-version-manager` |

### Optional External Skills
| Skill | Source | Purpose |
|-------|--------|---------|
| `claude-mem` | thedotmack | Persistent memory |
| `self-evolving-skill` | Vercel Labs | Pattern learning |

---

## Skill Health Verification

### Startup Check
```bash
# Check all skill dependencies
python scripts/check_evolver.py

# Verify skill versions
node scripts/verify_skills.js
```

### Health Indicators
- ✅ All required skills installed
- ✅ All skills at latest version
- ✅ No deprecated skills in use
- ✅ Skill cache is valid

---

## Skill Development Guidelines

### Adding New Skills
1. Create `skills/<skill-name>/SKILL.md`
2. Add proper YAML frontmatter (name, description)
3. Implement skill logic
4. Add to integration matrix
5. Update phase mappings

### Skill Quality Checklist
- [ ] Clear name and description
- [ ] Single responsibility
- [ ] Documented usage patterns
- [ ] Test coverage (if applicable)
- [ ] Integration with phases defined
