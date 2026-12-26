---
name: feasibility-check
description: "Super-Skill Phase 1. Score a project's feasibility with CC-FPS (technical 30 / economic 25 / operational 25 / scheduling 20) from cited evidence, and write FEASIBILITY_REPORT.md + RISK_REGISTER.md that the P1 gate can read. TRIGGER: 可行性分析, feasibility, 能不能做, 值不值得做, go/no-go before architecture. DO NOT TRIGGER: picking between two designs of an approved project (use advanced-reasoning)."
---

# Feasibility Check (CC-FPS)

Decide go / fix-first / stop **before** requirements work, on evidence rather than optimism.

## Steps

1. **Collect evidence.** For every dimension write down facts with a source (file, link, command
   output). A dimension without evidence scores at most 0.5; never invent a number to fill it.

   | Dimension | Weight | Ask |
   |---|---|---|
   | technical | 0.30 | Is the riskiest part proven? Run the smallest spike that could kill the idea. |
   | economic | 0.25 | Who pays, how much, what does one unit cost to serve? |
   | operational | 0.25 | Who runs it, which accounts / permissions / approvals does it depend on? |
   | scheduling | 0.20 | What is the longest wait outside our control (review, vendor, hardware)? |

2. **AI products:** also apply 任鑫三筛 (离钱近 · 有套路 · 不严谨) and the first-day-revenue test —
   [renxin-ai-product-methodology](../../references/renxin-ai-product-methodology.md).
3. **Score** with the script, so the arithmetic and the verdict are not hand-made:

   ```bash
   python scripts/cc_fps.py scores.json --write FEASIBILITY_REPORT.md
   ```

   `scores.json`: `{"technical": {"score": 0.8, "evidence": ["spike passed: tests/spike.log"]}, ...}`
4. **Write `RISK_REGISTER.md`**: risk · probability · impact · early signal · mitigation · owner.
   Every dimension below 0.7 needs at least one row.

## Verdict

| CC-FPS | Verdict | Action |
|---|---|---|
| ≥ 0.70 and no dimension < 0.4 | `go` | `ss advance` |
| 0.50–0.70, or any dimension < 0.4 | `fix-first` | mitigate the weakest dimension, re-score |
| < 0.50 | `stop` | present a pivot or termination to the user |

The floor of 0.4 exists because a weighted mean hides a fatal weakness: a perfect plan that no one
may legally operate still averages 0.75.
