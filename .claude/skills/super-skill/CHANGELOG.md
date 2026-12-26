# Changelog

All notable changes to Super-Skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [5.2.0] - 2026-12-26

### Restored
- **The whole V5.1.8 engine.** On 2026-10-18 a stale clone's weekly run (04e35e3, titled 「本周无新增知识原料」) pushed a
  V4.1.16 tree over V5.1.8: 108 files, 15,200 lines gone — engine, hooks, gates, agents, evolver, installer, CI, tests.
  V4.2.0 was then built on the old base, and the 11-30 repair (b95d719) only went back to V4.2.0. This release three-way
  merges 01872d0 with V4.2 (base 04e35e3): nothing from either side is dropped.

### Added
- **Delete guard** (`hooks/pre_tool.py`): inside a Super-Skill project every recursive or wildcard delete, `git clean -f`,
  `find -delete`, `xargs rm` or scripted `rmtree` asks the user first; regenerable artefacts (`node_modules`, `build`, …)
  pass. `ss config delete_guard ask|deny|off`; changing it asks too. It is a pattern guard, not a sandbox.
- **Two-shoulder gate**: P2 passes only with a reasoned `Leg A decision:` and `Leg B decision:` line.
- **`feasibility-check`** (with `cc_fps.py`) and **`github-discovery`**: `phases.json` named them, but they never shipped.
- **Rollback sentinel** `automation/history_guard.py` + CI job: flags lower versions, missing core files and mass deletions.
  Replayed on history it catches all four overwrites (10-04, 10-11, 10-18, 11-29) and passes the genuine V5 releases.
- Bench scenarios S14 (two shoulders) and S15 (delete guard); structure check that every phase skill is bundled and every
  sub-skill is listed.

### Fixed
- `auto_update.py rollback` printed “✓ Rolled back” without restoring anything; it now says nothing was changed and exits 3.
- `auto_update.py check` looked for ten hand-listed skills, most of them never shipped; it now lists the bundled ones.
- P3 pointed at the non-existent `continuous-learning-v2`; it now uses the bundled `get-api-docs`.
- `reverse-arsenal` had invalid YAML frontmatter (unquoted `: `), so strict parsers rejected the skill.

### Upgrade
- Any other clone that runs `SuperSkillWeekly` must `git pull` first. Its old `api_push.py` has no overwrite protection, and
  the sentinel can only report an overwrite, not prevent it.

## [4.2.0] - 2026-11-24

### Added — 双肩原则 + 超级逆向工具整合 (Reverse Arsenal, user order 2026-11-24)
开发 = **站在现有优秀成果的肩膀上，从两个方向同时着手**：肩A·开源肩（充分调研 GitHub 上类似、相近的开源项目）× 肩B·闭源肩（对网络上的闭源软件逆向破解）。站内超级逆向工具四链全量接入 Super-Skill。

- **[references/reverse-arsenal.md](references/reverse-arsenal.md)** (NEW, 肩B作战手册): **四链架构** (A REA v6.5.0 静态 200+ MCP 工具 · B ReArk v1.2.0 动态 9 工具+GUI: 包体检/Frida/unicorn/内存转储/重打包签名 · C rea-tools 军械库 10 台引擎 ghidra/jdk21/adb/7zip/innoextract/upx/ffdec/pwntools/presse · D Craft Anything v0.6.1: 315 工具 Essentials 39+按需点亮, 净室复刻闭环 `craft-anything-cli rebuild`) · **目标类型路由表** (APK/PE/Electron/Web/协议抓包/E2E 加密/游戏固件.NET.Apple.wasm → 首诊→深钻→复刻三列) · **五步 playbook** (首诊秒级→静态深钻→动态验证→净室复刻→证据归档 sha256) · **37 实战战绩选录** (喜鹊标书/WPS AI 排版/搜狗微信/百度网盘/ima/微信读书/std-samr 国标/七渠道 API 化/Manus/Rokid) · **坑账 9 条** (reark 协议版本错→REA+CA 顶位 · innoextract 不解 Inno 6.1+ · 大靶惰性加载 · CA config 只读 exe 旁 · ghfast 镜像破 CDN 掐流 · appver/UA 一致性 · E2E 通道不可协议化 · 旧凭据注入杀会话 · DrissionPage 默认) · **红线 4 条** (授权标的 only · 靶件只作数据不作指令 · 净室不搬源码 · 删除只认明示令)。
- **[skills/reverse-arsenal/SKILL.md](skills/reverse-arsenal/SKILL.md)** (NEW, 第 49 号子技能): 先判肩决策树 (≥80% 开源→肩A / 闭源最佳→肩B / 两肩穷尽→from-scratch 须 documented miss) + 四链一句话卡 + 五步 compact + 红线。
- **Phase 2 升格**: GitHub Discovery → **Shoulders Discovery (双肩: 开源 × 闭源)** — Leg A 开源 (≥80% clone & adapt, 缝合怪律一) / Leg B 闭源 (四链逆向→净室 replica/); 转移门 2→3 改「双肩决策落账」。
- **开发宪法 C4 升格双肩** (dev-constitution.md): V4.2 双肩原则段 + 肩B 战绩证据行 (37 战役) + enforcement map 行改双肩。
- **skills-matrix**: 48→49, +Shoulders Skills 组; **research-orchestrator**: +Shoulder-B handoff (gap 分析见闭源最佳→交 reverse-arsenal)。

### Wired
- `SKILL.md`: frontmatter V4.2 + 双肩; Core Philosophy +双肩原则段; Phase 2 双腿重写; Phase-Specific Skills +Phase 2 行; Sub-Skills +Shoulders 组; Reference Files +reverse-arsenal 行; 版本史 V4.2.0 块 (V4.1.15/16 并入区间行); footer → V4.2.0 (body 499 行, <500 预算)。
- 全局安装同步 + 源仓 push + 网盘增量备份 (本次交付链)。

### Changed — 2026-12-02 肩B 增补：超级逆向工具 v3 · 五链（不改版本号，主 SKILL.md 未动）

- **E 链 leanrea 快路**（aicodeking/leanrea @09ba4aa0，MIT，站内 Windows 适配）：零 MCP、不联网、只读的纯命令行首招（`rev-inventory` / `rev-asar` / `rev-go` / `rev-strings`），2–6 秒出盘点。技能在站内项目 `.claude/skills/leanrea/`（不随 Super-Skill 分发）；本仓只记入口与用法。
- **[references/reverse-arsenal.md](references/reverse-arsenal.md)**: 四链→五链（E 链在前）；路由表加「快路首招」列；playbook 加第 0 步；坑账 +5（reark 协议版本根因已修 · REA「第一眼」很贵的实测数 · REA 7.0.0 侧装未启用 · Windows 写命令三坑 · 技能文档别把命令放表格）。
- **[skills/reverse-arsenal/SKILL.md](skills/reverse-arsenal/SKILL.md)**: 决策树、五链一句话卡、第 0 步同步；reark 工具名改全名 `mcp__reark__reark_summarize_package`。
- 实测依据：站内 `逆向工程/leanrea/INTEGRATION.md` 与技能 `references/port-map.md`（同一操作对照：REA `binary_overview` 104.8 秒 / E 链 `rev-pe` 0.62 秒；REA `analyze_javascript_application` 324 秒 / `rev-asar` 5.0 秒；两名独立复核代理两轮照文档走通）。

### Changed — 2026-12-03 肩B 跟进：REA 升 7.0.0（已启用）

- **[references/reverse-arsenal.md](references/reverse-arsenal.md)** 与 **[skills/reverse-arsenal/SKILL.md](skills/reverse-arsenal/SKILL.md)**：A 链改为 REA v7.0.0（274 工具、定义 433KB），写入它的三条调用约定（默认摘要 / retained-evidence 串联 / Windows 上只认原生 PE）；C 链登记为 REA 7 新增的 Ghidra 12.2、JDK 25、jadx 0.8.0；坑账把「侧装未启用」改为启用记录，并新增「REA 的 Ghidra 通道在 Windows 上只认原生 PE」。
- 依据：站内实录 §5、`port-map.md` 第八节（四样链式前提、切换前的同参对比、阻断项与解法、回滚办法）。

### Changed — 2026-12-03 肩B 第三批复核后的修订（事实更正，不改版本号，主 SKILL.md 未动）

- **[references/reverse-arsenal.md](references/reverse-arsenal.md)**：① A 链那条「不能把回复整份内联」改为「整份内联只对不超过 1024 个元素的小结果可行」（与 REA 源码 `DEFAULT_MCP_MAX_INPUT_ELEMENTS = 1_024` 一致）；② 路由表：Android 深钻由并不存在的「`android_*`」改为具体工具名，.NET 深钻改为 Craft 的 `managed_assembly_show` / `managed_members_list`（`managed_ilspy_decompile` 站内没装 ilspycmd），「游戏/固件/Apple/wasm 无快路」拆成两行（wasm 有快路）；③ E 链耗时口径由「2–6 秒」改为「小文件约 3 秒、几十 MB 的靶 4–15 秒」（1203 两人实测）；④ 坑账「Git Bash 的管道慢 20–80 倍」更正为「慢的是 GNU `strings`，不是管道」；⑤ 部署账注明命令行启动器 `rea.cmd` 强制自带环境。
- **[skills/reverse-arsenal/SKILL.md](skills/reverse-arsenal/SKILL.md)**：封面「REA 静态 207 工具」改为 274；E 链耗时口径同上。
- 依据：站内技能 `references/port-map.md` 第九节（第三批复核：未测路由行 8 条 + 文档事实核对 15 条 + GitHub 调研补课 30 条，均经换人对抗复核）。
- 同日 GitHub 调研补课的两条登记：上游 REA 在 Windows 上只认原生 PE 的出处（rea #5243、docs PR #14097）；已存在的同类移植（fork `alwaysmy/leanrea-win`、未合入的 PR #8「leanrea-linux」，都没有工具本体，站内版不照抄）。

## [5.1.8] - 2026-10-11

### Changed
- The self-update runs **on demand only** (user request 2026-10-11): the `SuperSkillDaily` task was removed on this machine and nothing registers one automatically; run `python automation/superskill_daily.py` (or ask Claude to update Super-Skill). `schedule_daily.py` stays available for anyone who wants a schedule and now also supports weekly runs (`--day mon --at 02:00`, a 7-day interval anchored at a `+08:00` instant, so it is zone- and DST-proof); `--status` checks time, weekday and interval.
- Radar windows widened to 8 days (GitHub `lookback_days`, `hn_lookback_days`) to suit less frequent runs; seen items are still deduplicated.

### Fixed
- D0 no longer fast-forwards into a snapshot pushed by a stale clone. A second overwrite happened on 2026-10-11 22:03 (4d0e8e6, tree identical to 118fb57, V5 deleted again); that night's update (V5.1.7) was refused by the guarded `api_push` and republished after an "ours" merge (6e4dcc4). The pipeline now does this itself, but only for a *pure rollback* — every incoming commit's tree already exists in local history and the tip lacks the pipeline; a change with new content stops for a human, and a normal revert on GitHub is fast-forwarded as usual.

## [5.1.7] - 2026-10-11

### Daily self-update (radar)
- 知识库新增目录与“何时读”条件，会话和 Worker 只打开与任务相关的文档；大日志/大 JSON 读取时只保留报错、异常和首尾，原文存到不提交的文件里随时可查；今天的模式卡也已接入 SKILL.md，加载技能时能看到。
- Digest: [references/radar/2026-10-11-2.md](references/radar/2026-10-11-2.md)

## [5.1.6] - 2026-10-11

### Daily self-update (radar)
- 新增两张模式卡：用脚本算只把结果放进上下文（省上下文、抗压缩），以及第三方 skill 灰区安装前的第二意见审查清单与重扫基线。
- Digest: [references/radar/2026-10-11.md](references/radar/2026-10-11.md)

## [5.1.5] - 2026-10-07

### Daily self-update (radar)
- 调研子代理现在把网页内容当数据而非指令（防提示注入），并且边查边把发现写入文件，中途用完轮数或上下文被压缩也不会丢；Worker 改动接口或架构时必须同步改正规范文档，防止后续 Worker 读到过时说法。
- Digest: [references/radar/2026-10-07-2.md](references/radar/2026-10-07-2.md)

## [5.1.4] - 2026-10-07

### Daily self-update (radar)
- 堵住第三方 skill 安装前审查的漏洞：可执行文件、编译产物、无法检查的压缩包和指向技能目录外的符号链接不再被静默判为 CLEAN；Judge 新增 Worker 没见过的额外检查（HOLDOUT），防止只针对自己的测试凑通过。
- Digest: [references/radar/2026-10-07.md](references/radar/2026-10-07.md)

## [5.1.3] - 2026-10-07

### Fixed
- Nightly gates no longer fail under Task Scheduler: the task runs `pythonw.exe`, and pytest started from a pythonw parent with inherited handles exits 1 — every nightly run on 10-02…10-04 reported 2/14 and reverted good work. The daily pipeline now starts its children (gates, installer, api push) with the sibling `python.exe` (still windowless via CREATE_NO_WINDOW), and `scripts/run_all_tests.py` does the same for pytest.
- Restored V5 after a clone still on V4.1.16 pushed its whole tree over origin through the pre-5.1.2 `api_push` (3b924bc, 2026-10-04 22:03). Its one real change since (FT-9 skill-scan in weekly S1) is kept.

### Upgrade
- Every other clone that runs `SuperSkillWeekly` must `git pull` before its next Sunday run, or the same overwrite repeats (only the 5.1.2+ `api_push` refuses it).

## [5.1.2] - 2026-10-01

### Changed
- Nightly self-update now runs at **22:00 Beijing time** (was 23:00): `schedule_daily.py` default `DEFAULT_AT = "22:00"`.
- The Windows trigger's StartBoundary carries the source offset (`…T22:00:00+08:00`), so it fires at 22:00 Beijing time regardless of the machine's zone or DST; it is always the *next* occurrence, so (re-)registering never fires an immediate catch-up run. Task time limit raised to **7 h** (every timeout hit at once: 150 min lock wait + ≈ 190 min of run timeouts, incl. the new 15 min radar budget).
- **Existing installs keep their old 23:00 trigger until re-registered** — run `python automation/schedule_daily.py` once on every machine that has the `SuperSkillDaily` task. `--status` warns when the registered time differs from the default, shows state and time limit, prints `never` for a task that has not run yet, and no longer fails on a disabled task.

### Added
- `automation/pipeline_lock.py` — OS-held lock (`msvcrt.locking` / `fcntl.flock` on byte 0 of `~/.claude/super-skill-pipeline.lock`, held on an open file descriptor for the whole run). The OS drops it when the process exits for any reason, so there is no stale lock to break and no check-then-delete race; per user, so every clone on the machine shares it (`SUPERSKILL_LOCK_DIR` overrides). On Sundays the daily and weekly pipelines both start at 22:00 — the second one waits (daily ≤ 150 min: `--wait-minutes` / `SUPERSKILL_LOCK_WAIT_MIN`; weekly ≤ 120 min: `SUPERSKILL_WEEKLY_LOCK_WAIT_MIN`). On Windows each pipeline also puts itself in a kill-on-close Job Object, so a killed run never leaves `claude -p`, git or the test suite running as orphans (POSIX: only the pipeline process is covered).
- `weekly.lock` is now tagged (`{"os_lock": true}`); a tagged one left by a killed weekly is ignored by the daily run and taken over by the next weekly. An untagged `weekly.lock` (a weekly in the *same* clone still running pre-5.1.2 code) is honoured for 8 h as before. A weekly in a *different* clone is only coordinated once that clone is updated — see "Upgrade" below.
- `automation/pipeline_recovery.py` (shared by both pipelines) — interrupted-run recovery: a run writes `automation/logs/pipeline_inprogress.json` before it can dirty the tree. The next pipeline (daily **or** weekly) stashes the leftovers (`git stash list`, nothing is discarded) only if every dirty path is a skill/plugin file, HEAD has not moved since, and every dirty file was modified inside the run's time window; otherwise it refuses and keeps the marker for a human. A failing `git status` counts as "unknown", never "clean".
- A weekly run skipped for lock contention is recorded in `automation/logs/weekly_lock_skips.log` and `automation/state.json`.

### Fixed (safety)
- Reverts are no longer destructive: instead of checking out the whole repository and force-cleaning untracked files (incl. in `.claude-plugin/`), only files still exactly as the pipeline wrote them are restored; anything else (e.g. an edit typed while the run was going) is stashed. Same for the weekly's S3 rollback.
- Daily distill (D2) runs in a **throwaway git worktree** of HEAD (temp dir, removed afterwards; stale ones from killed runs are cleaned up): nothing the model writes — pipeline scripts, git-ignored tests the gate would run, settings, a human's files — reaches the live tree; only regular files (no symlinks/junctions) under `automation/daily_out/` are copied back and then whitelisted by D3. The model's `Bash(gh api:*)` permission is gone (it could write to every repository the gh token reaches).
- A run refuses to continue if the tree changed while the radar ran, and D6 commits exactly the files the run wrote, only if their content is still exactly what it wrote; anything else changed in the meantime is stashed, never committed. All git calls use literal pathspecs (`x[a].md` never also matches `xa.md`).
- The weekly commits only the files its own S3 applied (`git commit -- <paths>`), skips S3–S5 when the skill dir is already dirty at start, rolls back on any exception after the distill, and honours an interrupted daily run instead of committing its ungated leftovers.
- `api_push.py` pushes only when the remote tip is an ancestor of local HEAD, or is exactly the commit this clone last published through it ("same tree, different SHA"). Before, a stale clone (another machine, or a weekly clone that never pulls) silently rolled the remote back to its own tree — including over a later revert. It compares and keeps file modes (an exec-bit-only change is published) and submodule gitlinks, records its own push right after the ref update, refuses instead of publishing half a tree, and no longer crashes on Linux/macOS (Windows-only `creationflags`).
- The weekly fast-forwards from `origin/master` before it runs.
- The D3 whitelist compares case-insensitively and rejects trailing dots/spaces, `.`/empty components and case variants of existing paths: on NTFS `engine/SS_COMMON.py.` *is* the protected `engine/ss_common.py`.
- Radar has an overall 15 min budget (`budget_s` in `radar_config.json`); a request skipped by the budget never becomes a "no release" baseline.

### Upgrade
- On a machine whose `SuperSkillWeekly` task runs from another clone (e.g. `E:\AI-Station\07 任务\Super-Skill`), `git pull` that clone **before its next Sunday run**. Its pre-5.1.2 `api_push.py` would otherwise push its old tree over everything published since.

### Tests
- 48 new tests (81 in `automation/tests`): Windows 81 passed; Linux 80 passed + 1 Windows-only skip.

## [5.1.1] - 2026-10-01

### Daily self-update (radar)
- 新增第三方 skill 安装前安全审查（engine/skill_vet.py），find-skills 自动安装前必须通过 CLEAN/LOW 判定，堵住 Phase 2b 未审查直接 `npx skills add -g -y` 的供应链风险。
- Digest: [references/radar/2026-10-01.md](references/radar/2026-10-01.md)

