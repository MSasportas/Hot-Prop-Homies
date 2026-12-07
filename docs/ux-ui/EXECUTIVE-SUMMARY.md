# UX/UI Audit — Executive Summary

**Hot Prop Homies · December 2026 · UX Expert**

---

## View the Mockups

Open each file in a browser to see the full visual for each direction:

| Direction | File | Score | Risk | Time |
|---|---|---|---|---|
| **A — Refined Evolution** | [concepts/direction-a.html](concepts/direction-a.html) | 7.8 | Low | 1–2 wks |
| **B — Game Day Feed** | [concepts/direction-b.html](concepts/direction-b.html) | 8.6 | High | 3–4 wks |
| **C — Premium Analytics ★** | [concepts/direction-c.html](concepts/direction-c.html) | **8.9** | Low–Med | **2–3 wks** |

★ Recommended direction

---

## Baseline Score: 6.3 / 10

The app works. It delivers picks to Matt. The fundamental structure — dark theme, Orbitron headings, pick tiles, side rail — is sound. But it's leaving 2–3 points of usability score on the table, most of it on the phone.

---

## Baseline Scorecard

| Dimension | Score | Key Issue |
|---|---|---|
| Visual Coherence | 7.0 | Good; mascot and over-bright status colors drag it down |
| **Mobile Phone UX** | **5.5** | 214px of fixed chrome = 26.4% of the screen consumed before content |
| Information Architecture | 6.0 | 7 tabs, icons only, no labels; Picks + Live are conceptually one thing |
| **Data Density / Signal** | **7.5** | Good base, but chart + book comparison require a tap to see |
| Component Consistency | 6.0 | Rail tabs unlabeled; empty state has no guidance |
| Interaction Design | 6.0 | Bet slip discovery requires 2+ taps; expand-in-place works but buries data |
| Desktop Adaptation | 4.0 | 375px content centered in a 1440px screen; no two-panel layout |
| Accessibility | 6.0 | Touch targets meet 44px minimum, but no ARIA labels on icons |
| **Weighted** | **6.3** | — |

---

## Top 5 Critical Findings

| # | Finding | Severity | Current Impact |
|---|---|---|---|
| HPH-001 | **Mascot hero wastes 100px** above the fold on every load | Critical | Matt sees pick list 100px lower than necessary on every visit |
| HPH-004 | **7 nav tabs with no text labels** — icon-only navigation requires guessing | Critical | New users cannot navigate; Lab and HQ are for the team, not Matt |
| HPH-024 | **Desktop layout: 375px content in a 1440px viewport** | Critical | On desktop, 2/3 of the screen is empty. All content is in a narrow center column. |
| HPH-012 | **Charts require a tap to see** — the most important signal is hidden | High | Matt must tap each pick to see if the last-10 trend supports the bet |
| HPH-003 | **Bet slip discovery: 2+ taps from intent to Hard Rock** | High | The pick-to-bet path requires: tap pick → tap "open slip" → tap HR button |

---

## Three Design Directions

| | Direction A | Direction B | Direction C |
|---|---|---|---|
| **Name** | Refined Evolution | Game Day Feed | Premium Analytics |
| **Core idea** | Fix issues, keep structure | Unified feed, bottom nav | Data-first cards, polished rail |
| **Score** | 7.8 | 8.6 | **8.9** |
| **Risk** | Low | High | Low–Medium |
| **Time** | 1–2 weeks | 3–4 weeks | **2–3 weeks** |
| **Navigation** | Side rail (keeps) | Bottom nav (replaces) | Side rail (improves) |
| **Pick cards** | 2-col grid (keeps) | Full-width feed cards | **Full-width stat cards** |
| **Live picks** | No change | Inline in feed | **Progress track** |
| **Book comparison** | Still behind tap | Full-width cards | **Always visible** |

---

## Recommendation: Direction C

**Direction C — Premium Analytics** is the recommended direction. It delivers the highest impact in the shortest time without rebuilding navigation.

The key insight: the side rail navigation works. The two critical problems are (1) the pick cards hide their most important data behind a tap, and (2) the chrome wastes too much vertical space. Direction C fixes both directly.

### What ships in Direction C

1. **Remove mascot hero** — immediately recovers 100px of vertical space
2. **Compact 48px header** — sport switcher + wordmark + date in one row
3. **Side rail: 64px with labels, 5 tabs** — removes the guessing problem
4. **Premium stat cards** — L10 chart + confidence % + book comparison always visible
5. **Live progress tracks** — current/line/needed breakdown on live picks
6. **Persistent bet strip** (from Direction B) — "Bet on Hard Rock (2)" always reachable

### After Direction C stabilizes

Consider adopting Direction B's unified feed model for a future v2 — it's the highest-scoring mobile UX but requires a full navigation rebuild. Direction C is the right first step.

---

## Implementation Complexity

| Change | Complexity | Risk |
|---|---|---|
| Remove mascot (.mascot-wrap display:none) | Trivial | None |
| Compact header | Low | Low |
| Label side rail tabs | Low | None |
| Reduce to 5 tabs (remove Lab/HQ from rail) | Low | Low — Lab still accessible via URL |
| Replace 2-col grid with full-width stat cards | Medium | Medium — visual regression possible |
| Book comparison on every card | Medium | Low — data already in slate.json |
| Live progress track | Medium | Low — data already in state |
| Persistent bet strip | Low | Low |

**Total estimated implementation: 2–3 weeks for the Engineer.**  
No data sources change. No Python scripts change. No GitHub Actions change.

---

## Files Delivered

| File | Description |
|---|---|
| `docs/ux-ui/audit.md` | Full audit: 29 findings, 8-dimension scorecard, measurements |
| `docs/ux-ui/design-system.md` | Complete Flame Night design system documentation |
| `docs/ux-ui/reference-library.md` | Research: SofaScore, FotMob, Linear, Robinhood patterns |
| `docs/ux-ui/decisions.md` | 12 design decisions with rationale |
| `docs/ux-ui/improvement-backlog.md` | Prioritized backlog: critical → quick wins → long-term |
| `docs/ux-ui/concepts/direction-a.html` | Interactive mockup: Refined Evolution |
| `docs/ux-ui/concepts/direction-b.html` | Interactive mockup: Game Day Feed |
| `docs/ux-ui/concepts/direction-c.html` | Interactive mockup: Premium Analytics |
| `docs/ux-ui/concepts/comparison.md` | Side-by-side comparison with implementation order |
| `docs/ux-ui/screenshots/before/*.png` | 4 baseline screenshots at 380px |

---

*UX Expert audit complete. No production files were modified. All changes are in `docs/ux-ui/` only.*  
*Ready for Engineer implementation after Matt and CEO review.*
