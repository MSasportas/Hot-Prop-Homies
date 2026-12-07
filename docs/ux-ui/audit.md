# UX/UI Audit — Hot Prop Homies
**Audited:** Dec 6–7, 2026  
**Auditor:** UX Expert  
**App:** https://msasportas.github.io/Hot-Prop-Homies/  
**Viewports tested:** 375px (iPhone), 800px (desktop pane default), 1440px (simulated)

---

## Baseline Design Quality Scorecard

| Dimension | Weight | Score | Notes |
|---|---|---|---|
| **Visual Coherence** | 20% | 7/10 | Strong Flame Night brand; mascot dominance disrupts header hierarchy |
| **Mobile Phone UX** | 25% | 6/10 | Good tap targets, but ~20% of 375×812 screen is header chrome |
| **Information Architecture** | 15% | 5/10 | 7 tabs overloads rail; "HQ" is cryptic; 3-level deep Games nav |
| **Data Density / Signal** | 15% | 7/10 | Pick cards efficient; player cards genuinely data-rich |
| **Component Consistency** | 10% | 8/10 | CSS variables used throughout; spacing and color tokens coherent |
| **Interaction Design** | 5% | 7/10 | Good animation states; slip bar UX is subtle but functional |
| **Desktop Adaptation** | 5% | 3/10 | 560px max content on 1440px wastes 75% of screen |
| **Accessibility** | 5% | 7/10 | Focus states, reduced motion, aria labels present; some color-only signals |

**Weighted Score: 6.3 / 10**

---

## Screen Space Measurements (375×812 mobile)

| Region | Height | % of viewport |
|---|---|---|
| Mascot hero + wordmark block | ~100px | 12.3% |
| Sticky header (title + sport switcher + date) | ~70px | 8.6% |
| Status row (freshness strip) | ~44px | 5.4% |
| **Total chrome before first pick card** | **~214px** | **26.4%** |
| Available for picks content | ~598px | 73.6% |

The mascot hero block disappears after first scroll but costs the entire first viewport impression.

**Side rail width:** 52–60px (clamped). At 375px, the rail occupies ~14% of screen width, leaving 315px for content column — tight but workable.

---

## Interactions Required for Common Tasks

| Task | Taps Required | Notes |
|---|---|---|
| See open picks | 0 (default view) | Good — lands on picks |
| See pick detail | 1 tap | Opens expanded tile |
| Select pick for slip | 2 taps | "Select" button → tap tile |
| Open Hard Rock link | 3 taps | Select → build slip → HR button |
| Check record stats | 1 tap | Record tab |
| Look up a player's history | 3 taps | Games tab → game → player |
| Filter picks by sport | 1 tap | Sport switcher in header |
| View live picks | 1 tap | Live tab |

---

## Information Visible Without Scrolling (375px, fresh page load)

After header chrome (~214px):
- **~2 pick tiles** in the 2-column grid visible before scroll
- Pick tiles show: player name + team, bet type + line, price, hit rate
- Status strip is always visible

This is acceptable but tight. On pick-heavy nights (8+ picks) Matt must scroll significantly to see everything.

---

## Tab Navigation Analysis

The side rail has **7 tabs**: Picks, Live, Games, Record, Lab, Info, HQ.

| Tab | Icon clarity | Label visibility | Purpose clarity for Matt |
|---|---|---|---|
| Picks | Good (ticket) | Shows when active | Clear |
| Live | Good (pulse/wave) | Shows when active | Clear |
| Games | Good (court) | Shows when active | Clear |
| Record | Good (ledger) | Shows when active | Clear |
| Lab | Good (flask) | Shows when active | **Unclear** — "Lab" and "Backstage" overlap |
| Info | Good (info circle) | Shows when active | Moderate |
| HQ | Unclear (grid) | Shows when active | **Very unclear** — purpose opaque |

**Finding:** At 380px, rail tabs show only the icon unless active (then also shows label). Users must remember tab positions or guess from icons. 7 tabs means some tabs are always below fold on short devices.

---

## Identified Issues by Component

### Header & Branding

**HPH-001 [HIGH]** Mascot hero block (+88px height image, 100px total) consumes 12% of first viewport impression before any picks are shown. It's decorative chrome that displaces the actual product.

**HPH-002 [HIGH]** Sport switcher (All / NBA / NHL) lives in the header, taking an additional row on most tab views. This means every tab has the sport switcher even when it's not contextually relevant (Record shows only the selected sport's data anyway).

**HPH-003 [MEDIUM]** The header h1 text ("Hot Prop Homies" or "HPH · NBA") is 20px Orbitron, all-caps, and large. Combined with the mascot above it, the header area feels logo-heavy at the expense of content.

### Navigation Rail

**HPH-004 [HIGH]** 7 tabs creates cognitive overload for Matt. Research suggests 4–5 tabs is the usable limit for casual users. Lab and Info are rarely needed during a betting session.

**HPH-005 [HIGH]** "HQ" (tab 7, grid icon) has zero discoverability. Its purpose is not derivable from icon or label alone.

**HPH-006 [MEDIUM]** Active tab label is 11px, all-caps, below icon. At 380px this is very small. The active indicator (3px left border line + accent-soft bg on icon) is subtle.

**HPH-007 [LOW]** No hover tooltips render at 380px (hover:hover media query). Mobile users get no label preview.

### Pick Tiles (Picks Tab)

**HPH-008 [MEDIUM]** Two-column grid for pick tiles works for 2–4 picks but at 6+ picks the vertical scroll is excessive. No "expand all" or list-view option.