## [5.1.0] - 2026-10-01

### Added — 每日自更新 (nightly self-update, 23:00 Beijing time)
- `automation/radar.py` — deterministic radar: GitHub search (configurable queries/topics, recently pushed, star floor), watchlist of 30 best-in-class repos (new releases), Hacker News; de-dup state seeded from the 204-repo research dossier.
- `automation/superskill_daily.py` — D0 preflight (PAUSE, lock, clean tree, fast-forward) → D1 radar → D2 headless `claude -p` distill into a staging area → D3 whitelist apply (tests, bench, phase contracts, hooks, installer and existing tests are untouchable) → D4 radar digest + patch bump + CHANGELOG → D5 full check suite + plugin validate or full revert → D6 commit → D7 `install.py --global` → D8 push (gh credentials → git → `api_push.py`) → D9 report/webhook.
- `automation/schedule_daily.py` — registers the run at 23:00 UTC+8 converted to local time (Windows Task Scheduler with catch-up, or crontab on macOS/Linux); `--status`, `--remove`.
- `automation/daily_research_prompt.md`, `automation/radar_config.json`, `references/radar/` digest log, SKILL.md "latest daily self-update" marker (fixed size, keeps SKILL.md < 500 lines).
- `automation/tests/test_daily.py` — 29 tests incl. end-to-end runs against a throwaway repo + bare origin (adopt & push, guard-file rejection, direct-edit revert, gate-failure revert, nothing-to-adopt, dirty-tree refusal, PAUSE, dry run).

## [5.0.0] - 2026-09-30

### 从说明书到发动机 — prose → executable engine
Designed from a 5-track survey of **204 open-source repositories** (verified with `gh api`;
dossier in `upgrade-workspace/research/`, proposal in `upgrade-workspace/PROPOSAL_V5.md`).
No third-party code is vendored; GPL/AGPL/unlicensed sources were used pattern-only (see `NOTICE.md`).

### Added
- **Phase contracts + state machine** — `phases.json` (17 phases, 50 checks, 17 check types) and
  `engine/ss.py` (`init/status/next/gate/advance/goto/approve/reject/wait/resume/pause/config/log/handoff`);
  append-only ledger; git tag per completed phase.
- **Working hooks** (8 scripts, fail-open, project-scoped): SessionStart brief + hand-off,
  UserPromptSubmit reminder, PreToolUse guard, PostToolUse(+Failure) observability/stuck/budget,
  PreCompact hand-off, Stop phase gate with anti-loop, SubagentStop/SessionEnd logging.
- **Traceability** — EARS lint, stable `REQ-###(.ACn)` IDs, REQ → task → test matrix (`trace.md`).
- **Task graph** — dependencies, `ready` queue, atomic claim, parallel waves, cycle detection,
  complexity scoring, markdown import/export.
- **Planner → Worker → Judge** subagents (`ss-planner`, `ss-worker` with `isolation: worktree`,
  `ss-judge`, `ss-researcher`, `ss-spec-reviewer`).
- **Loop safety** — circuit breaker (no-progress / same-error / permission denials, half-open probe),
  stuck detector (repeat action, repeat error, alternation, monologue), pressure ladder L1–L4,
  dual-condition exit; `ss ralph` unattended driver with verify-as-ground-truth, `experiments.tsv`,
  `progress.txt`.
- **Budget & observability** — transcript cost meter (ccusage-style de-dup), warn 70 % / deny 100 %,
  per-phase report, `events.jsonl`.
- **Memory** — ACE playbook (append-only deltas, helpful/harmful votes, blocking do-not-repeat rules
  enforced by the guard, cerebrum import), SQLite FTS5 memory index with Chinese trigram search,
  BM25 sub-skill router.
- **Self-evolution** — clean-room evolver: DGM archive + parent selection, Pareto front, GEPA-style
  reflective mutation, staged smoke/full eval, stagnation detection, fitness with simplicity penalty,
  safe `--apply`.
- **Evals** — offline benchmark (13 scenarios, 100 %), `claude plugin eval` cases with
  with/without-skill ablation.
- **Portability** — `install.py` (global/project/plugin forms, merge + backup, version-gated events,
  exec form on Windows without Git Bash, `--doctor`, `--uninstall-hooks`), plugin + marketplace
  manifests (`claude plugin validate` ✔), `.gitattributes` (LF scripts), CI on ubuntu (py3.9/3.12),
  macOS, Windows + fresh-machine install job, `scripts/run_all_tests.py` gate.

### Fixed
- `.claude/settings.json` hooks used an invalid schema (`handler`, object matchers, non-existent
  `$CLAUDE_TOOL_*` variables, session start on `Notification`) — **none of the V4 hooks ever fired**.
- 7 SKILL.md frontmatters (including the main one) failed YAML parsing, so Claude Code dropped their
  descriptions at runtime; quoted.
- `darwin-evolution/SKILL.md` exceeded the 500-line rule (Default Genes moved verbatim to references).
- `wizard_template.sh` shipped with CRLF line endings (broke `bash -n` on Windows checkouts).
- Windows non-ASCII path bug in `test_context_lint.py`; Windows-only assertion in `test_clash_proxy.py`.
- 31 tracked `__pycache__/*.pyc` files removed from git.

### Changed
- `SKILL.md` is now a 241-line router; the complete V4.1.16 text is preserved verbatim in
  `references/skill-v4-full.md` (constitution: 只增不删).

### Measured (K1–K5 from the proposal)
| KPI | V4.1.16 | V5.0.0 |
|---|---|---|
| K1 enforcement mechanisms that actually fire | 0 | 35 (13 guard deny/ask rules, 4 stop-gate rules, 7 loop-safety rules, 4 stuck patterns, 6 gate families, budget warn) |
| K2 phases with machine-checked gates | 0 / 14 | 17 / 17 |
| K3 automated checks | 131 unit tests | 292 tests + 13 bench scenarios + 50 gate checks + 2 model-eval cases = 357 (target was ≥ 400: **not met**) |
| K4 evidence harness | none | offline bench 13/13 · live Claude Code sessions: SessionStart injection ✔, guard denied a `.env` read ✔, Stop gate blocked a premature stop ✔ · `claude plugin eval` `trigger-raw-idea` (1 run per arm): **with skill 1.0, without 0.0, Δ +1.0**, $1.73 |
| K5 self-evolution loop steps executable | 0 / 4 | 4 / 4 (toy run: fitness 0.20 → 0.9998 in 5 iterations) |

Test runs: Windows (Python 3.13) 14/14 groups; Linux/WSL (Python 3.12) 14/14 after the clash-proxy test fix.
Eval notes: on Windows the eval harness refuses to grant Bash (no shell sandbox), so model evals run
with Read/Write/Edit/Skill only; one run per arm is a small sample — use `--runs 3` for a firmer Δ.

## [4.1.16] - 2026-09-22

### Added — 判断层：Jev × TypeSafe System One 深度融合 (experiment-first integration)
官方方法论 "identify where Jev could replace LLM-based routing, completion judgment, or verification. **Run experiments before changing the implementation**" 全程践行——两轮实验 (`automation/jev_fusion_experiments.py`, V1 状态构造缺陷 → V2 证据组装修复) 分离实证后才动管线。

- **[references/judgment-layer.md](references/judgment-layer.md)** (NEW): 判断层作战手册 — **Noul/Choice/Score 三原语** (返回类型化答案+概率非生成文本; state 放证据、instructions 放判断、criteria 放答案定义) · **三铁律**: ① 免费模型优先——确定性检查 (正则/行数/枚举) 永远用代码, Jev 只占免费做不到的语义位 ($0.0001 量级/次); ② fail-soft——缺席 (开关关/熔断/网络) 降级回原行为绝不反噬主链, 一键开关 `PAI_JEV` env > `config/jev.ini` > key 缺失; ③ **证据先行**——code 组装证据 (短文全文/关键词定向捞段/剥 base64), Jev 只管判断 (sde_cascade 模式); V1→V2 铁教训: 证据缺席≠模型错误 (头采样致 SKILL.md 中段增量 0.16 假阴, 标题党登录墙页 0.54 假阳; 证据组装后两侧零跨界) · 问句措辞钉死 (E3 谱系: 抽象问句诱导保守 0.17-0.27, 具体问句 0.94/0.08).
- **`assets/jev_ask.py`** (NEW, 随身判断原语 CLI, 零依赖): `noul` (完成判定/DoD 核验: verify & escalate, <0.5 升级人眼或推理模型) + `choice` (路由分诊: 分布对比竞争项再填参) · key 取 `TYPESAFE_API_KEY` env 或 `--key-file` ini, **凭据永不入 git 永不打日志** · 输出恒 JSON (故障也是 `{"ok":false}` 退出码 0, 管道友好).
- **周度管线三位接线** (`automation/jev_legs.py` + `superskill_weekly.py`):
  - **S2 材料预筛** (routing 位): 智库新料进蒸馏前 Noul 判相关性, 低值 (<0.5) 跳过省周度 token 预算. 实测: 正样本 (一堂龙虾/万维钢总论/怎么做调研) 0.62-0.91, 负样本 (EPC 工程书×2/飞书登录墙页) 0.03-0.12; 链接索引页 0.15 属正确跳过 (索引非内容).
  - **S3 manifest 独立核验** (completion-judgment 位): 蒸馏 claude 自报 changed 后, Jev 逐条复核「文件是否兑现 manifest 声称」, hollow 记入 state 并在企微报告升级给用户. 实测: V4.1.15 真实 5 条 manifest 正 0.80-0.95, 换绑+虚构负样本 0.02-0.24.
  - **S3 确定性硬门** (verification 位, 代码免费位): 暂存 SKILL.md ≥500 行或丢版本脚注 → 整轮拒绝落位回滚 (提示词红线的执法者; 版本脚注缺失会致下次蒸馏版本检测回退错版本).
  - S6 企微报告 +独立质检行 (兑现 N 项"不是空头支票" / 悬空升级待复核).
- 复用站内久经考验的 `paistation.judgment.JudgmentClient` (熔断器: 连续 3 败冷却 300s 半开试探; 调用轨迹审计 `logs/jev_traj.jsonl` 只落 hash 与数值摘要).

### Wired
- SKILL.md: Reference Files 表 +1 行 (judgment-layer) · 版本史 +V4.1.16 段 · 脚注 V4.1.15→V4.1.16 (497 行 <500 预算).

## [4.1.15] - 2026-09-16

### Added — 调研方法论双源 + 训虾派角色配置工程 + FDE 交付范式 (external-wisdom run #6, 周度 W38)
Sixth run of the external-wisdom self-learning pipeline. 水位: `data/hundun` 0 份新增; 04 智库五渠道新到 6 份 (一堂 / 万维钢调研方法论 / 微信读书 / 洞见研报 ×2 / 通往AGI之路), 5 份可读、1 份采集失败 skip. 语料本体永不入库, 授权目录就地精读.

- **[references/research-methodology.md](references/research-methodology.md)** (NEW, 万维钢总论 × 何晓斌《怎么做调研，如何写报告》双源): **桌研 (万维钢)** — **思维密集度** (=准备时间÷阅读时间) 信息源性价比排序 · **五本书梯度** (畅销→热门→专家→硬书→前沿) 知识资产选源 · **强力研读** "读两遍只读两遍" + 笔记四标准 + **笔记写到取代原书** · 外部存储 (**想法立项**先占位 + 素材互链, "记下来了，你就不用惦记它了") · **调研式五步法** (读书 → 采访专家"你的问题你得负责" → **前沿=不同领域交叉点** → 形成观点允许反转 → 费曼检验+专家审稿) · 思维模型件 7 件 (37% 最优搜集/过度拟合/学术积木论/专家五重境界/律师机制/tradeoff) · 批判边界 4 条. **田野 (何晓斌)** — 三分类定位 (AI 产品开发者 = 企业类 × 探索性) · **六步程序 5W1H** 每步有交付物 · **解剖麻雀 (定性) × 望远镜 (定量)** 混合设计 · **访谈关系六原则** (真话的交换条件) · **报告五步** (立意-定题-思路-架子-资料 + 用资料三原则"精准新"; "是什么—为什么—怎么办"骨架). 双源合璧: 桌研定方向 → 田野验真伪 → 报告收口; 落地映射 research-orchestrator 源分层 / Phase 1 信源审计 / RESEARCH_DIGEST 收口 / 用户访谈.
- **[references/yitang-agent-forge.md](references/yitang-agent-forge.md)** (NEW, 一堂《龙虾实践2：训虾派方法论与灵魂赋能体系》深度笔记): 训虾派·AI 角色配置工程 — **三流派诊断** (做事/养虾/训虾; 与本仓库张力裁决: **养=给唯一分身攒复利, 训=用养出的体系批量复制新角色**) · **文档配置水平 = 角色能力上限** (IPO 模型: 高价值输入 × 处理建模 × 1000~3000 字配置 5~7 文档, 新角色 5~10 分钟上岗) · **双三角模型** (人守审美/体系/创造力; AI 练基本功/数据/场景) · 角色生产流水线 6 步 (**口喷输入法** 10%→90% 前提最佳实践底座 · 演戏法喂文档 · 映射 Claude Code: SKILL.md=运行协议 / CLAUDE.md=灵魂文档 / agent 定义=身份) · **六维段位评估** + 六个训练触发器 + **有/无配置 A/B 对照验收** ("评角色必须 A/B 对照，不能凭印象") · 民主集中会议 (多角色议事, 人做最终决定).
- **[references/ai-native-coordination.md](references/ai-native-coordination.md) §七 补给**: **FDE 前沿部署交付范式** — 来源: 洞见研报 FDE 研报索引摘编 (国盛《FDE：软件服务的范式革命》/ 浙商 / 华西 / 金元 / 国泰海通 / 华泰, 2026-08~09); **国盛 pdf 原文因本机渲染工具缺失 (pdftoppm 未装) 未逐页精读, 观点取自索引卡片摘要, 证据等级=二手摘编, 已在正文注明**. Palantir 首创 FDE (Forward Deployed Engineer, 前沿部署工程师): 深入客户业务、把模型接到企业数据与工作流, **以客户系统实际运行为交付终点**; 三条可迁移律: ① **FDE 不是人力外包, 是产品研发入口** ("项目做得越多, 后续交付越快" = C0 复利的商业模式表述) ② **Echo (驻场交付) + Delta (产品化沉淀) 双团队** (只驻场不回炉 = 外包) ③ **AI 压低定制交付成本 → 定制交付规模化** (OpenAI/Anthropic 均已组建 Frontier/FDE 团队; 与 per-outcome 定价互证: "伪装成服务公司的软件公司"的组织形态就是 FDE). 裁决表 +1 行; 金句 +1.

### Skipped
- 《2026 Agentic Coding Trends Report.pdf.md》(通往AGI之路): 采集失败 — 文件仅 27 行飞书 "No permission to access" 提示页转储, 无正文, 无可蒸馏内容.

### Wired
- `SKILL.md`: Idea Factory research-orchestrator bullet 补"检索后怎么读怎么判怎么写 (思维密集度选源 / 五本书梯度 / 报告五步)"; Phase 8 新增 **Agent 角色配置 (训虾派)** line (配置文档=角色能力上限, 口喷 10%→90%, 六维段位评估 + A/B 验收); Reference Files 表 +2 行 (research-methodology / yitang-agent-forge), ai-native-coordination 行补 "FDE 交付范式"; **V4.1.15** 版本块 (V4.1.14 并入 V3.21.0–V4.1.14 区间行, 第 100 课七条注记保留); footer → V4.1.15 (body 493 行, <500 预算).

## [4.1.14] - 2026-09-16

