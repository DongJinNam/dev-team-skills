# Changelog

All notable changes to this project are documented here. Dates are the
merge dates (UTC) of each pull request, taken from the GitHub PR list;
titles are the PR titles verbatim. The current packaged version is
1.3.0 (`plugin.json`).

## [Unreleased]

### Changed
- Package version is now 1.3.0 in `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` (top level and `plugins[0]`) and `.codex-plugin/plugin.json`; `.claude-plugin/plugin.json` also carries `displayName` so the Claude plugin directory listing shows the same name as the Codex plugin.
- The README demo caption no longer states a skill count that disagrees with `skills/catalog.json`; a note records that the recorded discovery line is native Codex `skills/list` at the 2026-11-15 commit.

### Fixed
- Release promotion now rewrites the CHANGELOG preamble's "current packaged version" sentence to the new version, so it no longer lags one release behind.
- `scripts/release.py` docstring now matches `bump_manifests`: the marketplace version is bumped for every entry in `plugins`, not just `plugins[0]`.
- CHANGELOG `[1.2.0]` entry states the tag and GitHub Release were published when the change merged.
- The security-packet workflow runs only for same-repository pull requests; fork PRs no longer trigger the `pull-requests: write` job.
- `scripts/capture_plan.py` and `scripts/security_packet.py` reject `--base`/`--head` values that are not hex commit SHAs (4-40 chars).
- The capture runbook now states who records per-model call counts (the renewal Lead), in what format (one table row per model), and when (per batch, totalled at the end).
- Skill frontmatter now carries the SkillEvaluator schema author, version, and tags for `engineering-squad`, `ponytail`, and `using-dev-team-skills`.
- Author email is omitted from both English (`SKILL.md`) and Korean (`SKILL_ko.md`) skill frontmatter (author name only) to avoid personal email (PII) exposure in public files.
- Removed legacy top-level `version` fields (retaining `metadata.version` as the single version source per the agentskills.io spec) and added `metadata.tags` to the remaining six skills (`brainstorming`, `code-review`, `harness-engineering`, `humanizer`, `humanizer-kr`, `i-have-adhd`).
- Separated Korean skill and reference translations into `docs/i18n/ko/skills/` and promoted canonical English references inside `skills/`, passing NVIDIA SkillEvaluator v1.0.1 Tier 2 deduplication (`similarity-check` and `context-optimization-check`) across all nine skills with 0 duplicates.
- Extended `scripts/verify-harness.py` to validate `docs/i18n/ko/skills/*/SKILL_ko.md` and reject top-level `version` fields or email addresses in `metadata.author`.
- Upgraded the remaining four Grade B skills (`engineering-squad` 98.5/A, `using-dev-team-skills` 97.5/A, `ponytail` 97.5/A, `humanizer-kr` 97.5/A) so all nine skills achieve NVIDIA SkillEvaluator v1.0.1 Tier 1 Grade A (90.8–98.5/100) while preserving 9/9 Tier 2 PASS.

## [1.2.0] - 2026-11-15

- Governance files: `CONTRIBUTING.md`, `SECURITY.md`,
  `CODE_OF_CONDUCT.md`, this changelog, and issue templates for bugs,
  skill proposals, and adoption reports
  (`.github/ISSUE_TEMPLATE/bug.yml`,
  `.github/ISSUE_TEMPLATE/skill-proposal.yml`,
  `.github/ISSUE_TEMPLATE/adoption.yml`).
- No code or policy change. The v1.2.0 tag and GitHub Release were
  published when this change merged.

### Added
- Entry layer: `using-dev-team-skills` skill, `/squad` `/review` `/verify` `/ship` commands, SessionStart bootstrap hook and Stop verify-harness gate (Claude Code only)
- English-first SKILL.md with `SKILL_ko.md` (P0-3), `scripts/adapt.py` single-source mirror generation
- Real `assets/demo.gif` (measured verification run) and `docs/benchmark.md` reproduction guide
- Release automation: `.changelog/` fragments, aggregate and release workflows

## 2026-11-13

- #34 (2026-11-13) — docs: Pro/Plus subagent improvements P3·P5·P6·P7 (runbook + model routing)

## 2026-11-14

