# Design Direction Comparison

> Hot Prop Homies UX Audit — December 2026  
> Three directions evaluated. **Recommendation: Direction C**, with selected elements from Direction B.

---

## Scorecard Summary

| Dimension | Weight | Current | Dir A | Dir B | Dir C |
|---|---|---|---|---|---|
| Visual Coherence | 15% | 7.0 | 7.8 | 8.5 | **9.2** |
| Mobile Phone UX | 20% | 5.5 | 7.5 | **9.2** | 8.5 |
| Information Architecture | 15% | 6.0 | 7.5 | 8.8 | 8.5 |
| Data Density / Signal | 15% | 7.5 | 7.0 | 8.0 | **9.5** |
| Component Consistency | 10% | 6.0 | 7.5 | 8.0 | 9.0 |
| Interaction Design | 10% | 6.0 | 7.5 | 8.8 | 8.2 |
| Desktop Adaptation | 10% | 4.0 | 6.5 | 6.0 | 7.5 |
| Accessibility | 5% | 6.0 | 7.5 | 8.0 | 8.5 |
| **Weighted Score** | | **6.3** | **7.8** | **8.6** | **8.9** |

---

## Direction A — Refined Evolution

**Philosophy:** Fix the most critical issues with minimal structural change. Keep the side rail, keep the two-column grid, remove the mascot, compress the header, label the rail tabs.

**What it does well:**
- Lowest implementation risk — mostly CSS changes
- Preserves muscle memory for returning users
- 5-tab rail with labels eliminates HPH-004 (unlabeled icons) and HPH-001 (mascot)
- Empty-state improvement directly addresses the most common first-launch experience

**What it doesn't solve:**
- Two-column pick grid still makes cards data-poor (chart buried, book comparison hidden)
- No progress tracking on live picks — users still see just a tile
- Navigation still requires a mental model of Picks/Live/Games as separate concepts
- Desktop waste (HPH-024) only partially addressed

**Best for:** Fast deployment, minimal risk, no structural change needed.

---

## Direction B — Game Day Feed

**Philosophy:** Rethink the information architecture from scratch. One unified chronological feed replaces the Picks + Live tab split. Bottom navigation replaces the side rail entirely.

**What it does well:**
- Mobile navigation becomes immediately intuitive (iOS/Android pattern)
- Picks and live progress co-exist in a single feed without tab-switching
- Persistent "Bet on Hard Rock (N)" strip eliminates the slip discovery problem
- Full-width cards allow more data per pick than the 2-column grid

**What it doesn't solve:**
- Highest implementation risk — requires full navigation rebuild
- Side rail was a deliberate choice that gave desktop layout a natural left panel; losing it hurts the desktop use case
- The "quick-browse all players" use case is harder in a game-first feed vs. a player-first grid
- Breaks existing URL/state patterns (view='picks', view='live', etc.)

**Best for:** A full replatform if Matt decides to invest heavily in the product.

**Risk:** Medium–High. Rebuilding navigation is the riskiest single change in this product.

---

## Direction C — Premium Analytics

**Philosophy:** Evolve the existing structure — keep the side rail, keep the tab model — but make each pick card a complete data object: chart, hit rate, and book comparison visible without a tap.

**What it does well:**
- Highest data density while remaining scannable on a 375px screen
- Keeps the side rail (familiar) but fixes it: 64px wide, labeled, 5 tabs
- Book comparison always visible — most important secondary signal for Matt
- Live progress track directly solves the "am I going to win this?" anxiety
- Confidence % front-and-center replaces the buried hit rate
- Lowest risk of the three: evolves, doesn't replace, the current architecture

**What it doesn't fully solve:**
- Cards are taller than current 2-column tiles — fewer picks visible without scroll
- Desktop layout improvement is better than A/B but still not a true two-panel view
- Bottom navigation pattern (Direction B's strength) is not part of this direction

**Best for:** Shipping a meaningful upgrade in 2–3 weeks without touching navigation.

---

## Recommendation: Direction C with one element from Direction B

**Implement Direction C** as the primary direction. It is the highest-impact change that doesn't require rebuilding navigation — the riskiest single component in a single-page app.

After Direction C ships and stabilizes, **adopt the persistent "Bet on Hard Rock" strip from Direction B** (the quick-action strip above the bottom of the screen). This is a self-contained change that solves the bet-slip discovery problem independently of either navigation model.

### Implementation order

1. **Week 1:** Remove mascot, compress header, label side rail, reduce to 5 tabs
2. **Week 2:** Replace 2-column pick tiles with full-width premium stat cards (chart + confidence + books)
3. **Week 2–3:** Add live progress tracks to the Live tab
4. **Week 3:** Add persistent "Bet on Hard Rock (N)" strip — the Direction B quick win

### What this hybrid avoids

- Full navigation rebuild (Direction B's high-risk core)
- Empty state that never improves (Direction A's main weakness)
- Stat chart buried behind a tap (Direction A's main data weakness)

---

## Elements to Carry Forward from All Three

| Element | From | Rationale |
|---|---|---|
| Remove mascot hero | A, B, C | 100px above the fold for decoration is the single highest-ROI removal |
| Compact header (48px) | A | Reduces chrome from 214px to ~140px |
| Side rail labels | A, C | Most-cited usability issue: icons with no text |
| 5 tabs (remove Lab/HQ) | A, C | Lab is research-team-only; HQ is redundant |
| Full-width stat cards | C | 2-column tiles can't hold enough data at 375px |
| Book comparison always visible | C | Key bettor signal currently hidden |
| Live progress track | C | Most impactful new feature for in-game engagement |
| Persistent bet strip | B | Solves slip discovery without changing navigation model |

---

## What Not to Implement

| Item | Reason |
|---|---|
| Full navigation rebuild (Direction B) | Highest-risk change; requires URL rewrite, state refactor, component teardown |
| Bottom nav replacing side rail | The side rail is intentional and works well on the desktop layout |
| Gold accent rebrand | Direction C used gold for illustration; actual rebranding needs CEO/Matt approval first |
| New typography system | IBM Plex Mono + Orbitron + IBM Plex Sans is working well; don't change what isn't broken |

---

*Comparison prepared by UX Expert · Hot Prop Homies · December 2026*