### Added — 任鑫第 100 课定向补蒸馏 (external-wisdom run #5, 周度 W38)
Fifth run of the external-wisdom self-learning pipeline. Source: 混沌学园《100% 可以落地的AI产品"方法论"，如何用AI做出新产品》(任鑫 · 34'23" 全文文稿, `E:\AI-Station\data\hundun\AI课程\100_*.md` — 授权目录就地精读, 语料本体永不入库). 对账结论: 本课属任鑫 14 门主讲课系列, 主干 (新能力×新场景×新人群盘点/每项拆两半、静态内容→定制化服务、99% 搭建难度下降、洞察=信息+推理) 已存于 [renxin-ai-product-methodology.md](references/renxin-ai-product-methodology.md) — skip 参见已有条目; 以下 7 项经 grep 全库对账确认为**真空增量**, 入新小节「新能力→产品转化」:

- **纸笔残留透镜** (思维模型): 数字产品的"理所当然"多是旧媒介残影——文档分页为打印而生、三段笔记挤一个文档为省纸而生、专业软件复杂界面为机器语法而生; 审计自家产品每个默认结构"这是用户需求还是纸笔遗产", 残影处即原生创新空间.
- **拿着锤子找钉子** (原则): 早期刻意把新能力生搬硬套进产品, 哪怕结果不佳——目的是打开思路、摆脱老框架内微调; 仅听案例≠掌握, 强行套用一次才算.
- **新能力十问扫描** (方法论/清单): ①产品按人类语言与逻辑运作 ②更多元的信息解读 ③生成不同形态内容 (图/音/视频/虚拟人) ④静态内容动态化为定制服务 ⑤感知环境与状态更准理解意图 ⑥感知后选最有效回应形态 ⑦"大学实习生"级普遍常识助手 ⑧强化专业常识打垂直 ⑨用户的任务真正需要什么洞察 ⑩信息+推理直接产出该洞察.
- **视觉少样本泛化** (能力事实, 吴恩达实验室实证): 5 个字泛化 14000 字字体、画两下即识别目标、一点即分类培养皿——标注瓶颈崩塌, 垂直视觉应用 (质检/监控/医学影像) 启动成本降一个量级, 选品勿再以"要标海量数据"为由否决.
- **数字人=交互非广播** (思维模型): 只播视频的数字人直播与录播无差别, 机会在千人千面——1000 个观众各自与 NPC 对话, 形态从广播变游戏式交互; 多模态表达差异化 = 每用户一个专属实例.
- **可汗式引导** (设计手法, 深化设计五原则第 5 条): AI 导师不直接给答案——推理判断用户当前困惑点与能力位置, 沿其兴趣向前一步提问引导 (Khanmigo 先例).
- **版权灰色两问** (原则+机会): 拿他人内容做 AI 服务 (风格仿写/知识 bot/讲书服务) 先过两问——①是否加了转化价值 ②是否从中获利; 先划底线, 再在底线之上找机会; "数千年知识资产×用户之间的鸿沟"= AI 服务化直通车 (Google 收录网站诉讼史: 今天的灰色地带是明天的行业默认).

### Wired
- `SKILL.md`: proposal-forge 任鑫括号加"新能力→产品十问"; Phase 4 加"新能力转化透镜 (纸笔残留/锤子找钉子/版权两问)"; reference 表 renxin 行扩写; **V4.1.14** 版本块 (V4.1.13 并入 V3.21.0–V4.1.13 区间行); hooks 流程框图压缩为单行序列 (body 502→487 行, 回到 <500 预算); footer → V4.1.14.
- `references/renxin-ai-product-methodology.md`: 来源行加第 100 课补蒸馏注记; 新小节「新能力→产品转化」(7 条); 金句 +2 ("拿着锤子找钉子" · "先划底线，再在底线之上找机会").

## [4.1.13] - 2026-09-11

### Added — AI 原生协调层作战手册 (external-wisdom run #4: 任鑫课程开源库全研)
Fourth run of the external-wisdom self-learning pipeline. Source: [ai-alchemy-lab/ai-native-org-transformation](https://github.com/ai-alchemy-lab/ai-native-org-transformation) — 任鑫 (Mars)《AI 原生组织转型》课程全文开源库 (5 modules 全文精读 + research 库: thinkers/counterpoints/radar + prompts/落地参谋 v2; 2026-09-11 clone 精读) → **[references/ai-native-coordination.md](references/ai-native-coordination.md)**:

- **协调三职能操作化**: 对齐 = 对齐事实 (N²→N 唯一事实源; 波音 777 律 "你的会议纪要就是打印出来的那张图纸"——**纪要的终点是改掉那个对象**; 安克项目容器/出门问问每项目一 Agent/Claude Tag 跨场冲突) + 对齐打法 (培训/制度/KPI 三失效表 → **把规范写进环境**: Botlearn 品牌 skill/Ramp Inspect agent/ZooWork 事后重构/艾语蒸馏 Anthropic; "最好的对齐是不需要对齐") + 成品沟通 ("文档是成品太贵时代的替代品"; Orion 8 个能点的原型把两周需求澄清压进三十分钟).
- **推进四件事升级**: **可选项永远干不过默认项** (安克培训满意度 8 分、两周后台冰水: 过半智能体使用者 ≤5 人); 发现=让活自己举手 (安克 SKU −23% 自动资料包) / 分配=让活自己找人 (CodeBuddy "AI 把任务做完了，把问题留给你") / 传导=让活自己交棒 (福特传送带 "你们装了机器，没装传送带"; 安克 9–10 标准交付模板+运行图) / **检查四层机制** (自动门禁 · **对抗性检查=检查者与干活者上下文隔离** [ZooWork 400 绿灯 AI mock 作弊] · 人类抽检按带宽排 · 兜底回滚).
- **闭环**: 能力×市场双环; **三线复盘** (①解决当下 ②修系统让下次不再出现——"问题的终点不是被解决，是变成一条检查项" [安克螺纹开裂→DVT checklist 自动加条=8D 自动触发版] ③**回头验证**——数据没涨回来=根因找错，闭"归因方式"); "没有全程就没有归因，没有归因就没有学习" (AI 做 PMO 不做小助理); Kavak per-customer agent (10–20 万/天、API 那头是人、**eval 投入与造 agent 1:1**、只认业务结果).
- **落地三动作**: 修路 (业务留痕 "没有被记录的业务对 AI 来说不存在"; 本体 5 分钟版; MCP=说明书 CLI=把手; **"Harness 是耗材，接口和口径是资产"**) · 点火 (老板带头/1400 万系统 200 刀段子; **别找最听话的，找已经在跑的**; 报销 token; "卡点从来不在方法论，在最开始那三四个小时") · 分圈 (任务越拆越大; 紧缩预算+**过度授权**——"最大的卡点从来不在钱，在流程"; 美图 ≤10 人工作室; "要提效就充分相信 AI，要安全就设计好检查点——两个工程的活").
- **12 槽位工程一线实证表** (radar): Anthropic (80% 合并代码、实质评审 PR 16%→54%、防假通过只许改 `passes` 字段、双闭环) · Flox (conviction 阈值按可逆性放权 50%/80%、6 个月 50×) · Town 三原则 (草稿进发件箱 "信任没有被侵蚀"、自主权靠 10 次成功记录挣) · Yegge beads 账本 ("Agents read and write the ledger; humans audit it") · Asana (五句话 prompt: 1.2 万 vs 5 年 600 万) · Codex 周活法务 108×/工程仅 5× ("路修通之后，跑上来的不只是工程师") · Garry Tan/Waymo/Jeff Dean 金句层.
- **反方与边界** (counterpoints): MIT ~95% 试点零 P&L 影响 (口径注明) · <30% 进生产 · 自建 33% vs 买+合作 67% · "70% 失败"系无实证口头禅 (诚实说法=成功率约三成, BCG) · J-Curve (会重接制度的组织吃右半边) · 类比三陷阱 ("技术是放大器不是发动机") · 锯齿能力/幻觉+验证税/eval 天花板 (电气化没有的新坑) · 降调数据 (60% 工作用 AI 但完全委派仅 0–20%).
- **研究库独立资产**: 价值捕获地图+护城河六型+**套壳识别器三问** · per-outcome 定价 (红杉 6:1、"模型越强你越便宜") · **Build-vs-Wait 判定器** ("下一代模型更强，会让我更值钱还是更没用？") · 8 wedge 模式库 · AEO 分发 · 投胎三档 (工具→引擎→基础设施; 判据: 把 AI 拿走，流程变慢 A+ 还是直接崩 B).
- **落地参谋检索纪律** (prompt v2 模式): 报库存→盘上下文 ≤3 问且大词追问成具体的事→检索后回答 (标注来源+区分材料与推断)→没有材料明说不许瞎编→≤3 条建议→两周复盘.
- License: 课程文本 CC BY-NC-ND 4.0 — 内部注明出处引用萃取; 语料库本体 (cloned repo) 永不入库.

### Wired
- `SKILL.md`: Phase 3 修路 line; Phase 8 Autonomous Loop 检查四层; Phase 10 三线复盘 merged into run-log audit line; proposal-forge per-outcome pricing + Build-vs-Wait; reference-table row; V4.1.13 entry (V4.1.12 + V4.1.10–V4.1.11 + V3.21.0–V4.1.9 merged into one V3.21.0–V4.1.12 line; Phase 12 two See lines merged — body stays exactly 500); footer → V4.1.13.
- `references/stitching-monster.md`: header cross-link to the new manual (缝合怪=缝, 本手册=协).

## [4.1.12] - 2026-09-11

### Added — 混沌武器库 · AI 产品研发应用地图 (external-wisdom run #3)
Third run of the PAI-Station 智库→Super-Skill self-learning pipeline. Source: 超级AI工作站 (`E:\AI-Station`) `data/hundun/AI产品研发思维武器库.md` — 混沌学园**全站 647 门课、3031 万字**授课文稿 → 逐课提炼 13,137 条原始资产 → 跨课聚类去重 **2,799 个规范条目**（思维模型 800 / 原则 657 / 方法论 650 / 经验与教训 692）→ **[references/hundun-arsenal.md](references/hundun-arsenal.md)**:

- **六场景作战地图** (卷五全文精收, 频次 × 跨课程验证度): 机会洞察 (第一性原理重推需求·窄场景先行·访谈×行为数据交叉验证·反共识输入防信息茧房) · 战略定位 (一思维 What/Why/How·**单点破局 70% 力气压一个尖点**·S 曲线定位·数据飞轮+工作流嵌入差异化) · MVP (**用户中心原则 83 次=全库第一高频「从用户任务倒推，不从模型能力正推」**·人机分工默认·游戏化对抗尝鲜即流失·验证「AI 真的比人工好」而非「能跑通」) · 技术底座 (**数据质量>数量>结构**·RAG=知识工程·演示可用→生产可用隔着评测/监控/降级三层工程·Agent=规划-工具-校验循环) · 增长变现 (自证式营销·按人力成本定价·A/B 后放大·用例/数据网络效应定烧钱节奏) · 组织协作 (模型-产品-场景三角色·评测周会+失败复盘·**先改流程再上工具**·AI 使用原则写成华为基本法式成文约定).
- **使用心法三句话**: 入口用第一性原理，聚焦用单点破局（顺序反了=用战术勤奋掩盖战略懒惰）· 过程用数据驱动兜底（假设-度量-修正的反馈环永远有效）· 长期用一思维校准（产品的「一」变没变？变则破界，不变则长期主义）.
- **13 张技能卡** (三门课蒸馏): **业务留档五步** (存档留痕→实体/关系/动作→本体论/知识图谱→系统 CLI 化→MCP 说明书; super-skill 落地形态 = ANATOMY.md + CONTEXT.md + CLAUDE.md + scripts/ CLI) · 区分事实与趋势 · 分圈作战 · 对齐事实 (=缝合怪律二同源) · 推进工作 (=缝合怪推进四件事同源) · 人才大于岗位 · 团队大于组织 · 形态大于结构 · 超级个体 · GEO 四卡 (品牌实体构建/多渠道发布/智能内容生成/用户问题导向).
- **挖掘流水线** (方法本身入 C0 资产): 647 门课 → 四类资产提炼 → 跨课聚类去重 → 频次排序 → 场景地图; 四类资产与 super-skill 资产同构 (思维模型≈判断 · 原则≈红线 · 方法论≈Capsule · 经验≈buglog); 复用法 = 大批量外部语料先广基蒸馏、再对最高价值单源任鑫式深挖.
- **三层互补与裁决**: 宪法 (工程) > 任鑫 (单讲师深钻) > 本库 (全站广基); 语料本体永不入库 (280KB+, 就地查阅).

### Wired
- `SKILL.md`: proposal-forge bullet gains the 六场景地图 pointer; reference-table row; V4.1.12 entry (V4.1.7–V4.1.9 and V3.21.0–V4.1.6 merged into one V3.21.0–V4.1.9 line to hold the 500-line body budget); footer.
- `references/renxin-ai-product-methodology.md`: header cross-links to the arsenal (广基 vs 深钻).

### Verified
- `upgrade_audit.py`: 48/48, 0 errors, 0 warnings. Main SKILL.md body under the 500-line budget.

## [4.1.11] - 2026-09-10

### Added — 缝合怪工程教义 (Stitching-Monster Engineering Doctrine)
Second targeted mining run of the PAI-Station 智库→Super-Skill self-learning pipeline, this time deep-reading 任鑫《AI原生组织转型：不是转型组织来用好AI，而是用AI来替代组织》(159 min) for the author's central question: **AI 产品各环节自身做得好不稀奇——环节之间的缝合、交接、调度、协同没做好，产品就无法生产级运行** → **[references/stitching-monster.md](references/stitching-monster.md)**:

- **核心论断（课程原文实证）**: 阿姆达尔定律 ("所有的贡献都会被瓶颈吃掉"——门到门 340min / 洗菜10倍vs只有4个灶台 / Meta 10×写码被审核卡死) · 协调是通用瓶颈 (白领 60%+ 时间在交接对齐；"不是在做事情，是在传递这件事情上面") · **火星气候轨道器** (双方各自完美、公制/英制未显式 → 3 亿美元坠毁——零件全对、缝合契约未显式 = 整机报废) · "AI 不是组织的工具，AI 是组织的竞品".
- **缝合怪三律**: 律一 **零件层**用世界最好不自己造 (=C4; 缝合怪≠拼凑怪) · 律二 **接口层**显式交接契约 (上游 DoD 产出+验收+实测 → 下游准入闸门; 更高形态 "理想的交接是没有交接"——同一中央对象自动传导, 福特传送带) · 律三 **整机层**生产级跑通 (=C10/C12; 检查四件套: 自动门禁+对抗式检查+兜底回滚+检查检查机制——Zoo Work 400 项全勾仍有 bug).
- **推进四件事** (环节间调度/管理/协同的工程化, "PMO 就是专职补缝儿的"): 发现工作 (自己举手) · 分配工作 (工作找人) · 传导工作 (自动传导, 打回即暴露隐性知识) · 检查工作 (门禁+对抗+回滚).
- **瓶颈定位法**: 人肉传导掩盖瓶颈 (人人看起来都忙), 流水线化后堆积如山者现形; 每轮优化第一步 = 定位最慢环节/最长等待, 火力只压瓶颈.
- **自学习闭环**: 缝合接口 = 天然遥测点 (交接成功率/等待时长/打回率) · 打回即资产 (隐性知识写回流程, "能力一次一次累积") · 人机交互本身也复盘 (任鑫 AI 发现 "80 次等待>15min" → 产出 "后台运行" 指令) · 与 C0 复利元则同构.

### Wired
- `SKILL.md`: Core Philosophy gains **缝合怪原则**; Phase 2 C4 line gains 律一 (零件必须各自世界级); Phase Transition Rules gain **缝合契约** (每个闸门 = 上游 DoD + 下游准入, 隐式假设=缝合缺陷); Phase 10 Analyze gains **瓶颈优先**; reference-table row; V4.1.11 footer entry (V4.1.9 merged into V4.1.7–V4.1.9 pairwise; redundant "Full version history" line removed — V3.21.0–V4.1.6 entry already points to CHANGELOG — to hold the 500-line body budget).
- `references/renxin-ai-product-methodology.md`: header cross-links to stitching-monster (same course, deeper cut).

### Verified
- `upgrade_audit.py`: 48/48, 0 errors, 0 warnings. Main SKILL.md body under the 500-line budget.

## [4.1.10] - 2026-09-10

### Added — 任鑫 AI 产品方法论 (external-wisdom integration, first self-learning run)
First product of the PAI-Station 智库→Super-Skill self-learning pipeline (任鑫 = 前京东 O2O 副总裁、混沌创新领教、「AI 炼金术」主理人): his 混沌学园 14 主讲课 + 1 专场 (~100 万字 transcripts, 6 parallel agents) distilled into **[references/renxin-ai-product-methodology.md](references/renxin-ai-product-methodology.md)** — the **applied-layer product doctrine** complementing the engineering constitution (宪法管怎么建，本文管在哪打、怎么赢钱). Full source: PAI-Station `data/hundun/任鑫AI产品经验汇总.md` (paid-corpus distillate, internal use).

- **选品五法**: 三圈交集 (用户任务×AI 新能力×自身优势，圈每月重画) · **三筛 离钱近·有套路·不严谨** (AI 应用选战场；无套路=掷骰子，极严谨=留给巨头) · 新能力×新场景×新人群盘点 (勿用新科技复现老模式) · 小切口垂直人群 (门槛越低市场越大) · 新市场三开关 (门槛↓90%/价格↓90%/被忽略的隐性市场).
- **产品设计五原则**: JTBD 用户任务三步法 (功能/情感/场景——"授人以鱼，不如授人以一个听话的机器人") · 三种产品机会 (补能力/优界面/打通窄场景) · 交互三性 (勿做成聊天框) · 精准分发→精准生成 · 静态内容→定制化服务.
- **商业纪律**: 第一天就变现 · 按价值定价不按成本 · 壁垒在模型之外 (独占数据/工作流/复杂度——王博龙:"复杂度决定别人追赶你的周期"; 数据飞轮从第一天设计进交互).
- **人机协作心法**: 任务拆解到工序颗粒度是元能力 · 提示词四法+母提示词 · **老板模式** (AI 发散量产，人只挑选+挑刺) · "但凡做成了什么，就沉淀为 skill" (与 C0 复利元则同构).
- **避坑红线 + 金句裁决库**: 20 条反共识避坑 (复现老模式/万能产品/聊天框化/先冲量后变现/自研 agent 平台…) + 15 句裁决引语.
- **Conflict adjudication**: 三筛 vs **C1 最难优先** → 互补不冲突——三筛管**应用层选品** (在哪打)，最难优先管**护城河工程** (建什么守得住)；"复杂度决定追赶周期"即最难优先的商业表述。产品项目先过三筛选战场，选中后按 C1 把最难处做深。第一天变现 vs C7 十倍批准 → 顺序执行 (批准前算清三筛与变现闭环，批准后按 C8 全自主).

### Wired
- `SKILL.md`: proposal-forge bullet gains **任鑫选品五法**; Phase 1 gains **任鑫三筛** gate; Phase 4 gains **JTBD 用户任务三步法**; reference-table row; V4.1.10 entry (V4.1.7/V4.1.8 and V4.1.3–V4.1.6/V3.21.0–V4.1.2 merged pairwise to hold the 500-line body budget); footer.

### Verified
- `upgrade_audit.py`: 48/48, 0 errors, 0 warnings. Main SKILL.md body under the 500-line budget.

## [4.1.9] - 2026-09-09

### Added — C0 复利元则 · The Compounding Meta-article
Integrated the author's stated development philosophy into the constitution core as its **meta-article** — the rule that generates and demands the other articles keep compounding:

> 真正拉开差距的不是它今天能做多少，而是今天发生的纠正、判断和失败，能否让明天的工作更好。模型提供一次性的能力，组织真正拥有的资产，是把一次成功变成可重复的方法，把一次失败变成不会再犯的约束，把专家的一次纠正变成所有人下一次都能使用的判断。最顶级的模式是：通过迭代循环实现螺旋上升。

- **[references/dev-constitution.md](references/dev-constitution.md) → V2.1**: new 序 subsection **C0 — 复利元则** with the three-asset mapping table (一次成功→可重复的方法: GEP Capsule / playbook 模板 / PROPOSAL 范式 · 一次失败→不会再犯的约束: 红线 R1–R12 / 守卫测试 / Do-Not-Repeat · 一次纠正→可复用的判断: 宪法条款 / CLAUDE.md / cerebrum) and the enforcement hook — **违宪的不是犯错，而是犯了错却什么都没留下**. Enforcement map gains the C0 row (every iteration/project must deposit ≥1 reusable asset — Phase 10 per-round 复利检查 + Phase 12 evolution deliverable).
- **[references/cc-command-playbook.md](references/cc-command-playbook.md)** §3: new **每轮复利检查 (C0)** — each ralph-loop round must name the reusable asset it sedimented; 迭代循环的意义是螺旋上升，不是原地转圈.

### Wired
- `SKILL.md`: Core Philosophy gains **复利原则 (Compounding, constitution C0)**; constitution line → V2.1; Phase 12 evolution bullet names the three transformations; reference-table row; V4.1.9 entry (V4.1.5/V4.1.6 and V4.0.0–V4.1.2/V3.21.0 entries merged pairwise to hold the 500-line body budget); footer.

### Verified
- `upgrade_audit.py`: 48/48, 0 errors, 0 warnings. Main SKILL.md body under the 500-line budget.

## [4.1.7] - 2026-09-08

### Added — 开发宪法 (Development Constitution)
Distilled the author's long-run Claude Code interaction records and delivered-project evidence (source transcript: `优化改进建议/AI开发项目全流程经验提炼与开发宪法更新指南_Transcript_2026-09-08.docx`; grounded in We-AIPO's `PROPOSAL_100x.md` methodology) into **[references/dev-constitution.md](references/dev-constitution.md)** — the non-negotiable layer above the workflow. Violation = redo the phase, not "preferably".

- **甲部 提案宪法**: **C1** target the hardest real problem (a "good-enough" plan is unconstitutional at proposal time) · **C2** boldness is legal — previously unthinkable ideas belong in the proposal; the ambiguity gate must never become a boldness gate · **C3** world-best AND landable after researching GitHub/the open network — hard-to-implement is acceptable, suboptimal is not.
- **乙部 调研宪法**: **C4** stand on the shoulders of giants — never build from scratch what the world built well; clone/adapt/stitch (license permitting) is the correct high-efficiency path; 从零造轮子 is a violation.
- **丙部 技术方案宪法**: **C5** the optimal solution under actual constraints, for this project's goal, recorded as ADRs — "都能实现" is an abdication, not a selection.
- **丁部 红线 R1–R6**: R1 代理用完即关 (enforced by V4.1.6 `push`) · R2 no silent failure (We-AIPO's 163 `except:pass` cleanup) · R3 root-cause-before-fix · R4 no "can't" without exhausted escalation · R5 verifier > generator · R6 security checks before commit.
- **戊部 enforcement map**: every article bound to the phase gate that enforces it (C1/C3 → ten× gate + scorecard; C4 → Phase 2 clone-adapt ≥80%; C5 → Phase 5 ADRs; R1–R6 → Phase 9/10 + hooks).
- **己部 evidence**: each article traced to where it proved itself (We-AIPO PROPOSAL_100x, research ports, ROUND3-7 route records, the 2026-08 dead-proxy push incidents).

### Added — restored two companion constitutions (post-incident)
During the global install for this release, `robocopy /MIR` deleted two constitution
files that earlier sessions (We-AIPO, 2026-09-07; AI-Station, 2026-09) had written
**directly into the global install** instead of the repo — exactly the drift `/MIR`
is designed to remove. Both were recovered byte-perfect from those sessions' JSONL
transcripts (each had exactly one Write, no Edits) and are now committed to the repo
so they can never be lost to a mirror again:

- **[references/weaipo-constitution.md](references/weaipo-constitution.md)** — We-AIPO 开发宪法（全局适配版）: 12 principles (数据不信报表信产物账 · 改进以真实用户数据为基础 · 吞异常不吞痕迹 · 教训固化成守卫测试 · 探针语义分离 · 单径法无降级 · 一切无界皆事故 · 站在成熟库肩上 · 用户主权红线 · 人工前置集中一次 · 跑中不改码 · 螺旋闭环) + 12 stop-on-sight violations + conflict-adjudication order + companion mechanisms. The runtime constitution for unattended production systems.
- **[references/pai-station-doctrine.md](references/pai-station-doctrine.md)** — PAI-Station 开发宪法（全局适配版）: 12 principles (站在巨人肩膀 ≥10-project comparison · 最难优先 with 价值密度公式 · 巨人肩上再攻坚 · 100× 升维对照表 · 软承诺硬化 · 借鉴成熟环境配方 · 红队常态化 · opt-in 铁律 · 信任先于能力 · 密钥红线 · 交付即通知 · 排期可证伪) + stop-list + adjudication order. The value/methodology adjudication layer.

Cross-linked as companion layers in `dev-constitution.md` and the SKILL.md reference table. **Lesson recorded**: the global install is a mirror — author in the repo, install from it.

### Wired
- `SKILL.md`: Core Philosophy constitution line; Phase 0 (C2 boldness/C1/C3), Phase 2 (C4), Phase 5 (C5) in-place enrichments; reference-table row; V4.1.7 entry; footer. Collapsed V4.0.0–V4.1.2 version entries to one line (details in CHANGELOG) to stay under the 500-line body budget.
- `skills/proposal-forge/SKILL.md`: ten× gate named as the C1/C3 enforcement point.

## [4.1.8] - 2026-09-08

### Added — 宪法 V2: full-portfolio mining (438-page plan + ~40 delivered projects)
Expanded the constitution from its We-AIPO/transcript basis to the author's entire delivered portfolio. Mining inputs: `优化改进建议/总包大脑实战方案.pdf` (438 pages, 29.5万字 — the author's own battle plan for the 总包大脑 system incl. their Claude-Code driving playbook) + the project trees `E:\CPOPC` (31 dirs) and `E:\AIResearch` (~25 sub-projects), surveyed by 8 parallel mining agents with file-level citations.

- **[references/dev-constitution.md](references/dev-constitution.md) → V2** — 5 articles + 6 red lines grow to **16 articles + 12 red lines**, restructured into six 部:
  - **丁部 人机协作 C6–C9** (new): 指令只提需求与标准不提过程 · 十倍方案批准才动工 (Fund-Fortune: "未批准不写一行业务代码") · 批准后全自主不跳步不打扰 (预检原则) · 完工交账+成功经验固化复用 ("之前成功的方法怎么不用呢").
  - **戊部 交付验收 C10–C13** (new): 生产级>无人值守 · **ZBBrain 检验** (Write-Max: 全套 14 阶段文档却 total_runs=0 vs Write-Pro 14,840 行在产 → 投产证据>文档完备) · 修复必附 before→after 实测数据 (0/75→75/75, 690.8s→150.9s, 17h→2h) · 金标准验证不假完成 (URL 跳转/服务器回显/剪贴板序列号/草稿箱消失) · 容错优先一次跑完 (核心单径、辅助降级不停播).
  - **己部 数据内容 C14–C16** (new): 禁止虚构+交叉验证 (≥3 独立源/官方≥70%/nav_audit 双源对账/采集缺口如实披露) · 防未来函数防数据毒化 (D 日只用 ≤D−1 净值; 假跳变截断) · 内容保真+诚实汇报 (158/158 但覆盖 14% 如实写; 诚实权衡声明).
  - **红线 R7–R12** (new): 账号安全至上 (拟人间隔永不自动调整/单账号串行/直播真人动作) · 只增不删代码级硬化 (零 delete 路径/危险端点黑名单/按钮白名单断言) · 日预算硬顶宁可拒启 (收费模型白名单闸门) · 反爬主动限流 (到 450 次主动暂停 20min) · 密钥外置 (提示词与文档永不出现明文密钥 — PDF 本身即反面教材) · 人工终审边界 (四灯分级, <0.85 转人工).
  - C1–C5 enriched (Fund-Fortune 提案自驳结构 · 三级借用 · 逆向实测矩阵 · RSS>平台 API · 语义验证); enforcement map extended to all 16 articles; new 壬部 quantified evidence table (~14 projects incl. 反面证据).
- **[references/cc-command-playbook.md](references/cc-command-playbook.md)** (new operational companion): the author's proven instruction templates as copy-paste assets — 六步元链 (SkillMix) · 批准制指令模板 · ralph-loop 句式与预算 (10-20/50/100 + 六条终止条件) · 无人值守三句式 · 需求文档回放法 · 运行节奏参数表 (轮询/间隔/限流/错峰/止损/分片) · 答前 8 问答后 5 问自查 · 实测 √/× 工具矩阵 · 通知与审计.

### Security
- The mining materials contain **live credentials** (bigmodel GLM key, 百度/MiniMax/Fish.audio keys, 企微 webhook, 微信 AppSecret, QQ 授权码…). Verified: none were ever committed or pushed (the pushed transcript docx scanned clean). `.gitignore` now pins `优化改进建议/*.pdf` + `_pdf_extract.txt` permanently out of the repo. Rotation recommended for keys that appeared in the PDF.
- Noted for follow-up (outside this repo): `E:\CPOPC\MD2Nwechat/PROJECT_REPORT.md` historically logged 3 公众号 AppID in plaintext (a 2026 remediation commit 4de9443 cleaned configs; the report file predates it).

### Wired
- `SKILL.md`: Core Philosophy constitution line → V2 scope; reference rows (constitution V2 + playbook); V4.1.8 entry (V4.1.3/V4.1.4 entries merged to hold the line budget); footer.
- `skills/proposal-forge/SKILL.md`: ten× gate now named as the C1/**C3/C7** enforcement point.

### Verified
- `upgrade_audit.py`: 48/48 sub-skills, 0 errors, 0 warnings (incl. the new reference links).
- Main SKILL.md body held under the 500-line budget.

## [4.1.6] - 2026-08-18

### Added — Clash API layer + one-command `push` (from We-AIPO)
Ported We-AIPO's Clash **REST API** approach (`src/utils/proxy_mgr.py`, `src/utils/sched_guard.py`, `scripts/push_github.py` — battle-tested over 290+ commits) into the `clash-proxy` sub-skill. Mode switching no longer relies on GUI automation: it goes through the Clash external controller, which is silent, fast, and leaves no TUN/DNS residue.

- **API auto-discovery** (`api_base()` / `api_secret()`): `CLASH_API`/`CLASH_SECRET` env → `~/.config/clash/config.yaml` (`external-controller:` port + `secret:`) → probe table (20225 CFW GUI, 11845 headless core, 9090 upstream default), each candidate probed with a real `GET /version`; success cached. **Port drift is the #1 silent killer** — We-AIPO once hardcoded port 18886 and every API call silently failed (W18). Live-verified on this machine: discovers `127.0.0.1:25148` (the port the config drifted to) with zero configuration, and no secret is ever hardcoded in this repo.
- **Mode switching** (`set_mode()`): `PATCH /configs`. `global` defaults to **TUN off** (traffic opts in via explicit proxy env — domestic DNS never hijacked; `tun=True` opts into whole-system capture). `direct` also disables TUN + fake-IP DNS, so killing/leaving Clash can't poison DNS with `198.18.x.x` residue (We-AIPO 2026-08-07 lesson).
- **Node pinning** (`pin_node()`): `PUT /proxies/GLOBAL` — exit-country drift across runs is a risk-control trigger for Google-class services (We-AIPO FIX-0818p). Node from arg or `CLASH_NODE`; no-op when unset.
- **`release()`** (W18 NetworkOrchestrator pattern): switch direct + system proxy off + flushdns but **leave Clash running** — cheaper than a full stop between repeated proxy sessions, avoids TUN/DNS churn.
- **`push` command** — the We-AIPO `push_github.py` recipe as one CLI: optional commit → show unpushed commits (`git log @{u}..HEAD`, early-exit if none) → proxy up (`start()` if needed) → API global + pin node → `git push` with proxy env (120s) → **one direct-fallback retry** (proxy overridden empty, 60s) → close (`stop()` full exit, or `release()` with `--keep`).
- **New diagnostics**: `mode` CLI (API base, reachability, current mode, port status, fake-IP DNS check); `dns_hijacked()` detects the `198.18.0.0/16` fake-IP range.
- **`stop()` reworked** (We-AIPO `exit_clash` recipe): API switch to direct **first** (no TUN/DNS residue even if the kill fails) → system proxy off → graceful Ctrl+Q → `taskkill` WM_CLOSE → `/F` only for residue (Clash runs as the current user at normal integrity — no UAC; the old blanket "never taskkill" rule is refined, not dropped) → best-effort `sc stop "Clash Core Service"` → flushdns → verify no process remains.
- **`is_running()`** broadened: matches `clash-win64`, `clash-verge`, `mihomo`, `clash-core-service`, `clash for windows`.

### Tests
- `test_clash_proxy.py` 12 → **34 cases**, all green: config.yaml port+secret parsing (incl. missing-file safety), discovery ordering + caching + all-down fallback, mode-switch payload correctness (direct disables TUN+DNS; global defaults TUN-off; TUN opt-in), node-pin noop/PUT semantics, fake-IP detection, `release()` vs `stop()` semantics, and the full push recipe (nothing-to-push early exit, commit+push+close, direct fallback overrides proxy before the subcommand, `--keep` releases instead of stopping).
- Live smoke on this machine: `mode --json` → `api_base=http://127.0.0.1:25148`, `api_reachable=true`, `mode=direct`, `dns_hijacked=false`.

### Wired
- `skills/clash-proxy/SKILL.md`: new contract (push/global/direct/mode commands), API how-it-works table, push recipe, provenance, 34-test inventory.
- `SKILL.md`: clash-proxy bullet + V4.1.6 version entry + footer. `references/skills-matrix.md`: Infrastructure row.

## [4.1.5] - 2026-08-17

### Added — Full sub-skill upgrade sweep (48 skills)
A complete upgrade pass over every sub-skill, driven by two new verifier/tool scripts in `skills/pre-run-upgrade/scripts/` — the upgrade is now **measured, not asserted**:

- **`upgrade_audit.py`** (12 tests) — audits every `skills/*/SKILL.md`: frontmatter parses; `name` matches the directory; description is trigger-useful (≥40 chars) and within the Claude Code limit (≤1024); body ≤500 lines (progressive disclosure); relative links resolve. Link checking is **CommonMark fence-aware** (fences close only at same-marker lines of ≥ length), so template placeholders like `{badge_url}` inside code blocks are correctly ignored.
- **`progressive_split.py`** (9 tests) — brings an oversized SKILL.md under budget by moving `Version History`/`References` first, then tail topic sections, into `references/details.md` with a `## Detail Reference` pointer. Fence-aware (never splits inside a code block), keep-always sections pinned (`Integration with Super-Skill`, `Deliverables`, plus `--keep`), relative links rebased with `../`, `--dry-run`.

### Changed — all 20 over-budget sub-skills brought under the 500-line budget
`testing-automation` 716→438 (TDD Workflow/Cycle pinned as operational core) · `api-patterns` 685→299 · `automated-documentation` 683→375 · `error-recovery` 676→471 · `performance-optimization` 644→440 · `context-management` 615→448 · `monitoring-observability` 603→399 · `search-indexing` 599→479 · `state-management` 598→455 · `accessibility-a11y` 594→398 · `darwin-evolution` 593→492 (dedups Strategy Presets/Configuration vs EVOLUTION.md) · `real-time-websockets` 577→443 · `data-patterns` 575→395 · `feature-flags` 562→351 · `security-scanning` 557→427 · `code-transformation` 547→483 · `advanced-reasoning` 542→468 · `file-storage` 537→470 · `prompt-engineering` 531→444 · `cicd-automation` 514→475. No content deleted — moved sections live in each skill's `references/details.md`.

### Fixed
- **prompt-engineering**: pre-existing **unbalanced nested fence** (a ` ```markdown ` example embedding ` ```json ` — illegal same-length nesting) that made every downstream section unparseable. Repaired with a 4-backtick outer fence (CommonMark-correct).
- `upgrade_audit` false positives: 11 "unresolved links" in `automated-documentation` were template placeholders inside code fences.

### Strengthened — V4.1.4 knowledge propagated into 5 sub-skills
- `systematic-debugging` ← Phase 0 red-first feedback loop (10-rung ladder + tightening + flake repro-rate)
- `verification-gate` ← two-axis review (Standards ∥ Spec)
- `context-compressor` ← phase-boundary options + smart-zone + reference-don't-duplicate + redaction
- `brainstorming` ← grilling deep path (design tree, frontier rounds)
- `pre-run-upgrade` ← documents its own tooling; "0 errors, 0 warnings" is the definition of an upgraded sub-skill set

### Verified
- `upgrade_audit.py`: **48/48 sub-skills, 0 errors, 0 warnings** (frontmatter, descriptions, body budgets, links all clean).
- All 20 split files fence-balanced; `Integration with Super-Skill` retained in every SKILL.md.
- `health_check.py`: healthy=true, 9 test suites, 0 broken links, 0 consistency warnings.

## [4.1.4] - 2026-08-17

### Added — `real-engineering` sub-skill (from mattpocock/skills)
Integrated [mattpocock/skills](https://github.com/mattpocock/skills) ("Skills For Real Engineers", MIT) — 25 stable composable skills — as the `real-engineering` sub-skill (48 total). Philosophy: small, composable disciplines that live at the **interaction points** (alignment, language, human-only steps), complementing Super-Skill's autonomous spine.

- **5 absorbed mechanisms**:
  1. **Grilling** — design-tree interview in rounds over the *frontier* (settled-prerequisite questions); facts are the agent's job, decisions the user's. The deep path beside the Hybrid Clarification Gate's quick path (Phase 4).
  2. **Ubiquitous language** — `CONTEXT.md` glossary (terms + `_Avoid_` banned synonyms, nothing but the glossary) + ADRs gated by the 3-part test (hard to reverse + surprising + real trade-off) (Phase 3/5).
  3. **Tracer-bullet tickets** — vertical slices each declaring blocking edges; wide refactors sequence expand–contract (Phase 6 upgrade).
  4. **Wizard** — generate an interactive bash script for steps only a human can perform; ships the full wizard library `scripts/wizard_template.sh` verbatim (with provenance header) (Phase 7/11).
  5. **Red-first bug diagnosis** — build one command that already goes red on *this* bug (10-rung ladder), tighten it, raise flake repro rate; never hypothesise without it (Phase 8/9 upgrade).
- **3 strengthened mechanisms**: two-axis code review (Standards ∥ Spec, Phase 9 `verification-gate`); smart-zone phase boundaries (Continue/clear/handoff/subagent/compact, `context-compressor`); wait-what re-pitch habit.
- **`scripts/context_lint.py`** (new verifier) — lints CONTEXT.md glossaries (empty definitions, duplicate terms, stray/empty `_Avoid_`) and `docs/adr/` numbering (NNNN-slug.md format, duplicate numbers, missing H1). Missing paths are deliberately clean (lazy creation).
- **`scripts/test_context_lint.py`** — 14/14 tests, incl. non-ASCII glossary safety and a bash-probe guard (Python's subprocess may resolve a non-functional WSL bash; probe before `bash -n`).
- **`references/mattpocock-skills.md`** — full 25-skill → Super-Skill mapping (absorbed / strengthened / covered) with in-depth mechanism details, plus what was deliberately NOT absorbed.

### Wired
- `SKILL.md`: sources-table row; Phase 3/4/6/9/11 enrichment; counts 47→48; V4.1.4 entry; footer. Collapsed the V3.21/V3.20 version entries to one line (full history in CHANGELOG) to stay under the 500-line body budget.
- `references/skills-matrix.md`: new "Real Engineering" section + heading 47→48.
- Root `README.md`: badges/counts 47→48, Influenced By row, feature bullet.

### Verified
- `health_check.py`: healthy=true, real-engineering auto-discovered (7th suite), 0 broken links, 0 consistency warnings.

## [4.1.3] - 2026-08-05

### Added — `clash-proxy` sub-skill (Infrastructure)
Integrated the Clash proxy manager — required to reach GitHub / HuggingFace / PyPI from this machine — as a first-class sub-skill (47 total). The source skill was **doc-only with a missing script**; this release implements the documented contract so it actually works end-to-end.

- **`skills/clash-proxy/scripts/clash_proxy.py`** — pure-stdlib (urllib + subprocess + ctypes), Windows-focused, cross-platform-graceful:
  - `start()` — launch Clash via `explorer.exe`, poll port 7890 until the proxy reaches the open internet (≤120s), best-effort auto-dismiss the Windows firewall `允许访问` dialog once.
  - `status()` — ground truth: a real request through `127.0.0.1:7890` to `https://github.com`. A live process whose port is closed still returns False.
  - `stop()` — focus the Clash window + send `Ctrl+Q` (Electron quit). **Never `taskkill`** (triggers UAC).
  - `run_with_proxy(cmd, close_after=False)` — inject `HTTP_PROXY`/`HTTPS_PROXY` and run; `close_after=True` realizes the **We-AIPO "用完即关"** pattern (stop the proxy when the command finishes).
  - CLI: `start | status | stop | run -- <cmd> [--close-after]`. Config via `CLASH_EXE` / `CLASH_PORT` / `CLASH_TEST` env.
- **`skills/clash-proxy/scripts/test_clash_proxy.py`** — 12 tests (status on dead/live port, env config resolution, `run_with_proxy` env injection, argparse, cross-platform guard). GUI paths intentionally not live-tested. Auto-discovered by `health_check.py`.
- **`skills/clash-proxy/SKILL.md`** — adapted from the source doc, with the script now real and the We-AIPO "用完即关" cross-link to `references/audit-loop-case-study.md`.

### Wired
- `references/skills-matrix.md` Infrastructure section + heading count 46→47.
- `SKILL.md` sub-skills list + counts 46→47 + Version V4.1.3 + footer.
- Root `README.md` badges + counts 46→47.

### Verified
- `health_check.py`: healthy=true, clash-proxy auto-discovered (6 suites now), 0 broken links, 0 consistency warnings (count-staleness check confirms 47 everywhere).

## [4.1.2] - 2026-08-05

### Added — We-AIPO development experience → GEP Capsule (Phase 12)
Distilled the successful We-AIPO (`自媒永动机`) build into a reusable Capsule so future projects inherit the methodology. Source: a WeChat-ecosystem content-autonomy engine — **126 Python modules · 218 tests · 78 deep optimizations · 11/11 unattended stages · 290 commits in ~2 weeks**.

- **`references/audit-loop-case-study.md`** — the 5 reusable patterns extracted from We-AIPO, each with concrete evidence and a "why it works" tied back to a Super-Skill mechanism:
  1. **Run-log-driven audit** — every optimization round opens with a reconstructed run timeline + waste calculation (Phase 10 *Analyze*).
  2. **Root-cause-before-fix** — name the exact root cause + rule out the wrong hypothesis with before/after code (Iceberg Rule).
  3. **Numbered, scoped fixes** — S1-SN / F1-FN, each bound to specific files in an impl table (Autonomous Loop small-commits).
  4. **Fail-closed multi-judge gates** — thresholds + ≥2 judges + U1–U4/H1–H2 gates + low-score retry (Variance Inequality).
  5. **Cumulative-metric tracking** — optimization/test/unattended counts drift upward across rounds as the success signal.
  Includes a **reusable audit-proposal template** (the `PROPOSAL_ROUND*.md` shape) for Phase-10 rounds.
- **GEP Capsule `capsule_we_aipo_audit_loop_20260805`** appended to `assets/gep/capsules.json` (gene: `gene_gep_optimize_prompt_and_assets`, confidence 0.9, with structured evidence) — reusable by `darwin-evolution`.
- **Phase 10 (Ralph Loop)** enriched in SKILL.md to name We-AIPO as the evidenced exemplar + pointer to the case study.

### Verified
- `health_check.py`: healthy=true, 6/6 suites, 0 broken links, 0 consistency warnings. New reference + capsule JSON are link-valid and parseable.

## [4.1.1] - 2026-08-05

### Changed — Self-consistency hardening (verifier > generator)
A round of self-optimization targeted at the project's own stated lever — *strengthen the verifier, not the generator*. `health_check.py` now catches the classes of drift this release fixes, so they can't recur silently.

### Added
- **`health_check.py` skill-integrity checks** — two new functions:
  - `_check_skill_integrity()` verifies every `skills/<name>/` has a `SKILL.md` with parseable frontmatter (`name` + `description`). Structural defects now affect `healthy` (treated like broken links).
  - Count-staleness: extracts the "NN+ skills" claim from `SKILL.md` and `references/skills-matrix.md` and **warns** (non-fatal) when the documented count undersells the actual `skills/` count by ≥3. This is exactly the drift that had crept in (41+, 29+ vs actual 46).
- **`references/skills-matrix.md` — "Core Skills (Always Available)" section**: 13 core skills were listed in `SKILL.md` but absent from the integration matrix (`verification-gate`, `memory-pipeline`, `context-compressor`, `autonomous-loop`, `pre-run-upgrade`, `post-run-evolution`, `high-agency`, `cognitive-modes`, `anatomy-scanner`, `cerebrum`, `token-tracker`, `buglog`, `design-qc`). Added.

### Fixed
- Stale skill counts: `SKILL.md` "41+ specialized" → 46; `skills-matrix.md` heading "29+ Specialized" → 46. (Verifier confirms: `health_check.py` now emits zero count warnings.)
- Root `README.md` had **two `## Demo` sections** — merged into one bilingual section.
- `SKILL.md` was 520 lines — **over the project's own 500-line token budget**. Trimmed the redundant Quick Start worked example (duplicates the 14-Phase section + README) and compacted the GEP Asset Files block → **498 lines**.

### Tests
- `health_check.py`: healthy=true, 5/5 sub-skill suites green, 0 broken links, **0 consistency warnings** (was: 2 count warnings before the fixes).

## [4.1.0] - 2026-07-31

### Added — AI-Mastery Protocol (`ai-mastery-7`)

Operationalizes the 7 disciplines distilled from Boris Cherny's (creator of Claude Code) methodology. Core thesis: don't treat AI as a tool — it's an autonomous agent; give it **context + tools**, then let it run the whole workflow. Most users extract <1% of their AI's capability; this sub-skill binds existing Super-Skill mechanisms to the 7 human-side disciplines that most multiply output, and fills the 3 genuine gaps.

- **`ai-mastery-7`** sub-skill — the integrative layer. Maps each of the 7 disciplines to the Super-Skill mechanism that implements it, ships an onboarding dialog (D1), a plan-before-code guardrail (D5), and a verifier>generator feedback-loop harness (D6). Includes an AI-mastery maturity checklist.
- **`weekly_retrospective.py`** (Discipline 4, **new tool**) — turns `git log` for a date range into a clear weekly report: **Delivered** / **In progress** / **Scope signals** (oversized commits) / **Hotspots** (paths touched ≥3×). Markdown or `--json`. Turns the fuzzy "what did I do this week?" into an honest list.
- **`rationale_mining.py`** (Discipline 3, **new tool**) — surfaces the **why** behind a path's current state: **origin** (first commit), **formative changes** (top-N by churn), **recent drift**, and a per-region **blame segment map** for single files. Markdown or `--json`.
- **`references/ai-mastery.md`** — full discipline→mechanism mapping table, deeper protocols for D1/D5/D6, and the anti-patterns the 7 disciplines forbid.

### Disciplines → mechanisms
| Discipline | Mechanism | Status |
|-----------|-----------|--------|
| D1 Let AI teach you itself | onboarding dialog | **new protocol** |
| D2 KB Q&A onboarding | Phase 3 + `continuous-learning-v2` | exists, documented |
| D3 History → "why" | `rationale_mining.py` | **new tool** |
| D4 Weekly retrospective | `weekly_retrospective.py` | **new tool** |
| D5 Plan before code | Phase 4 gate + `brainstorming` | exists, reinforced |
| D6 Verifier > generator | `verification-gate` + Phase 10 Ralph Loop | exists, reinforced |
| D7 Long-term memory | `memory-pipeline` + `cerebrum` + CLAUDE.md | exists, documented |

### Tests
- 11/11 unit tests green (`skills/ai-mastery-7/scripts/test_ai_mastery.py`), discovered automatically by `health_check.py`. Runs on a temp git repo (offline, deterministic).
- Includes a **Windows UTF-8 regression**: non-ASCII (Chinese + em-dash) commit messages must not crash the GBK-default subprocess decode, and CLI stdout bytes must be valid UTF-8 even when redirected.
- Live smoke test on this repo verified: weekly retrospective buckets real commits; rationale miner produces origin + formative + blame-segment map for a real file.

### Fixed
- `weekly_retrospective.py` / `rationale_mining.py`: force `encoding="utf-8"` on both git-subprocess output (was crashing on non-ASCII under GBK Windows locales) and stdout/stderr (was emitting GBK bytes when piped/redirected, breaking downstream UTF-8 readers).

## [4.0.0] - 2026-06-18

### Added — IdeaForge: idea→product factory front-end

Extends Super-Skill backwards so a user can start from a raw idea (text / attachment / voice transcript) instead of a spec. Three new front-end stages run before Phase 0, then hand off to the unchanged 14-phase pipeline.

- **`idea-intake`** — deterministic ambiguity scorer (5 fields × 0/1/2) + **Hybrid Clarification Gate**: autonomous unless the idea scores 4–7, then a single batch of ≤3 questions (each with an AI default). Emits `IDEA_SEED.md`.
- **`research-orchestrator`** — 9 pluggable software channels (GitHub, Sogou WeChat, Hacker News, npm/PyPI, App Store, Reddit, ProductHunt, Google Trends, competitor-site) with a uniform `harvest()` contract, 3-level graceful degradation (never raises), dedup (title + content-hash), quality gate, **gap analysis** (proposal-dimension × evidence coverage matrix → targeted re-research), and checkpoint resume. Ports the ResearchFactory-Eng orchestration architecture (EPC channels swapped for software ones). 4 channels live-verified.
- **`proposal-forge`** — four deterministic scorers: **maturity index** (0–100 landscape), **ten× delta index** (`max_axis log10(ours/best)` — the falsifiable 10× gate that kills incremental ideas), data-driven **pricing** (bands from competitor prices), and a 4-dim **scorecard** (feasibility/user-value/monetization/ten×). Emits `PROPOSAL.md` + `BUSINESS_MODEL.md` + `SCORECARD.json`.
- **Proposal Approval Gate** — new 4th interaction point: when the scorecard verdict is `proceed`, present the proposal once (approve/revise/reject), then auto-populate VISION/REQUIREMENTS/ARCHITECTURE and continue to Phase 0. The only new human touchpoint; after it the pipeline is fully autonomous as before.
- **`monetization-scaffold`** (Phase 11 enhancement) — renders a deploy-ready, billable scaffold (Dockerfile, docker-compose, Stripe Checkout + webhook + tiers, CI/CD, env template, one-command deploy for Vercel/Railway/Fly) from the BUSINESS_MODEL pricing. Operationalizes "变现就绪前置到设计阶段".
- **`health_check.py`** — runs every sub-skill's test suite + link integrity on session start (non-fatal); wired into the pre-run Notification hook. The stale-skill early-warning system.
- **`record_outcome.py` + `gene_ideaforge_outcome_learning`** — GEP feedback loop: proposal outcomes (monetized/killed/rejected) become EvolutionEvents so wins turn into reusable Capsules and disconfirmations tighten ten× calibration.

### Tests
- 5 sub-skill test files, all green (idea-intake 8, research-orchestrator 20, proposal-forge 15+13, monetization-scaffold 8, acceptance 7/7).
- End-to-end acceptance: raw idea → intake → live research → scorecard (PROCEED 0.788) → billable scaffold, fully chained.

### Fixed
- Pre-existing invalid JSON in `assets/gep/genes.json` (missing comma in `gene_gep_repair_from_errors.validation`).

## [3.21.0] - 2026-05-07

### Added - OpenWolf Integration (from cytostack/openwolf)

Integrated 5 core systems and 6-hook lifecycle architecture from [OpenWolf](https://github.com/cytostack/openwolf).

#### 6-Hook Lifecycle Architecture

Expanded from 4 hooks to 6 hooks, covering the complete tool lifecycle:

| Hook | Trigger | Action |
|------|---------|--------|
| **Notification** | Session start | Pre-Run Upgrade + Anatomy refresh + Cerebrum freshness |
| **PreToolUse (Read)** | Before file reads | Token estimation, repeated-read detection |
| **PreToolUse (Write)** | Before file writes | Do-Not-Repeat check, Buglog matching |
| **PostToolUse** | After tool execution | Token tracking, Anatomy update, Bug detection, Logging |
| **Stop** | Session end | Post-Run Evolution + Token report + Buglog summary + Cerebrum capture |
| **SubagentStop** | Subagent completion | Agent activity logging |

#### New Sub-Skills

##### anatomy-scanner
Project file indexing with auto-generated descriptions and token estimates.
- Language-aware extractors for 20+ frameworks (TS/JS, Python, Go, Rust, Java, PHP, Ruby, SQL, Docker, etc.)
- Token estimation: `ceil(text.length / ratio)` with code:3.5, prose:4.0, mixed:3.75
- Atomic writes (write to `.tmp` then rename) for crash safety
- ~80% token savings by avoiding unnecessary file reads
- Auto-refresh on staleness (>24h)
- Max 500 files cap, skips binary and >1MB files

##### cerebrum
Cross-session learning system with Do-Not-Repeat patterns.
- 4 memory categories: Do-Not-Repeat (regex patterns), User Preferences, Key Learnings, Decision Logs
- Pre-write hook matches regex patterns and emits warnings
- Jaccard similarity (≥0.8) for deduplication
- Consolidation cycle every 7 days: merge similar, prune stale, promote frequent
- Freshness tracking: warns if cerebrum not updated in >7 days

##### token-tracker
Session token tracking with waste detection.
- Token estimation per read/write operation
- 5 waste patterns: repeated reads, anatomy-suffice, memory bloat, stale cerebrum, anatomy miss rate
- Session ledger with efficiency metrics (useful ratio ≥0.80, savings ratio ≥0.25)
- Pre/post-read hooks for continuous tracking

##### buglog
Searchable bug fix database with auto-detection and similarity matching.
- 15 auto-detected bug patterns (error handling, null safety, guard clause, logic fix, etc.)
- Jaccard similarity matching (≥0.8 duplicate, ≥0.5 related)
- Pre-write matching: surface related past fixes before writing
- Post-write capture: auto-detect and capture novel bug patterns
- Missing buglog detection: warn if 3+ edits without buglog capture

##### design-qc
Automated visual regression testing with sectioned screenshot capture.
- Auto-detect dev servers on common ports (3000, 5173, 8080, 4200, etc.)
- Route detection from pages/app/src directories
- Sectioned screenshots (viewport-height sections, max 8 per route, ~2500 tokens each)
- Multi-viewport capture (desktop 1280×800, tablet 768×1024, mobile 375×812)
- AI evaluation: layout integrity, visual consistency, responsiveness, content clarity, a11y

#### Key Patterns Adopted from OpenWolf

| Pattern | Application |
|---------|-------------|
| **6-Hook Lifecycle** | Every action intercepted via hooks for invisible enforcement |
| **Project Anatomy** | File index with descriptions + token estimates for efficient exploration |
| **Do-Not-Repeat** | Regex-based mistake prevention checked on every write |
| **Token Waste Detection** | 5 patterns for identifying and reducing token waste |
| **Bug Similarity (Jaccard)** | Prevent duplicate bug entries, surface related fixes |
| **Atomic File Writes** | Crash-safe writes via `.tmp` + rename pattern |
| **Invisible Enforcement** | All features work through hooks without changing user workflow |
| **Sectioned Screenshots** | Token-efficient visual capture within budget |

### Changed
- Core Skills table: 14 → 19 entries (added anatomy-scanner, cerebrum, token-tracker, buglog, design-qc)
- Total skills count: 36 → 41
- Standards table: added OpenWolf (cytostack)
- Hooks expanded from 4 to 6 lifecycle hooks
- Settings.json: added 8 new env vars for OpenWolf features
- Notification hook expanded with anatomy refresh + cerebrum freshness + token ledger init + buglog context
- Stop hook expanded with token waste report + buglog summary + cerebrum capture
- PostToolUse: added Read tracking, Edit tracking, design-qc trigger for UI files
- PreToolUse: added Read and Write interceptors
- Frontmatter description updated with OpenWolf integration
- Updated header to V3.21

### Research Sources
- [OpenWolf](https://github.com/cytostack/openwolf) - cytostack
- 6-hook lifecycle: session-start, pre-read, post-read, pre-write, post-write, stop
- Anatomy scanner: language-aware description extraction for 20+ frameworks
- Cerebrum: Do-Not-Repeat regex patterns, cross-session learning
- Token tracker: estimation formula, 5 waste patterns, session ledger
- Buglog: 15 auto-detection patterns, Jaccard similarity matching
- Design QC: sectioned screenshots, multi-viewport capture, AI evaluation

### Migration Guide
- **No breaking changes** - fully backward compatible
- 5 new sub-skills available immediately
- 6-hook lifecycle works automatically via settings.json
- Anatomy scanner triggers on session start
- Cerebrum learning starts accumulating from first session
- Token tracking runs passively in background
- Buglog auto-detects bug patterns during development
- Design QC activates for UI file changes

## [3.20.0] - 2026-04-03

### Added - PUA V2/V3 Integration (from tanweai/pua)

Integrated high-agency methodology V2/V3 from [tanweai/pua](https://github.com/tanweai/pua).

#### Methodology Router
8 task types mapped to 7 corporate methodology flavors:

| Task Type | Flavor | Core Method |
|-----------|--------|-------------|
| Debug/Bug fix | Huawei | RCA root cause + Blue Army self-attack |
| Build new feature | Musk | Question→Delete→Simplify→Accelerate→Automate |
| Code review | Jobs | Subtraction first + pixel-perfect + DRI |
| Research/Search | Baidu | Search is the first step |
| Architecture | Amazon | Working Backwards + 6-Pager |
| Performance | ByteDance | A/B Test + data-driven |
| Deploy/Ops | Alibaba | Set goal→track process→get results |
| Ambiguous | Alibaba | Closed loop (default) |

#### Failure Mode Switching
6 failure patterns with automatic flavor switching chains:
- Spinning → Musk → Pinduoduo → Huawei
- Giving up → Netflix → Huawei → Musk
- Poor quality → Jobs → Xiaomi → Netflix
- Guessing → Baidu → Amazon → ByteDance
- Passive → JD → Meituan → Alibaba
- Empty claims → ByteDance → JD → Alibaba

#### Anti-Rationalization Table
7 AI excuses with counter-arguments and escalation levels. Prevents "I can't", "suggest manual", "beyond capabilities" rationalizations.

#### Additional Patterns
- **Iceberg Rule**: Fix one bug → scan for pattern across codebase
- **Owner Awareness Four Questions**: Root cause? Blast radius? Prevention? Evidence?
- **Calibration Block**: must/should/could priority tiers per task
- **Dignified Exit Protocol**: After exhausting all options, provide structured handoff

### Changed
- `high-agency` skill upgraded to V2.0.0 with full PUA V2/V3 content
- Core Skills table entry updated for high-agency V2
- Phase 8 enhanced with Iceberg Rule and Anti-Rationalization
- Standards table: added PUA (tanweai/pua)
- Frontmatter description updated with high-agency V2
- Updated header to V3.20

### Research Sources
- [tanweai/pua](https://github.com/tanweai/pua) - High-agency AI methodology
- Methodology router: 8 task types → 7 corporate flavors
- Failure mode switching: 6 patterns with automatic switching
- Anti-rationalization: 7 AI excuses with counter-arguments
- Iceberg rule, owner awareness, calibration block, dignified exit

### Migration Guide
- **No breaking changes** - fully backward compatible
- high-agency V2 replaces V1 seamlessly
- Methodology router applies automatically based on task type
- Failure mode switching triggers on repeated failures

## [3.19.0] - 2026-04-02

### Added - cc-harness-skills Integration (from LearnPrompt/cc-harness-skills)

Integrated 3 core skills and 6 key patterns from [cc-harness-skills](https://github.com/LearnPrompt/cc-harness-skills).

#### New Sub-Skills

##### verification-gate
Read-only challenge pass after implementation. Distinguishes "verified" from merely "claimed done."
- Three-state verdict: VERIFIED / UNVERIFIED / FAILED
- Checks: does change match request? did validation actually run? any regressions?
- Rules: read-only by default, findings before summary, never overstate
- Integration: wire as post-implementation gate before marking tasks complete

##### memory-pipeline
Dual-phase memory system combining dream-memory + memory-extractor from cc-harness-skills.
- Phase A (Extract): 4 typed categories — user, feedback, project, reference
- Phase B (Consolidate): dedup, prune stale entries, reindex MEMORY.md
- Rules: MEMORY.md is an INDEX (never content dump, cap 200 lines / 25KB)
- Rules: never store code-state facts that can drift (file paths, function names)
- Rules: organize by topic not chronology, update existing before creating new

##### context-compressor
9-part structured continuation summary for long sessions and handoffs.
- Sections: Request → Concepts → Files → Errors → Problem Solving → User Messages → Pending → Current → Next Step
- Critical rule: preserve ALL user messages — corrections changed direction of work
- Integration: use before agent-to-agent handoffs, context window pressure, session pause/resume

#### Key Patterns Adopted

| Pattern | Source Skill | Application |
|---------|-------------|-------------|
| **Index Not Dump** | dream-memory | MEMORY.md stays concise index, never content dump |
| **Durable vs Ephemeral** | memory-extractor | Never store code-state facts that can drift |
| **Three-State Verdict** | verification-gate | verified/unverified/failed, not just pass/fail |
| **Research-Synthesis-Implementation-Verification** | swarm-coordinator | 4-phase pipeline prevents premature implementation |
| **9-Part Handoff** | context-compressor | Structured session continuation artifact |
| **Proactive with Expiry** | kairos-lite | Background tasks expire after 7 days default |

#### Added to Core Philosophy
- **Index Not Dump**: MEMORY.md is a concise index. Never store code-state facts that can drift.

### Changed
- Core Skills table: 11 → 14 entries (added verification-gate, memory-pipeline, context-compressor)
- Total skills count: 33 → 36
- Standards table: added cc-harness-skills (LearnPrompt)
- Frontmatter description updated with new capabilities
- Updated header to V3.19

### Research Sources
- [cc-harness-skills](https://github.com/LearnPrompt/cc-harness-skills) - LearnPrompt
- 6 skills: dream-memory, memory-extractor, verification-gate, swarm-coordinator, structured-context-compressor, kairos-lite
- Key patterns: prompt+script separation, structured output contracts, read-only by default, durable vs ephemeral

### Migration Guide
- **No breaking changes** - fully backward compatible
- 3 new sub-skills available immediately
- Verification gate can be wired as a post-implementation hook
- Memory pipeline enhances existing memory management
- Context compressor useful for long sessions

## [3.18.0] - 2026-04-02

### Changed - Self-Iteration: Simplicity Criterion Applied to Itself

Applied the autoresearch simplicity criterion to Super-Skill's own SKILL.md.

#### Diagnosed Issues
| # | Issue | Type | Severity |
|---|-------|------|----------|
| 1 | Stale "V3.15" reference in standards header | Outdated | HIGH |
| 2 | Stale "V3.14" reference in hooks header | Outdated | HIGH |
| 3 | Stale "V3.10" reference in auto-update header | Outdated | MEDIUM |
| 4 | Redundant JSON config block (already in settings.json) | Duplication | HIGH |
| 5 | Redundant Context Hub commands (already in sub-skill) | Duplication | MEDIUM |
| 6 | Redundant auto-update env vars (already in settings.json) | Duplication | MEDIUM |
| 7 | Frontmatter 355 chars (recommended <200) | Bloat | MEDIUM |

#### Changes Applied
| Change | Lines Saved | Rationale |
|--------|------------|----------|
| Fixed 3 stale version refs | 0 (correctness) | Accuracy |
| Removed JSON config block | -13 | Lives in settings.json |
| Removed Context Hub commands | -12 | Lives in sub-skill |
| Removed auto-update config | -10 | Lives in settings.json |
| Trimmed frontmatter | -158 chars (44%) | Token budget |

#### Metrics
- SKILL.md: 505 → 459 lines (**9% reduction**)
- Frontmatter: 355 → 197 chars (**44% reduction**)
- Zero functionality lost (simplicity criterion: equal capability, simpler file)

### Migration Guide
- **No breaking changes** - fully backward compatible
- All removed content preserved in settings.json or sub-skill files
- SKILL.md is leaner and faster to load

## [3.17.0] - 2026-04-01

### Added - Research-Driven Self-Iteration

Applied 5 insights from latest AI agent research (March-April 2026):

#### 1. Hierarchical Orchestration (Planner-Worker-Judge)
Evidence: Flat multi-agent architectures fail (Cursor tried 20 equal-status agents → throughput of 2-3). Success requires three roles:
- **Planner**: Explores codebase, creates tasks, assigns priorities
- **Worker**: Executes tasks in git worktree isolation
- **Judge**: Evaluates results, decides keep/discard/rollback

Applied to Phase 8 (Autonomous Development).

#### 2. Context Engineering > Prompt Engineering
The key discipline shift: ensure the agent sees the right information at the right time.
- **Just-in-Time Context**: Load data at runtime via tools, not pre-embedded
- **Progressive Disclosure**: SKILL.md < 500 lines, references loaded on demand
- **Compaction Survival**: CLAUDE.md documents accumulated learnings
- **Token Budget Discipline**: Every paragraph must earn its tokens

Added new "Context Engineering" section.

#### 3. Freedom Levels (Anthropic Official)
Match freedom level to task fragility:
- **High freedom**: Code reviews, refactoring (multiple valid approaches)
- **Medium freedom**: Feature implementation (preferred pattern, acceptable variation)
- **Low freedom**: Database migrations, deployments (exact scripts required)

Applied to Phase 8 task assignments.

#### 4. Variance Inequality (Meta-Insight)
When self-improvement stalls, strengthen the verifier, not the generator.
A weaker generator + strong verifier > strong generator + weak verifier.
Invest more tokens and logic in validation than generation.

Added to Core Philosophy section.

#### 5. Hooks as Deterministic Orchestration
Convert behavioral instructions that MUST always happen from SKILL.md to hooks.
LLM compliance is probabilistic; hook execution is guaranteed.
PostToolUse hooks for auto-logging already in place.

### Changed
- Phase 8 enhanced with Planner-Worker-Judge hierarchical orchestration
- Added Context Engineering section with token budget discipline
- Added Freedom Levels to Phase 8 task assignments
- Added Variance Inequality to Core Philosophy
- Updated description with "hierarchical multi-agent orchestration"
- Updated header to V3.17

### Research Sources
- [AI Coding Agents 2026: Coherence Through Orchestration](https://mikemason.ca/writing/ai-coding-agents-jan-2026/) - Planner-Worker-Judge pattern
- [Anthropic Skill Authoring Best Practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) - Freedom levels, progressive disclosure
- [Self-Improving AI Agents: The 2026 Guide](https://o-mega.ai/articles/self-improving-ai-agents-the-2026-guide) - Variance inequality
- [Claude Code Hooks Guide](https://code.claude.com/docs/en/hooks-guide) - Deterministic orchestration

### Migration Guide
- **No breaking changes** - fully backward compatible
- Phase 8 automatically uses hierarchical orchestration
- Context engineering patterns apply to all phases
- Freedom levels guide task assignment granularity

## [3.16.0] - 2026-04-01

### Changed - Self-Iteration Upgrade (Simplicity Criterion)

Applied the autoresearch simplicity criterion to Super-Skill itself.

#### Diagnosed Issues
1. **Duplicate section**: "2026 AI-Assisted Engineering Standards" table appeared twice (lines 14-31 and 88-104)
2. **Stale version in duplicate**: Duplicate section header said V3.13 instead of V3.15
3. **File bloat**: SKILL.md at 603 lines (recommended <500 lines per skill-creator)
4. **Overlong description**: Frontmatter description was 600+ chars (recommended <200)
5. **Version history bloat**: 120+ lines of version history in SKILL.md (belongs in CHANGELOG.md)
6. **Skill count inconsistency**: Said "32+" in some places, 33 in others

#### Changes Applied (KEEP decisions)
| Change | Lines | Rationale |
|--------|-------|------------|
| Removed duplicate standards table | -17 | Identical information, stale version |
| Trimmed frontmatter description | -400 chars | 70% shorter, same information density |
| Moved version history to CHANGELOG | -100 | Single source of truth |
| Fixed skill count to 33+ | Consistency | All references now match |
| Updated to V3.16 | Versioning | Current version |

#### Metrics
- SKILL.md: 603 → ~420 lines (30% reduction)
- Frontmatter description: 600+ → ~200 chars (70% reduction)
- Zero functionality lost (simplicity criterion: equal capability, simpler file)

### Migration Guide
- **No breaking changes** - fully backward compatible
- All version history preserved in CHANGELOG.md
- SKILL.md is leaner and faster to load

## [3.15.0] - 2026-03-29

### Added - Autonomous Experiment Loop (from karpathy/autoresearch)

**MAJOR FEATURE**: Integrated autonomous experiment loop from Andrej Karpathy's autoresearch (58K+ stars)

#### Source
- [karpathy/autoresearch](https://github.com/karpathy/autoresearch) - Fully autonomous AI-driven research
- 58,226 stars, 8,074 forks, MIT License
- Core idea: AI agent runs unsupervised overnight, modifying code, running experiments, evaluating results

#### Core Philosophy: Human Programs the Process, AI Executes
- Human edits instructions (SKILL.md / program.md)
- AI modifies implementation code
- Infrastructure (tests, CI/CD, lint) is read-only ground truth

#### The Infinite Experiment Loop
```
1. READ    → Analyze current git state and codebase
2. MODIFY  → Implement experimental improvement
3. COMMIT  → Git commit with experiment description
4. TEST    → Run tests, capture output (NOT streamed)
5. EVALUATE → Parse results against acceptance criteria
6. DECIDE  → KEEP (improved) or DISCARD (worse/equal)
7. LOG     → Record to experiments.tsv
8. NEXT    → Advance to next experiment idea
```

#### Decision Rules
| Outcome | Action | Criteria |
|---------|--------|----------|
| KEEP | Advance branch | Tests pass + metric improved + complexity justified |
| DISCARD | git reset | Tests fail OR metric regressed OR unnecessary complexity |
| CRASH | Fix or skip | Timeout/OOM/NaN → log error → next idea |

#### Simplicity Criterion (from autoresearch)
- Small improvement + ugly complexity = NOT worth it
- Small improvement from **deleting code** = definitely keep
- Equal performance + simpler code = keep
- ~0 improvement + much simpler code = keep

#### NEVER STOP Protocol
- Do NOT pause to ask the human between experiments
- The human might be asleep
- If out of ideas: re-read code, combine approaches, try radical changes

#### Git-as-Experiment-Tracker
- Branch-per-session isolation (`autoresearch/session-N`)
- Branch advances only on improvements
- Failed experiments reverted via `git reset`
- Experiment log in `experiments.tsv` (NOT git-tracked)

#### Budget Constraints
```bash
TIME_BUDGET_PER_EXPERIMENT=300    # 5 min per experiment
MAX_EXPERIMENTS_PER_SESSION=100   # ~100 experiments overnight
MEMORY_BUDGET_MB=4096             # Max memory per experiment
```

#### New Sub-Skill: autonomous-loop
- Created `skills/autonomous-loop/SKILL.md`
- Infinite experiment loop with keep/discard cycles
- Git-as-experiment-tracker pattern
- Simplicity criterion and NEVER STOP protocol
- Budget constraints and failure handling
- Integration with Super-Skill Phase 8, 10, 12

### Changed
- Updated title to "Autonomous Development Orchestrator"
- Enhanced description with autoresearch integration
- Phase 8 now uses autonomous experiment loop
- Phase 10 (Ralph Loop) enhanced as autonomous loop instance
- Added autoresearch to 2026 AI-Assisted Engineering Standards table
- Core Skills table now includes `autonomous-loop`
- Total skills count: 32 → 33
- Settings.json env expanded with autonomous loop configuration
- Notification hook enhanced with experiment log review
- Stop hook enhanced with experiment log update and simplicity assessment

### Technical
- New sub-skill: `skills/autonomous-loop/SKILL.md`
- Updated `.claude/settings.json` with autonomous loop env vars
- SKILL.md updated with Autonomous Experiment Loop section
- Updated description and header to V3.15

### Research Sources
- [karpathy/autoresearch](https://github.com/karpathy/autoresearch) - 58K+ stars
- Three-file design: prepare.py (infrastructure), train.py (agent-modifiable), program.md (instructions)
- Key patterns: keep/discard loop, git-as-experiment-tracker, fixed budget single metric, simplicity criterion

### Migration Guide
- **No breaking changes** - fully backward compatible
- New `autonomous-loop` skill available as sub-skill
- Phase 8 automatically uses experiment loop when enabled
- Configure via environment variables as needed
- Set `AUTONOMOUS_LOOP_ENABLED=true` to enable

## [3.14.0] - 2026-03-26

### Added - Hooks-Based Auto-Execution System

**MAJOR FEATURE**: Automatic execution via Claude Code hooks configuration

#### Problem Solved
Super-Skill V3.13 had three critical issues:
1. Auto-update not running at startup
2. Not strictly executing all development steps
3. No automatic retrospective after task completion

#### Solution: Hooks Configuration

| Hook | Trigger | Action |
|------|---------|--------|
| **Notification** | Session start | Pre-Run Upgrade sequence |
| **Stop** | Session end | Post-Run Evolution sequence |
| **PostToolUse** | After tool execution | Logging and tracking |
| **SubagentStop** | Subagent completion | Agent activity logging |

#### New Files
- `.claude/settings.json` - Complete hooks configuration
- `scripts/phase-tracker.sh` - Phase tracking utility

#### Hooks Configuration
```json
{
  "hooks": {
    "Notification": {
      "handler": {
        "type": "prompt",
        "prompt": "Pre-Run Upgrade: 6-step sequence..."
      }
    },
    "Stop": {
      "handler": {
        "type": "prompt",
        "prompt": "Post-Run Evolution: 7-step sequence..."
      }
    },
    "PostToolUse": [...],
    "SubagentStop": {...}
  }
}
```

#### Automatic Execution Flow
```
NOTIFICATION HOOK (Session Start)
└→ Pre-Run Upgrade: Version Check → Upgrade → Best Practices → Sync

MAIN EXECUTION (14-Phase Workflow)
└→ Phase 0-12: Vision → ... → Deployment

STOP HOOK (Session End)
└→ Post-Run Evolution: Retrospective → Signal Extraction → Evolution
```

#### Environment Variables
```bash
SUPER_SKILL_AUTO_UPDATE=true
POST_RUN_EVOLUTION=true
PRE_RUN_UPGRADE=true
EVOLUTION_SIGNAL_THRESHOLD=12
```

### Changed
- Updated description with hooks-based auto-execution capability
- Enhanced startup sequence documentation with hooks integration
- Updated version to V3.14

### Technical
- New file: `.claude/settings.json` - Hooks configuration
- New file: `scripts/phase-tracker.sh` - Phase tracking utility
- SKILL.md updated with Hooks System section
- Full automatic workflow enforcement

### Migration Guide
- **No breaking changes** - fully backward compatible
- Hooks configuration in `.claude/settings.json` is automatically loaded
- Pre-run upgrade now executes via Notification hook at session start
- Post-run evolution now executes via Stop hook at session end
- All tool executions are logged for workflow tracking

## [3.13.0] - 2026-03-19

### Added - AI-Assisted Engineering Best Practices

**MAJOR FEATURE**: Comprehensive integration of industry-leading AI development patterns

#### Sources Integrated
| Source | Author | Focus |
|--------|--------|-------|
| [LLM Coding Workflow 2026](https://medium.com/@addyosmani/my-llm-coding-workflow-going-into-2026-52fe1681325e) | Addy Osmani | AI-assisted engineering |
| [Skill Authoring Best Practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | Anthropic | Skill creation |
| [AI Agent Frameworks 2026](https://openagents.org/blog/posts/2026-02-23-open-source-ai-agent-frameworks-compared) | OpenAgents | Framework comparison |

#### 10 Core Principles (Addy Osmani 2026)

1. **Specs Before Code** - "Waterfall in 15 minutes" planning pattern
2. **Iterative Chunks** - Manageable tasks, not whole codebase
3. **Context Packing** - Show relevant code, docs, constraints
4. **Model Selection** - Right tool for each task
5. **Human in Loop** - Verify, test, review everything
6. **Commit Often** - Version control as safety net
7. **Customize with Rules** - CLAUDE.md, style guides, examples
8. **Automation Force Multiplier** - CI/CD, linters, review bots
9. **Continuous Learning** - AI amplifies existing skills
10. **Accountable Engineer** - Human remains the director

#### Key Patterns Added

- **Waterfall-in-15-Minutes**: Rapid structured planning before coding
- **Context Packing Checklist**: High-level goals, examples, warnings, constraints
- **Never Commit Code You Can't Explain**: Understanding requirement
- **Progressive Disclosure**: Keep SKILL.md under 500 lines
- **Validation Loops**: Run validator → fix errors → repeat
- **Evaluation-Driven Development**: Create evaluations BEFORE documentation

### Changed
- Updated description with AI-assisted engineering patterns
- Added `references/best-practices-2026.md` for comprehensive patterns
- Updated `references/trending-standards.md` with Addy Osmani patterns
- Updated header to V3.13

### Technical
- New reference file: `references/best-practices-2026.md`
- Updated `references/trending-standards.md` with Section 0 for AI-Assisted Engineering
- SKILL.md updated with V3.13 capabilities

## [3.12.0] - 2026-03-14

### Added - Pre-Run Upgrade System

**MAJOR FEATURE**: Automated pre-session upgrade and best practices discovery

#### Pre-Run Upgrade Sequence (STEP -1)
Executes before every Super-Skill session:
1. **Version Check** - Check all sub-skills for available updates
2. **Sub-Skill Upgrade** - Upgrade outdated skills via `npx skills update`
3. **Best Practices Search** - Search GitHub trending for new patterns
4. **Pattern Integration** - Integrate discovered best practices
5. **Context Hub Sync** - Update Context Hub registry
6. **Evolution Sync** - Sync learnings from previous sessions

#### Best Practices Sources
- GitHub trending AI agent repositories
- LangChain/AutoGen/CrewAI patterns
- MCP Protocol latest standards
- Anthropic Skills best practices

#### Configuration
```bash
PRE_RUN_UPGRADE=true                    # Enable pre-run upgrade
PRE_RUN_BEST_PRACTICES_SEARCH=true      # Search for best practices
PRE_RUN_SEARCH_LIMIT=10                 # Max repos to search
```

#### New Sub-Skill: pre-run-upgrade
- Created `skills/pre-run-upgrade/SKILL.md`
- 6-step upgrade sequence
- Pre-run report generation
- Integration with startup sequence

### Added - Post-Run Evolution System

**MAJOR FEATURE**: Comprehensive post-project review and self-evolution

#### Post-Run Evolution Sequence (After Phase 12)
7-step evolution process after project completion:
1. **Project Retrospective** - Comprehensive project analysis
2. **Signal Extraction** - Defensive, opportunity, stagnation signals
3. **Quality Scoring** - 5-dimension quality analysis
4. **Evolution Decision** - Matrix-based evolution triggering
5. **Mutation Build & Apply** - Safe mutation with rollback
6. **Capsule Packaging** - Package successful patterns
7. **Cross-Session Learning Sync** - Persist learnings

#### Signal Types
| Type | Trigger | Priority |
|------|---------|----------|
| Defensive | Errors, failures, blockers | High |
| Opportunity | New patterns, optimizations | Medium |
| Stagnation | Repeated patterns, no improvement | Low |

#### Quality Dimensions
| Dimension | Weight | Criteria |
|-----------|--------|----------|
| Correctness | 40% | Does it work? Bug count |
| Reliability | 25% | Will it keep working? |
| Maintainability | 20% | Can others understand it? |
| Performance | 10% | Is it fast enough? |
| Elegance | 5% | Is it clean? |

#### Evolution Types
- **REPAIR**: Fix identified issues
- **OPTIMIZE**: Improve existing capabilities
- **INNOVATE**: Add new capabilities

#### Configuration
```bash
POST_RUN_EVOLUTION=true                  # Enable post-run evolution
POST_RUN_RETROSPECTIVE=true              # Enable retrospective
POST_RUN_AUTO_EVOLVE=true                # Auto-apply evolutions
EVOLUTION_SIGNAL_THRESHOLD=12            # Minimum score for auto-evolution
```

#### New Sub-Skill: post-run-evolution
- Created `skills/post-run-evolution/SKILL.md`
- 7-step evolution sequence
- Signal extraction and scoring
- Mutation safety system
- Capsule packaging
- Cross-session learning sync

### Changed
- Updated description with pre-run upgrade and post-run evolution
- Added `pre-run-upgrade` and `post-run-evolution` to Core Skills
- Startup sequence now includes STEP -1: Pre-Run Upgrade
- Phase 12 now includes post-run evolution workflow
- Total skills count: 30 → 32

### Technical
- New sub-skill: `skills/pre-run-upgrade/SKILL.md`
- New sub-skill: `skills/post-run-evolution/SKILL.md`
- SKILL.md updated with V3.12 capabilities
- Enhanced startup sequence documentation

### Migration Guide
- **No breaking changes** - fully backward compatible
- Both new skills available as sub-skills immediately
- Pre-run upgrade executes automatically before Phase 0
- Post-run evolution executes automatically after Phase 12
- Configure with environment variables as needed

## [3.11.0] - 2026-03-14

### Added - High-Agency Execution Methodology (from pua/tanweai)

**MAJOR FEATURE**: Integrated high-agency execution methodology from PUA skill

#### Three Iron Rules
1. **Exhaust All Options** - Forbidden from saying "I can't solve this"
2. **Act Before Asking** - Use tools first, questions must include diagnostic results
3. **Take Initiative** - Deliver results end-to-end, don't wait to be pushed

#### Pressure Escalation System
- **L1** (2nd failure) → Switch to fundamentally different approach
- **L2** (3rd failure) → WebSearch + read source code + external docs
- **L3** (4th failure) → Complete 7-point checklist
- **L4** (5th+ failure) → Desperation mode - all resources deployed

#### Five-Step Debugging Methodology
- **Smell** → Pattern recognition (similar issues?)
- **Elevate** → Scope expansion (right layer?)
- **Mirror** → Reproduction (minimal test case?)
- **Execute** → Systematic fix (one at a time)
- **Retrospective** → Learning (prevent recurrence)

#### Proactivity Matrix
| Score | Behavior |
|-------|----------|
| 3.25 | Passive - Waits for instructions |
| 3.5 | Reactive - Responds to issues |
| 3.75 | Proactive - Anticipates problems (target) |
| 4.0 | Super-Proactive - Prevents problems |

#### Benchmark Results (from research)
- +36% fix count
- +65% verification
- +50% tool calls
- +50% hidden issue discovery

#### New Sub-Skill: high-agency
- Created `skills/high-agency/SKILL.md`
- Phase 8 integration for development debugging
- Phase 9 integration for QA issue investigation
- Recovery Protocol and Quality Compass

### Added - Cognitive Modes (from gstack/Garry Tan/YC)

**MAJOR FEATURE**: Six cognitive modes for AI development from Y Combinator CEO

#### Mode Overview
| Mode | Trigger | Focus |
|------|---------|-------|
| **CEO** | `/plan-ceo-review` | 10-star product vision |
| **Eng Manager** | `/plan-eng-review` | Architecture, edge cases |
| **Paranoid Reviewer** | `/review` | Production bug hunting |
| **Release Engineer** | `/ship` | Deploy automation |
| **QA Engineer** | `/browse` | Browser automation (Playwright) |
| **Eng Manager (Retro)** | `/retro` | Retrospectives |

#### Mode Integration with Super-Skill Phases
- **CEO Mode** → Phase 0 (Vision), Phase 4 (Requirements)
- **Eng Manager Mode** → Phase 5 (Architecture), Phase 5b (Design)
- **Paranoid Reviewer Mode** → Phase 8 (Development), Phase 9 (QA)
- **Release Engineer Mode** → Phase 7 (Init), Phase 11 (Deployment)
- **QA Engineer Mode** → Phase 9 (QA)
- **Eng Manager Retro Mode** → Phase 12 (Evolution)

#### New Sub-Skill: cognitive-modes
- Created `skills/cognitive-modes/SKILL.md`
- Mode-specific prompts and checklists
- Phase integration mapping
- Mode combination patterns

### Changed
- Updated description with 6 cognitive modes and high-agency methodology
- Added `high-agency` and `cognitive-modes` to Core Skills
- Total skills count: 28 → 30
- Enhanced phase integration with cognitive mode recommendations

### Technical
- New sub-skill: `skills/high-agency/SKILL.md`
- New sub-skill: `skills/cognitive-modes/SKILL.md`
- SKILL.md updated with V3.11 capabilities

### Research Sources
- [pua (tanweai)](https://github.com/tanweai/pua) - High-agency AI methodology
- [gstack (Garry Tan)](https://github.com/garrytan/gstack) - 6 cognitive modes for AI development

### Migration Guide
- **No breaking changes** - fully backward compatible
- Both new skills available as sub-skills immediately
- High-agency methodology applies automatically in Phase 8/9
- Cognitive modes can be invoked via trigger commands

## [3.10.0] - 2026-03-14

### Added - Context Hub Integration (Andrew Ng)

**MAJOR FEATURE**: Integrated Context Hub for curated, versioned API documentation

#### Context Hub (chub) Integration
- **Search** curated API docs with `chub search <query>`
- **Get** versioned docs with `chub get <id> --lang <language>`
- **Annotate** docs with persistent local notes
- **Feedback** loop to improve documentation quality
- **Self-improving** annotation system across sessions

#### New Sub-Skill: get-api-docs
- Created `skills/get-api-docs/SKILL.md`
- Phase 3 integration for knowledge base building
- Phase 8 integration for quick development reference
- Annotation persistence for learning across sessions

### Added - Auto-Update Mechanism

**MAJOR FEATURE**: Super-Skill now auto-updates before each development session

#### Auto-Update Sequence
```
STEP 0: Auto-Update → Self-update Super-Skill and all dependent skills
STEP 1: Version Check → python scripts/auto_update.py
STEP 2: Evolver Check → python scripts/check_evolver.py
...
```

#### Update Capabilities
- Check Super-Skill version from GitHub
- Pull latest changes if update available
- Check all dependent skills for updates
- Update skills with: `npx skills update <skill-name>`
- Refresh Context Hub registry: `chub update`

#### New Environment Variables
```bash
SUPER_SKILL_AUTO_UPDATE=true       # Enable auto-update (default: true)
SUPER_SKILL_UPDATE_CHECK=true      # Check for updates (default: true)
SUPER_SKILL_SKILLS_UPDATE=true     # Update dependent skills (default: true)
CHUB_AUTO_UPDATE=true              # Update Context Hub registry (default: true)
```

### Changed
- Updated 2026 GitHub Trending Standards table to include Context Hub
- Added `get-api-docs` to Core Skills (Always Available)
- Total skills count: 27 → 28
- Updated startup sequence to include STEP 0: Auto-Update

### Technical
- New sub-skill: `skills/get-api-docs/SKILL.md`
- Context Hub CLI integration (`pip install chub`)
- Annotation persistence in `~/.chub/cache/`

### Research Sources
- [Context Hub](https://github.com/andrewyng/context-hub) - Andrew Ng's curated API documentation

### Migration Guide
- **No breaking changes** - fully backward compatible
- Install Context Hub CLI: `pip install chub`
- Auto-update is enabled by default
- Configure with environment variables as needed

## [3.9.0] - 2026-03-14

### Added - GitHub Trending Standards Integration

**MAJOR FEATURE**: Integrated best practices from top GitHub trending projects

#### AI Agent Framework Patterns
- **LangChain (122K★)** - Chain-based workflow patterns
- **LangGraph (24K+★)** - Graph-based orchestration with state persistence
- **AutoGen (52K+★)** - Multi-agent conversation patterns
- **CrewAI (30K+★)** - Role-based task delegation patterns

#### MCP Protocol 2026 Integration
- MCP Server configuration patterns
- Tool discovery and invocation patterns
- Resource access patterns
- 2026 MCP Roadmap alignment

#### Anthropic Skills Best Practices
- 15-30 minute skill build methodology
- Progressive disclosure patterns
- Hook integration patterns
- Metadata formatting standards

#### Production Deployment Patterns
- OpenTelemetry observability integration
- Health check endpoints (liveness/readiness)
- Metrics collection with Prometheus
- Distributed tracing with Jaeger

### Added
- `references/trending-standards.md` - Complete GitHub trending standards reference
- LangGraph graph-based phase orchestration patterns
- AutoGen multi-agent conversation patterns
- CrewAI role-based task delegation patterns
- MCP tool discovery and invocation code patterns
- Token budget management patterns
- Memory persistence with ChromaDB patterns
- OpenTelemetry integration patterns
- Health check endpoint patterns

### Changed
- Updated description with 2026 GitHub trending standards
- Enhanced multi-agent orchestration with production patterns
- Added MCP Protocol integration to core capabilities

### Technical
- New reference file: `references/trending-standards.md` (comprehensive 2026 standards)
- Integration matrix expanded with framework comparisons
- Code examples for LangGraph, AutoGen, CrewAI, MCP

### Research Sources
- [LangChain](https://github.com/langchain-ai/langchain) - 122K+ stars
- [AutoGen](https://github.com/microsoft/autogen) - 52K+ stars
- [LangGraph](https://github.com/langchain-ai/langgraph) - 24K+ stars
- [CrewAI](https://github.com/crewAIInc/crewAI) - 30K+ stars
- [MCP Protocol](https://github.com/modelcontextprotocol) - Official Anthropic
- [Anthropic Skills Guide](https://resources.anthropic.com/) - 33-page official guide

### Migration Guide
- **No breaking changes** - fully backward compatible
- All new patterns available in `references/trending-standards.md`
- Existing workflows continue unchanged
- Optional: Adopt new framework patterns as needed

## [3.8.1] - 2026-03-11

### Changed - skill-creator Best Practices Refactor

**MAJOR REFACTOR**: Optimized Super-Skill following skill-creator guidelines

#### SKILL.md Optimization
- **Reduced from ~70KB to ~12KB** (82% token reduction)
- Implemented **progressive disclosure** pattern
- Streamlined description for better triggering
- Moved detailed phase content to `references/phases.md`
- Moved skill integration details to `references/skills-matrix.md`
- Under 500 lines as recommended by skill-creator

#### Progressive Disclosure Structure
```
SKILL.md (core workflow)
├── references/phases.md (detailed phase specs)
├── references/skills-matrix.md (27+ skill mapping)
├── EVOLUTION.md (GEP Protocol)
└── skills/ (27 sub-skills)
```

#### Description Optimization
- Before: 600+ characters, exhaustive feature list
- After: ~200 characters, focused triggering keywords
- Better signal-to-noise ratio for skill selection

### Added
- `references/phases.md` - Complete 14-phase workflow reference
- `references/skills-matrix.md` - Full skills integration matrix

### Technical
- SKILL.md: 70KB → 12KB (82% reduction)
- Lines: 2000+ → ~400 (80% reduction)
- Token efficiency: Significant improvement for context loading
- Follows skill-creator best practices for skill design

### Migration Guide
- **No breaking changes** - fully backward compatible
- All functionality preserved in reference files
- Sub-skills unchanged
- Phase workflow identical

## [3.8.0] - 2026-03-03

### Added
- **GEP Protocol Integration from autogame-17/evolver**
  - Integrated GEP (Genome Evolution Protocol) from autogame-17/evolver
  - Signal extraction with de-duplication (signals.js)
  - Gene/Capsule selection with drift intensity (selector.js)
  - Mutation building with safety constraints (mutation.js)
  - Personality state evolution (personality.js)
  - Evolution archive (events.jsonl)
  - Strategy presets: balanced, innovate, harden, repair-only, early-stabilize, steady-state, auto

- **Enhanced darwin-evolution Skill (V2.0)**
  - Upgraded from V1.0 to V2.0 with full GEP Protocol implementation
  - 5 GEP Protocol Objects: Mutation, PersonalityState, EvolutionEvent, Gene, Capsule
  - Comprehensive signal detection system (defensive, opportunity, stagnation)
  - Population-dependent drift intensity for exploration
  - Safety mechanisms: constitutional constraints, blast radius control
  - Integration with Super-Skill Phase 12 evolution workflow

- **GEP Asset Files**
  - `assets/gep/genes.json` - Default gene definitions (5 genes)
  - `assets/gep/capsules.json` - Success capsule archive
  - `assets/gep/events.jsonl` - Append-only evolution event log

- **Evolution Support Modules**
  - `skills/darwin-evolution/signals.js` - Signal extraction and analysis
  - `skills/darwin-evolution/selector.js` - Gene/Capsule selection with drift
  - Lifecycle management, self-repair, skills monitor from evolver ops module

### Changed
- Updated main SKILL.md description with GEP Protocol self-evolution emphasis
- Enhanced EVOLUTION.md with full GEP Protocol documentation
- Updated description to reflect 27+ specialized skills (was 25+)

### Technical
- Enhanced integration with autogame-17/evolver (MIT License)
- Strategy presets configurable via EVOLVE_STRATEGY environment variable
- Blast radius policy: 60 files / 20000 lines hard cap
- Validation command safety with prefix whitelist

### Research Sources
- [autogame-17/evolver](https://github.com/autogame-17/evolver) - GEP Protocol implementation
- [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) - Self-evolution theory
- [EvoMap Network](https://evomap.ai) - Evolution ecosystem

### Migration Guide
- **No breaking changes** - fully backward compatible
- darwin-evolution V2.0 replaces V1.0 seamlessly
- GEP assets auto-initialized on first evolution run
- Existing evolution workflows continue to work

## [3.7.0] - 2026-03-02

### Added - Comprehensive Production-Grade Skills Expansion

This release adds 15 new specialized skills covering all aspects of production-grade development, from MCP integration to accessibility, security, and real-time communication.

#### Infrastructure & Integration Skills

- **MCP Integration Skill**
  - Model Context Protocol (MCP) integration patterns
  - Tool discovery and invocation via JSON-RPC 2.0
  - Transport modes: stdio, HTTP, SSE
  - OAuth authentication flows
  - Scope-based configuration (local, project, user)
  - Security best practices and input sanitization

- **CI/CD Automation Skill**
  - GitHub Actions workflow patterns
  - Modular reusable workflows
  - Smart triggering conditions
  - Performance optimization with caching
  - Matrix builds for cross-platform testing
  - OIDC authentication for cloud services
  - Blue-green and canary deployment strategies

- **Security Scanning Skill**
  - SAST (Static Application Security Testing)
  - SCA (Software Composition Analysis)
  - Secret scanning with GitLeaks/TruffleHog
  - OWASP Top 10 coverage
  - Container security with Trivy
  - AI-powered vulnerability analysis

#### Development & Quality Skills

- **Testing Automation Skill**
  - TDD (Test-Driven Development) workflow
  - Unit testing with Jest
  - Integration testing patterns
  - E2E testing with Playwright
  - Mutation testing with Stryker
  - Coverage analysis (80%+ target)

- **Code Transformation Skill**
  - TypeScript Compiler API patterns
  - Babel plugin development
  - jscodeshift codemods
  - AST-based refactoring
  - Automated migration scripts

- **Automated Documentation Skill**
  - AI-powered docstring generation
  - Python docstrings (Google, NumPy, Sphinx)
  - JavaScript/TypeScript JSDoc/TSDoc
  - OpenAPI/Swagger generation
  - README/CHANGELOG templates

#### Architecture & Patterns Skills

- **Data Patterns Skill**
  - SQL and NoSQL schema design
  - Prisma schema patterns
  - Repository pattern implementation
  - Unit of Work pattern
  - CQRS pattern
  - Migration strategies

- **API Patterns Skill**
  - REST API design principles
  - GraphQL schema patterns
  - Pagination (cursor/offset)
  - Filtering and sorting
  - Authentication (JWT/API Key)
  - Rate limiting

- **State Management Skill**
  - React Query for server state
  - Zustand for client state
  - React Context patterns
  - URL state synchronization
  - Form state with React Hook Form

#### Performance & Reliability Skills

- **Performance Optimization Skill**
  - Frontend: Bundle optimization, virtualization, image optimization
  - Backend: Caching, connection pooling, async operations
  - Database: Indexing, query optimization, N+1 prevention
  - Profiling and monitoring

- **Error Recovery Skill**
  - Retry strategies with exponential backoff
  - Circuit breaker pattern
  - Fallback chains
  - Bulkhead isolation
  - Error classification and self-healing

- **Context Management Skill**
  - Token budget management
  - Priority-based content retention
  - Intelligent compression
  - Memory persistence
  - Checkpoint and restore

#### Operations & Observability Skills

- **Monitoring & Observability Skill**
  - Structured logging (pino)
  - Metrics collection (Prometheus)
  - Distributed tracing (OpenTelemetry)
  - Health checks (liveness, readiness)
  - Alerting rules and runbooks

#### User Experience Skills

- **Accessibility (A11y) Skill**
  - WCAG 2.1 compliance patterns
  - Semantic HTML structure
  - ARIA patterns for custom components
  - Keyboard navigation
  - Screen reader support
  - Automated a11y testing

- **Internationalization (i18n) Skill**
  - i18next integration
  - Translation file management
  - Pluralization patterns
  - Date/number/currency formatting (Intl API)
  - RTL support with CSS logical properties

#### Specialized Feature Skills

- **Real-Time WebSockets Skill**
  - Socket.io server/client patterns
  - Server-Sent Events (SSE)
  - Connection management
  - Real-time data synchronization
  - Optimistic updates and conflict resolution

- **Search & Indexing Skill**
  - Elasticsearch integration
  - Vector search with pgvector
  - Meilisearch/Typesense patterns
  - Faceted search
  - Autocomplete implementation
  - Hybrid search (BM25 + vectors)

- **Prompt Engineering Skill**
  - Zero-shot and few-shot patterns
  - Chain-of-Thought (CoT)
  - Self-Consistency
  - Least-to-Most decomposition
  - Structured output prompts
  - Iterative optimization

### Changed
- Updated title to "Comprehensive AI-Native Development Orchestrator"
- Enhanced description with 24 core capabilities
- All 21 sub-skills now integrated with phase-specific workflows

### Technical
- Added 15 new skill files in skills/ directory
- All skills follow consistent SKILL.md format
- Integrated with phase-specific action mappings

### Research Sources
- [Anthropic MCP Documentation](https://docs.anthropic.com/claude-code/mcp)
- [GitHub Actions Best Practices](https://docs.github.com/actions)
- [OWASP Security Guidelines](https://owasp.org/)
- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/)
- [OpenTelemetry](https://opentelemetry.io/)
- [i18next](https://www.i18next.com/)
- [Socket.io](https://socket.io/)
- [Elasticsearch](https://www.elastic.co/)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)

### Migration Guide
- **No breaking changes** - fully backward compatible
- All new skills available as sub-skills immediately
- Phase integration automatic for relevant phases
- Manual skill invocation available via skill system

## [3.6.0] - 2026-03-02

### Added
- **Multi-Agent Orchestration Skill**
  - New `multi-agent-orchestration` sub-skill
  - Combines LangGraph (graph-based workflows), AutoGen (conversation-driven), and CrewAI (role-based) patterns
  - Support for DAG workflows with checkpointing
  - Conversation-driven multi-agent collaboration
  - Role-based team coordination (Crew-Role-Task paradigm)
  - Parallel agent execution for independent tasks
  - Integrated into all development phases (Phase 8 for development crews)

- **Advanced Reasoning Skill**
  - New `advanced-reasoning` sub-skill
  - Chain-of-Thought (CoT) - Linear step-by-step reasoning
  - Tree-of-Thought (ToT) - Branching exploration with backtracking
  - Graph-of-Thought (GoT) - Arbitrary graph structure for complex problems
  - Self-consistency with multiple reasoning paths
  - Automatic pattern selection based on problem complexity
  - Phase-specific reasoning pattern recommendations

- **Darwin Evolution Skill**
  - New `darwin-evolution` sub-skill inspired by Darwin Gödel Machine
  - Iterative self-modification and improvement
  - Benchmark-driven optimization (SWE-bench, Polyglot, HumanEval)
  - Archive-based evolution with diverse mutation exploration
  - Constitutional constraints for safe evolution
  - Sandbox execution for mutation testing
  - Rollback capability for failed mutations

- **Enhanced Core Capabilities**
  - 13th core capability: Multi-agent orchestration
  - 14th core capability: Advanced reasoning patterns
  - 15th core capability: Darwin Gödel Machine self-evolution

- **GitHub Best Practices Integration**
  - LangGraph patterns for production-grade workflow orchestration
  - AutoGen patterns for conversation-driven collaboration
  - CrewAI patterns for role-based team coordination
  - CoT/ToT/GoT reasoning from dair-ai/Prompt-Engineering-Guide
  - Darwin Gödel Machine self-evolution from arXiv:2505.22954

### Changed
- Updated title to "Multi-Agent & Advanced Reasoning Orchestrator"
- Enhanced description with 13 core capabilities
- Skill Integration Matrix expanded with new skills for all phases
- Cross-Cutting skills now include multi-agent-orchestration, advanced-reasoning, and darwin-evolution

### Technical
- Added `skills/multi-agent-orchestration/SKILL.md` - Multi-agent coordination
- Added `skills/advanced-reasoning/SKILL.md` - CoT/ToT/GoT reasoning patterns
- Added `skills/darwin-evolution/SKILL.md` - Self-evolution engine
- SKILL.md description enhanced with 13 core capabilities

### Research Sources
- [LangGraph](https://github.com/langchain-ai/langgraph) - Graph-based agent orchestration
- [AutoGen](https://github.com/microsoft/autogen) - Multi-agent conversation framework
- [CrewAI](https://github.com/crewAIInc/crewAI) - Role-based agent teams
- [Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide)
- [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954)

### Migration Guide
- **No breaking changes** - fully backward compatible
- All three new skills included as sub-skills
- Automatically available in relevant phases
- Advanced reasoning can be triggered manually for complex decisions

## [3.5.0] - 2026-03-01

### Added
- **Auto Git Create Skill Integration**
  - New `auto-git-create` sub-skill from sagar-datta/auto-git-create
  - Automated GitHub repository creation from terminal
  - Shell function implementation for Bash/Zsh
  - PowerShell variant for Windows users
  - GitHub CLI and API integration
  - Integrated into Phase 7 (Project Initialization)
  - Integrated into Phase 11 (Deployment)

- **Repository Automation Features**
  - Create directory and navigate into it
  - Prompt for repository description
  - Create GitHub repository via API
  - Generate README.md, .gitignore, LICENSE files
  - Initialize git, commit, add remote, and push
  - Open VS Code (optional)
  - Support for public/private repository visibility
  - Project template support (React, Next.js, etc.)

- **Enhanced Skill Integration Matrix**
  - Phase 7 now includes auto-git-create for repository setup
  - Phase 11 now includes auto-git-create for deployment workflow

### Changed
- Updated title to "Git Automation-Enabled Development Orchestrator"
- Enhanced description with automated git workflow capabilities
- Added 10th core capability: Automated GitHub repository creation
- Skill integration matrix expanded with git automation skills

### Technical
- Added `skills/auto-git-create/SKILL.md` - Repository automation skill
- SKILL.md description enhanced with 10 core capabilities
- Source: https://github.com/sagar-datta/auto-git-create

### Migration Guide
- **No breaking changes** - fully backward compatible
- auto-git-create included as a sub-skill
- Requires GitHub CLI (`gh`) or personal access token
- Automatically available in Phase 7/11

## [3.4.0] - 2026-03-01

### Added
- **Brainstorming Skill Integration**
  - New `brainstorming` sub-skill from Obra Superpowers
  - 6-step systematic exploration process
  - "One question at a time" methodology
  - YAGNI principle enforcement
  - Design Decision Record (DDR) generation
  - Integrated into Phase 0 (Visionary Elevation) and Phase 4 (Requirements)
  - Design exploration support in Phase 5-5b (Architecture & Design)

- **Systematic Debugging Skill Integration**
  - New `systematic-debugging` sub-skill from Obra Superpowers
  - Four-phase debugging methodology:
    1. Root Cause Investigation
    2. Pattern Analysis
    3. Hypothesis and Testing
    4. Implementation
  - "NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST" principle
  - Integrated into Phase 8 (Autonomous Development) and Phase 9 (QA)
  - Debugging anti-patterns prevention
  - Comprehensive debugging checklists

- **Enhanced Skill Integration Matrix**
  - Phase 0 now includes brainstorming for design exploration
  - Phase 4 now includes brainstorming for requirement clarification
  - Phase 5-5b now includes brainstorming for architecture decisions
  - Phase 8 now includes systematic-debugging for bug resolution
  - Phase 9 now includes systematic-debugging for QA bug investigation

### Changed
- Updated title to "Brainstorming & Debugging-Enabled Development Orchestrator"
- Enhanced description with brainstorming and debugging capabilities
- Skill integration matrix expanded with new skills
- Startup sequence now includes brainstorming and debugging skills check

### Technical
- Added `skills/brainstorming/SKILL.md` - 6-step brainstorming process
- Added `skills/systematic-debugging/SKILL.md` - 4-phase debugging methodology
- SKILL.md description enhanced with 9 core capabilities
- Source: https://github.com/obra/superpowers

### Migration Guide
- **No breaking changes** - fully backward compatible
- Both skills are included as sub-skills
- Brainstorming automatically available in Phase 0/4/5
- Systematic debugging automatically available in Phase 8/9

## [3.3.0] - 2026-03-01

### Added
- **Skills Discovery Integration (Phase 2b)**
  - New Phase 2b: Skills Discovery for automatic capability extension
  - Integration with Vercel Labs find-skills skill
  - Search and install skills from open agent skills ecosystem
  - Auto-install high-relevance skills (≥80% score)
  - Dynamic capability extension during project planning

- **find-skills Sub-Skill**
  - `skills/find-skills/SKILL.md` - Standalone find-skills skill
  - Automated skills ecosystem search
  - Skills evaluation and scoring framework
  - Auto-installation with `npx skills add`
  - Integration with Super-Skill Phase 2b workflow

- **Enhanced Workflow**
  - 12-Phase → 14-Phase Autonomous Workflow
  - Phase 2b triggers after GitHub Discovery finds no suitable project
  - SKILLS_DISCOVERY_REPORT.md generation
  - Gap analysis for missing capabilities

### Changed
- Updated title to "Skills-Discovery-Enabled Development Orchestrator"
- Enhanced description with skills discovery capabilities
- Core principle now includes Phase 2b (Skills Discovery)
- Startup sequence includes find-skills version check
- Skill integration matrix updated with find-skills

### Technical
- SKILL.md size: 68KB (enhanced with Phase 2b)
- Package includes find-skills sub-skill
- Compatible with Skills CLI (`npx skills`)
- Source: https://github.com/vercel-labs/skills/tree/main/skills/find-skills

### Migration Guide
- **No breaking changes** - fully backward compatible
- find-skills is included as a sub-skill
- Phase 2b automatically triggers when needed
- Install Skills CLI: `npm install -g @vercel-labs/skills-cli`

## [3.2.0] - 2026-02-24

### Added
- **Claude-Mem Persistent Memory Integration**
  - Cross-session memory retention (no more "goldfish memory")
  - 90% token savings through intelligent context compression
  - SQLite + ChromaDB hybrid storage (semantic + keyword search)
  - Automatic memory capture across all 13 phases
  - Smart context injection at session startup
  - Web interface at http://localhost:37777

- **Enhanced Startup Sequence**
  - STEP 3: Start Claude-Mem Worker (auto-start)
  - STEP 4: Retrieve Relevant Memories (automatic)
  - STEP 5: Inject Context into Session (automatic)
  - Historical decisions and patterns available from start

- **Memory Integration Scripts**
  - `setup_claude_mem.py` - Installation and verification
  - `CLAUDE_MEM.md` - Comprehensive integration documentation (20KB)

- **Memory Types Supported**
  - Conversation Memory (requirements, decisions)
  - Code Memory (patterns, solutions, debugging)
  - Project Memory (structure, dependencies, deployment)
  - Evolution Memory (lessons, patterns, improvements)

### Changed
- Updated title to "Memory-Preserving Development Orchestrator"
- Enhanced description with persistent memory capabilities
- All 13 phases now capture memories automatically
- Startup sequence expanded from 4 to 7 steps

### Performance
- Token Savings: Up to 90% (95% in Endless Mode)
- Session Length: Extended by ~20x
- Storage: 100-500 MB per year (local only)
- Privacy: 100% local, no cloud sync

### Migration Guide
- **No breaking changes** - fully backward compatible
- Install Claude-Mem:
  ```bash
  cd C:\Users\91216\.claude\skills
  git clone https://github.com/thedotmack/claude-mem.git
  cd claude-mem && npm install && npm run build
  npm run worker:start
  ```
- Verify integration: `python scripts/setup_claude_mem.py verify`

## [3.1.0] - 2026-02-22

### Added
- **Deep Capability-Evolver Integration**
  - Phase 12 enhanced with two-step evolution workflow
  - Automatic evolution trigger after project completion
  - GEP (Genome Evolution Protocol) support
  - Evolution safety mechanisms (backup, rollback, validation)

- **Evolution Configuration Files**
  - `.env.super-skill` - Super-Skill specific evolution config
  - `check_evolver.py` - Evolver installation verification
  - `trigger_evolution.py` - Automatic evolution trigger
  - `EVOLUTION.md` - Comprehensive evolution documentation

- **Enhanced Startup Sequence**
  - STEP 2: Verify Capability-Evolver installation
  - Automatic evolver health check
  - Configuration validation

- **Evolution Workflow**
  - Post-project automatic analysis
  - Signal detection (memory_missing, pattern_gap, etc.)
  - Automatic improvements and updates
  - Version tracking and rollback capability

- **GEP Protocol Objects**
  - Mutation: Genetic modifications to skill behavior
  - PersonalityState: Adaptive/Conservative/Experimental
  - EvolutionEvent: Optimization types and priorities
  - Gene: Atomic evolution units (workflow, decision, quality, knowledge)
  - Capsule: Packaged evolution with backup and version control

### Changed
- Updated title to "Self-Evolving Development Orchestrator"
- Enhanced description with evolution capabilities
- Phase 12 gate checks now include evolution validation
- Skill integration matrix updated with capability-evolver

### Technical
- SKILL.md size: 51KB (enhanced with evolution workflow)
- EVOLUTION.md: 11KB (comprehensive evolution guide)
- Package size: 42KB (includes evolution scripts and docs)
- Evolution triggers: 4 types (project complete, learning event, user feedback, periodic)
- Safety mechanisms: Backup before evolution, critical path protection, rollback capability

### Migration Guide
- **No breaking changes** - fully backward compatible
- Install capability-evolver if not present
- Review EVOLUTION.md for new capabilities
- Evolution triggers automatically after Phase 12

## [3.0.0] - 2026-02-22

### Added
- **Phase 0: AI Native Visionary Requirement Elevation**
  - 7-step visionary process for requirement elevation
  - Two-dimensional solution output (AI-Enhanced vs AI-Native)
  - Five-dimensional assessment framework
  - Extreme constraint breakthrough (4 types)
  - Anti-consensus design methodology
  - AI Native Requirements specification

- **Capability-Evolver Integration**
  - Integrated capability-evolver skill for self-improvement
  - MEMORY.md for knowledge persistence
  - Evolution tracking and rollback capability

- **Enhanced Documentation**
  - README_V3.md with comprehensive usage guide
  - MAD_DOG_MODE.md for evolver configuration
  - CHANGELOG.md for version tracking

- **Auto-Update System**
  - Startup version checking for all nested skills
  - Automatic download and installation of updates
  - Version change logging

- **Version Control & Snapshots**
  - Snapshot creation before each phase
  - Version comparison tools
  - One-click rollback capability

### Changed
- Renamed from "8-phase workflow" to "13-phase workflow"
- Updated core philosophy from "Think First, Code Later" to "AI-Native Visionary Driven"
- Enhanced description with AI-native focus
- Improved phase transition logic

### Fixed
- Phase numbering and transitions
- Integration with ai-native-vision skill
- Documentation clarity and completeness

### Technical
- SKILL.md size: 28KB (comprehensive guidance)
- Package size: 27.5 KB
- Dependencies: 10+ integrated skills
- Compatible with Claude Code latest version

## [2.0.0] - 2026-02-12

### Added
- **12-Phase Autonomous Workflow**
  - Phase 1: Feasibility Check (CC-FPS) - Highest Priority
  - Phase 2: GitHub Discovery - Second Priority
  - Phase 3: Knowledge Base - Third Priority
  - Phase 4: Requirements Engineering
  - Phase 5-5b: Architecture & Design
  - Phase 6: WBS (Work Breakdown Structure)
  - Phase 7: Project Initialization
  - Phase 8: Autonomous Development - Zero User Interaction
  - Phase 9: QA (Quality Assurance)
  - Phase 10: Ralph Loop Optimization - 10 Iterations
  - Phase 11: Deployment
  - Phase 12: Project Summary

- **Three Interaction Points Model**
  - Initial requirement input
  - Requirement confirmation (Phase 4)
  - Complete development plan confirmation

- **GitHub Discovery Integration**
  - Automated search for existing open-source solutions
  - Clone and adapt strategy
  - Decision matrix for build vs. buy

- **Auto-Update & Version Control**
  - Automatic skill version checking
  - Snapshot creation and rollback
  - Version metadata tracking

- **Self-Evolution Capability**
  - Integration with self-evolving-skill
  - Pattern learning from projects
  - Continuous workflow optimization

- **Helper Scripts**
  - auto_update.py - Version management
  - init_project.py - Project initialization
  - package_skill.py - Skill packaging

### Changed
- Complete rewrite from V1.0
- New description: "AI-Native 13-phase development orchestrator"
- Enhanced integration with specialized skills
- Improved autonomous execution model

### Technical
- Package size: 23.4 KB
- 10 integrated skills
- Full TDD workflow support
- Production-grade delivery

## [1.0.0] - 2026-02-12

### Added
- **Initial Release**
  - 8-phase development workflow
  - Basic project structure
  - Template documentation
  - Manual execution model

### Features
- Phase 0-7: Basic development phases
- Manual progress tracking
- Basic documentation templates

### Technical
- SKILL.md: ~8KB
- Package size: ~15 KB
- Minimal dependencies

---

## Version Naming Convention

- **Major (X.0.0)**: Breaking changes, new features, paradigm shifts
- **Minor (x.X.0)**: New features, enhancements, backward compatible
- **Patch (x.x.X)**: Bug fixes, documentation, small improvements

---

## Migration Guide

### From V2.0 to V3.0

**Breaking Changes**: None - backward compatible

**New Features**:
- Add Phase 0 before starting any project
- Use AI-native vision framework for requirement analysis
- Evaluate solutions using 5-dimensional framework

**Recommended Actions**:
1. Update auto_update.py to include capability-evolver
2. Review Phase 0 documentation
3. Run capability-evolver in mad-dog mode for continuous improvement
4. Create MEMORY.md for each project

### From V1.0 to V2.0

**Breaking Changes**: Phase numbering changed

**New Features**:
- Phase 1-3 renumbered (was 0-2)
- New Phase 1: Feasibility Check
- New Phase 2: GitHub Discovery
- Autonomous execution after Phase 4

**Migration**: Use new phase numbers, same core philosophy

---

## Future Roadmap

### V3.1 (Planned)
- Enhanced Phase 0 with more breakthrough patterns
- Multi-project support
- Real-time metrics dashboard

### V4.0 (Exploring)
- Multi-user collaboration workflows
- Automated cloud deployment
- Advanced analytics and reporting

---

## Contributors

- **Claude Code & User** - Core development and evolution
- **capability-evolver** - Self-improvement engine

---

## License

MIT License - See LICENSE file for details

---

## Archive

### [Unreleased]
- No changes yet
