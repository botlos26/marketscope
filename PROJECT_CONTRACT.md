# PROJECT_CONTRACT.md — MarketScope

> Derived from Master Contract Template v1.0. Governs all AI-assisted and human engineering work on MarketScope.

---

## 1. Roles

| Role | Responsibility |
|------|---------------|
| **Founder / PM** | Moso — owns scope, priorities, product decisions. Final say on RFCs. |
| **Engineer (AI or human)** | Implements features per this contract. Raises blockers, doesn't invent scope. |
| **Reviewer** | Validates PRs meet quality gates before merge. |

---

## 2. Source of Truth

- `PROJECT_CONTRACT.md` — this file
- `PRD.md` — product requirements, MVP scope, non-goals
- `TASKS.md` — milestone breakdown, acceptance criteria, status

---

## 3. Universal Non-Negotiables

1. No hallucinated APIs.
2. No speculative code.
3. No scope creep disguised as best practice.
4. Every PR must run end-to-end.
5. All UI screens need empty / loading / error / success states.
6. Tests where logic lives.

---

## 4. Project-Specific Rules

### Platform & Stack
- **Platform:** Web (SPA + API)
- **Language/Framework:** React + TypeScript + Vite + TailwindCSS / Python FastAPI
- **Persistence:** In-memory / no DB in V1
- **Auth:** None in V1
- **External APIs:** Polymarket Gamma API (no auth), Kalshi REST API (no auth for public data), NWS Weather API (no auth)

### Core Constraints
- No database in V1 — all data fetched live or cached in memory
- No user accounts in V1
- Backend must be the sole API integration layer — frontend only talks to `/api/*`

### Explicitly Out of Scope (V1)
- User auth / accounts
- Portfolio tracking
- Alerts / notifications
- Paid data sources
- Historical data storage

---

## 5. RFC Process

Any new external APIs, schema changes, or scope expansions require an RFC before work begins.

---

## 6. Definition of Done

- [ ] Runs end-to-end on browser / local server
- [ ] UI states handled (empty / loading / error / success)
- [ ] No compiler errors
- [ ] TASKS.md updated

---

## 7. PR Quality Gates

Every PR must include: TASKS.md items, what changed, how to test, known limitations, and contract checkboxes.

---

**Version:** `1.0`
**Last updated:** `2026-03-02`
**Project:** MarketScope