- #36 (2026-11-14) — docs(promotion): register codex-security diff-scan as observe
- #35 (2026-11-14) — docs(runbook): Pro/Plus P1, P2, P4 rules

## 2026-11-12

- #33 (2026-11-12) — feat(automation): capture renewal runbook and plan generator (Phase 2)

## 2026-11-11

- #32 (2026-11-11) — feat(automation): security packet draft at observe stage (Phase 1)
- #31 (2026-11-11) — feat(engineering-squad): add model routing contract
- #30 (2026-11-11) — feat(engineering-squad): add work minutes contract

## 2026-11-10

- #29 (2026-11-10) — docs: record adoption decisions for reposted Korean posts (2026-11-09)

## 2026-11-08

- #28 (2026-11-08) — docs: add Mandate header to PR templates and automation promotion procedure (Phase 1 B1+B3)
- #27 (2026-11-08) — feat: dry-run mirror drift check MIR-001 and refresh stale mirror (Phase 1 C2)
- #26 (2026-11-08) — feat: derive skill catalog and add coded harness invariants (Phase 1 A1)
- #25 (2026-11-08) — docs: record adoption decisions from three open-source analyses (Phase 0)
- #24 (2026-11-08) — feat: run AI review bot on every merge
- #23 (2026-11-08) — fix: route AI review bot to a free OpenAI-compatible provider (GitHub Models retired)
- #22 (2026-11-08) — docs: propose operating model for AI agent as independent security reviewer
- #21 (2026-11-08) — fix: Codex 스킬 적용 수정 및 실측 기반 워크플로 개선
- #20 (2026-11-08) — feat: support antigravity discovery, cursor experimental rules, comparative benchmarks, and adaptive kickoff

## 2026-11-06

- #19 (2026-11-06) — fix: Windows 평가 인코딩과 AI 리뷰 증거 표기 수정
- #18 (2026-11-06) — refactor: 6개 책임 역할로 통합하고 외부 스킬 활용 증거 강화

## 2026-11-04

- #17 (2026-11-04) — feat: 품질 유지 조건을 포함한 토큰 사용량 비교 검증기 추가

## 2026-11-03

- #16 (2026-11-03) — feat: 역할을 Tier로 구분하고 다수결을 책임자 결정으로 전환

## 2026-11-02

- #15 (2026-11-02) — feat: Superpowers와 단계별 담당·승인 자료 재사용 계약 추가
- #14 (2026-11-02) — feat: 에이전트 판단·보고 6개 회귀시험과 독립 검토 기록 추가
- #13 (2026-11-02) — fix: Bash·PowerShell 패키지 검증 통일 및 공통 회귀시험 추가

## 2026-11-01

- #12 (2026-11-01) — 보고서 요약에 무엇을·어떻게·왜 3문장과 시나리오별 판정 규칙 추가

## 2026-10-31

- #11 (2026-10-31) — feat: 최종 답변을 쉬운 말로 풀어주는 Humanizer Editor 역할 추가
- #10 (2026-10-31) — feat: 프로젝트 시작 전 기대효과·중단 조건 필수 질문
- #9 (2026-10-31) — docs: Threads 리포스트 기반 역할별 스킬 레퍼런스 추가
- #8 (2026-10-31) — feat: 테스트 엔지니어 역할과 기능별 검증 검토 추가
- #7 (2026-10-31) — feat: 창의적인 신입 역할과 전 역할 다수결 의사결정 추가
- #6 (2026-10-31) — feat: 보안·컴플라이언스 검토 역할과 PR 머지 기준 추가
- #5 (2026-10-31) — feat: 마케팅·재무 역할과 협업 비용 통제 추가

## 2026-10-30

- #4 (2026-10-30) — feat: Add plain English translations (*_en.md), default English README, and Humanizer skill
- #3 (2026-10-30) — feat: 3대 플랫폼(Claude Code, Codex, Antigravity) 마켓플레이스 연동 및 README 가이드 개정
- #2 (2026-10-30) — feat: Add Product Planner & AI Agent Engineer roles, harness engineering, and marketplace packaging
- #1 (2026-10-30) — feat: Add cross-platform skills (code-review, ponytail, humanizer-kr, i-have-adhd), QA/SRE roles, and KakaoPay PR template
