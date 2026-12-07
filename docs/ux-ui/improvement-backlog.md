# Improvement Backlog — Hot Prop Homies
**Generated:** Dec 2026 UX Audit  
**Priority:** Critical > High > Medium > Low  
**Complexity:** S (< 1 hour) · M (half-day) · L (1–2 days) · XL (3+ days)

---

## Critical Usability Issues
*Blocking or significantly degrading the core experience*

| ID | Issue | Impact | Complexity | Evidence |
|---|---|---|---|---|
| HPH-024 | Desktop layout wastes 75% of screen at 1440px | Matt's colleagues on desktop see a narrow column centered-left with blank space | XL | Measured: 560px content on 800–1440px screens |
| HPH-001 | Mascot hero block pushes picks down 100px (~12% of viewport) | First picks aren't visible without scrolling on most nights | M | Verified at 375x812 |
| HPH-004 | 7 navigation tabs overloads the rail | Lab and Info rarely needed during betting session; crowd the rail | L | 7 items > 4–5 cognitive limit |

---

## High-Impact Improvements
*Significant UX gain, clearly worth the engineering cost*

| ID | Issue | Expected Gain | Complexity | Evidence |
|---|---|---|---|---|
| HPH-012 | 3-level Games nav lacks strong back affordances | Reduces users getting "lost" in player detail drill-down | M | Live browser inspection |
| HPH-013 | Stat category tabs overflow without scroll indicator | Users miss last 1–2 categories (Pts+Reb, Pts+Ast) | S | Verified at 375px |
| HPH-021 | Lab tab confusion: paper tests vs. real picks | Casual bettor shouldn't navigate between research content and bet actions | M | Live inspection + user story |
| HPH-025 | Side rail is icon-only even at desktop widths | Desktop users need labeled navigation | L | Verified at 800px+ |
| HPH-026 | Empty picks state ("No open picks right now") is generic | Missing: when are picks posted? What games are running? | S | Live inspection |
| HPH-005 | "HQ" tab is completely undiscoverable | Users never find HQ because label+icon communicate nothing | S | Live inspection |
| HPH-002 | Sport switcher in header on every tab | Record, Info don't benefit from sport switcher; it wastes header space | M | CSS analysis |
| HPH-003 | Header h1 is large (20px Orbitron) + date + sport sw = busy header | Competing visual weight between branding and function | M | Live inspection |

---

## Quick Wins
*Easy changes with meaningful improvement*

| ID | Issue | Expected Gain | Complexity | Evidence |
|---|---|---|---|---|
| HPH-013 | Add fade/gradient at right edge of horizontal chip rows | Users know to scroll the stat tabs | S | Standard pattern |
| HPH-026 | Add "Next picks post at ~[time]" to empty state | Gives Matt a reason to check back | S | Copy change only |
| HPH-006 | Make tab labels always visible (not just active tab) | Rail becomes self-labeling | S | CSS: `.tab .cap { display: block }` |
| HPH-010 | Add "NEW" count to Picks tab badge instead of just pink dot | Matt sees at a glance how many new picks | S | Minor JS change |
| HPH-016 | Add fade-to-transparent at right edge of line movement timeline | Communicates scrollability | S | CSS pseudo-element |
| HPH-027 | Differentiate loading skeleton from "no picks" state | Reduce confusion between "loading" and "no picks tonight" | S | Copy + minor styling |
| HPH-007 | Add tooltip (long-press on mobile) for navigation items | iOS: add title attributes; Android: use aria-label tooltips | S | Accessibility improvement |

---

## Design System Improvements

| Issue | Description | Complexity |
|---|---|---|
| Minimum text size | Several labels render at 9–10px (chart values, calendar cells). Set 11px floor. | M |
| Font baseline alignment | IBM Plex Mono and IBM Plex Sans baseline shift when mixed inline. Add `vertical-align: baseline` rules. | S |
| Color contrast audit | `--muted` (#9490B8) on `--bg` (#090812): contrast ratio ~5.0:1 (passes AA at normal text). Calendar small labels fail AA at 9–10px sizes. | M |
| Orbitron 11px legibility | Tab cap labels in Orbitron at 11px are tight. Consider IBM Plex Sans 600 at 11px for labels. | S |
| Component documentation | No Storybook or component catalog exists. Add inline examples to `design-system.md`. | L |

---

## Innovative Feature Opportunities

| Feature | Description | Priority | Complexity |
|---|---|---|---|
| **Picks timeline** | Instead of a grid, show picks as a horizontal timeline anchored to game start times. Matt sees at a glance when each pick's game tips off. | High | XL |
| **Quick-bet gesture** | Swipe right on a pick tile to send it directly to the slip (like iPhone messages). Reduces slip workflow from 3 taps to 1. | High | L |
| **Game day dashboard** | A dedicated "Game Day" view that merges Picks + Live into one scrollable feed, ordered by game start time. | High | XL |
| **Live stat overlay on picks** | For Live picks, show the current score + player's current stat inline on the pick tile on the Picks tab (not requiring a switch to Live tab). | Medium | L |
| **Desktop two-panel layout** | At ≥768px, show game list left + player detail right (SofaScore pattern). | Medium | XL |
| **Search/filter bar on Games** | A quick-filter input to find a player by name across all games. | Medium | M |
| **Pick confidence indicator** | Show edge size as a simple 1–5 bar or color gradient on collapsed tiles. | Low | M |
| **Bet history export** | Export Record data as CSV for Matt's own tracking. | Low | S |

---

## Long-Term Improvements

| Area | Description | Notes |
|---|---|---|
| **Branding evolution** | Research shows Matt wants to evolve beyond "Prop Check" branding. Full rebrand with new branding agent before implementation. See [memory/feedback_branding.md]. | Requires separate branding engagement |
| **Sound design** | Subtle audio cues for pick status changes (new pick posted, pick wins). | Requires platform permission + accessibility consideration |
| **Widget/notification** | iOS/Android home screen widget showing current pick count + record. | Requires separate app/PWA deep work |
| **Personalization** | Let Matt configure which tabs appear in his rail. | Moderate complexity, high value for power users |
| **Offline support** | Cache last slate.json with Service Worker so app works with no connection. | Medium complexity, high value at stadiums |

---

## Priority Matrix

```
         HIGH IMPACT
              ↑
      HPH-001 HPH-004
 LOW  HPH-013 HPH-026   HIGH
EFFORT HPH-006 HPH-005  EFFORT
      HPH-016 HPH-021
      HPH-013 HPH-025
              ↓
         LOW IMPACT
```

**Recommended first sprint (do next):**
1. HPH-013 — Fade chips (S, high impact)
2. HPH-026 — Better empty state (S, high impact) 
3. HPH-006 — Always-visible tab labels (S, medium impact)
4. HPH-001 — Remove mascot hero from initial viewport or make it collapsible (M, high impact)
5. HPH-005 — Rename/clarify HQ tab (S, medium impact)