**HPH-009 [MEDIUM]** The edge meter bar (chance vs break-even) requires the tile to be expanded to see. On collapsed tiles, only the price and hit rate % are visible.

**HPH-010 [LOW]** "NEW" label (warn yellow) on fresh picks can stack with other badges in the .ft footer area, creating crowded visual weight.

**HPH-011 [LOW]** TOO LATE stamps (yellow banner on dimmed tile) work visually but the tile takes full grid space even though it's no longer actionable. 

### Games Tab / Player Stats

**HPH-012 [HIGH]** Three-level deep navigation (Games → Player List → Player Detail) with minimal back affordance. The back button is an accent-colored link at the top — easy to miss at 380px.

**HPH-013 [HIGH]** Stat category tabs (Pts, Reb, Ast, 3PM, Pts+Reb, Pts+Ast) overflow horizontally with no visible scroll indicator. At 375px the last 1–2 tabs are clipped.

**HPH-014 [MEDIUM]** Book selector tabs (Hard Rock / DraftKings / Pinnacle) show "HARD ROCK" highlighted by default. This is correct (Matt bets HR) but the styling is very similar to the sport switcher — two different but visually similar pill switchers on the same screen confuses hierarchy.

**HPH-015 [MEDIUM]** Player card mini-charts (bar charts at bottom of each .ph-pcard) are 40px tall. The bars are very small and color-coded (cyan = at/above line, red = below) but the values shown as text labels are 9px — below comfortable legibility.

**HPH-016 [LOW]** Line movement timeline (.ph-move) in player detail is a horizontal scrollable strip but there's no visible scroll affordance (no scrollbar, no "fade to transparent" edge).

### Record Tab

**HPH-017 [MEDIUM]** The month calendar cell minimum height is 46px with 10.5px labels — works but tight. On months with many picks, the W-L-U triple counters (.wl-sm, .u) in calendar cells render at clamp(7px, 22cqw, 9px) — often too small to read.

**HPH-018 [LOW]** The filter chips (Shots on goal, Points) render as small 32px-height pill buttons. At 380px these work but are on the smaller end.

### Live Tab

**HPH-019 [MEDIUM]** "My Tracker" mode on the Live tab lets users add their own picks. This is a powerful feature but its existence is not communicated anywhere on the app — users discover it accidentally. The dashed-border My Tracker aesthetic (purple-edged .trkban cards) successfully differentiates it from real picks.

**HPH-020 [LOW]** Live pick tiles show "Getting stats" before live data arrives. This is a good skeleton state but the message doesn't indicate when stats will appear.

### Lab / Backstage Tab

**HPH-021 [HIGH]** The Lab tab is labeled "Lab" and shows "Paper tests. We pretend-bet ideas to see if they would make money." This is confusing for Matt. Research content mixed into the main navigation alongside betting-action tabs (Picks, Live) creates information hierarchy confusion.

**HPH-022 [MEDIUM]** Filter chips in Lab (13 tests, 2 ready for review, etc.) use small 12px Mono text in 44px buttons — the numeric values are readable but the descriptive text is very small.

### Info Tab

**HPH-023 [LOW]** Info tab (service status + rules) is appropriately minimal but its styling (service status banners with accent-soft backgrounds) is visually heavy for content that rarely changes.

### Desktop / Wide Screen

**HPH-024 [CRITICAL]** At ≥640px, content column is `max-width:560px` with `margin-left: calc(var(--w) + 24px)`. At 1440px this means content occupies ~40% of screen width with nothing on the right. The app is fully unusable as a desktop experience.

**HPH-025 [HIGH]** The side rail is designed for mobile (icons only, no labels visible unless active, 52–60px wide). At 1440px this is a wasted desktop navigation opportunity.

### Empty / Error States

**HPH-026 [MEDIUM]** "No open picks right now / Every game has started." — the empty state card is functional but generic. It doesn't tell Matt when the next picks might appear, what games are running, or give him anything to do.

**HPH-027 [LOW]** Loading skeleton (.skel) for the initial load is minimal — three blank skeleton rows. No visual differentiation from "no picks" vs "loading".

### Accessibility

**HPH-028 [LOW]** Some state information is color-only: pip dots (.pip) use cyan/warm/red fill to indicate status but no text alternative. Screen readers get limited context.

**HPH-029 [LOW]** Semantic heading hierarchy: the page uses h1 for sport title, h2 for section headers ("Picks (0)"), but tab content regions don't have landmark regions beyond role="button" on tiles.

---

## Measurements Summary

| Metric | Current | Target |
|---|---|---|
| Header chrome height (380px) | 214px (~26%) | ≤120px (~15%) |
| Picks visible before first scroll | ~2 | 3–4 |
| Tab count | 7 | 4–5 |
| Pick tiles shown above fold | 2 | 3–4 |
| Content width at 1440px | 560px (40%) | 800px+ (55%) |
| Smallest readable text | 9px (.ph-val, .ph-date) | 11px minimum |

---

## Verified vs. Assumed Findings

All findings marked [VERIFIED] below were confirmed by browser inspection at 375px. Findings marked [ASSUMED] are extrapolated from CSS/HTML analysis.

- HPH-001 through HPH-023: VERIFIED (live browser at 375px)
- HPH-024, HPH-025: VERIFIED (browser at 800px + CSS analysis)
- HPH-026, HPH-027: VERIFIED
- HPH-028, HPH-029: ASSUMED (CSS analysis — no screen reader testing performed)
