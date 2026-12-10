# Reference Library — UX Research Findings
**Researched:** Dec 6–7, 2026  
**Method:** Direct browser inspection of live sites  
**Sites accessed:** SofaScore, FotMob, Linear, Robinhood (marketing)

> **Honesty note:** All patterns documented here were directly observed in the browser during this audit. Mobbin.com requires a login account; it was not accessed. No patterns are attributed to Mobbin.

---

## SofaScore — sofascore.com

**What I observed:**
- Horizontal top nav for sport categories (Football, Hockey, Basketball, American Football, +20 more)
- Persistent "live strip" at page top showing in-progress game scores
- Two-panel layout: game list left (~35% width), detail panel right (~65% width)
- Game rows are very compact (~48px height): team names + score inline, left-aligned
- Color coding: live scores in accent green, final scores in muted gray
- Odds toggle inline on game rows (can show/hide odds column)
- Filter bar: All / Live / Finished / Upcoming + date navigation arrows
- Mobile version (observed in page source): bottom tab bar, full-screen drill-down

**Why it works:**
The two-panel layout lets power users see game context while exploring a detail without losing orientation. The sport tab strip scales well because the user rarely needs more than 2–3 sports at once.

**Relevance to HPH:**
- HPH's Games tab could use a persistent right panel on desktop instead of a full-page drill-down
- The odds toggle pattern (show/hide a data column) is applicable to player cards where DK/HR prices compete for space
- The live strip could inspire a compact live ticker within the Picks header

---

## FotMob — fotmob.com

**What I observed:**
- Pure black (`#000`) background vs HPH's deep purple-black (`#090812`) — higher contrast overall
- Game list takes ~65% of desktop width; news sidebar takes ~35%
- Game rows are extremely compact: 2 teams + score on one line, 48px height
- Filter row: Live (orange dot), On TV (TV icon), By time | Filter — all contained in one 36px tall strip
- Clear game grouping by competition/league with sticky category headers
- Mobile behavior: single column, bottom nav with 5 tabs max

**Why it works:**
Information density without compression — every pixel of the game rows has meaning. The filter row is powerful but takes only one line. The all-black background makes team colors pop.

**Relevance to HPH:**
- HPH's pick tiles could be more compact in a list view (vs grid) to show more picks above fold
- The 5-tab mobile limit and simple icon-only bottom nav on mobile is validated here
- The sticky competition/category headers translate to HPH's sport section separators (in "All" mode)

---

## Linear — linear.app

**What I observed (marketing page with app screenshots):**
- Near-black background, high contrast with white/light gray text
- Side rail: very narrow (~220px desktop, icon-only on mobile)
- Left sidebar with group sections (Inbox, My Issues, Reviews; Workspace > Initiatives, Projects, More)
- Two-panel: list view + detail pane — click any item to open it in the right panel
- Detail pane: clean content blocks, monospace numbers for IDs, clean typography hierarchy
- Animation: fast transitions, keyboard-first navigation (Cmd+K command palette)
- In-app screenshot shows: status pills, assignee avatars, priority indicators — all compact in list rows
- Very efficient vertical spacing — 36–40px list rows

**Why it works:**
Linear proves that a side rail can scale beautifully when it's narrow and icon-based at mobile, then expands to labeled groups at desktop. Its consistent spacing and minimal chrome let the data be the focus.

**Relevance to HPH:**
- HPH's side rail could adopt labeled groups at wider breakpoints
- The command palette (Cmd+K) translates to a sport/player search shortcut in HPH Games tab
- Linear's list row height (36–40px) is the target for HPH pick tiles in a compact list view
- Detail-pane-on-the-right pattern for Games tab at desktop

---

## Robinhood — robinhood.com

**What I observed (marketing page only):**
- Financial data focus: "24/5 trading" CTA, stock chart hero image
- Green accent for gains, red for losses — identical semantic color convention to HPH
- Mobile-first financial dashboards (observed in marketing screenshots)
- Headline numbers with large font weight (similar to HPH's 38px W-L counter)
- Clean sans-serif for labels, monospace-style for numbers

**Why it works:**
Robinhood established that financial data reads best with: (1) large headline number, (2) secondary delta label, (3) mini chart. This pattern is well-validated for data-driven mobile apps.

**Note:** The Robinhood app UI could not be fully inspected as I could not log in. The marketing page provided limited but meaningful signal.

**Relevance to HPH:**
- HPH's Record tab large numbers (79-76 W-L) already follow this pattern well
- The "delta + chart" pattern could strengthen the Lab tab's research card headers
- Robinhood's minimal chrome, number-first hierarchy validates HPH's Record tab direction

---

## Pattern Summary Table

| Pattern | Source | HPH Application |
|---|---|---|
| Two-panel: list + detail pane | SofaScore, Linear | Games tab at ≥768px |
| Compact game rows (~48px) | SofaScore, FotMob | Compact list view option for Picks |
| 4–5 tab mobile bottom nav | FotMob | Reduce HPH's 7 tabs to 5 |
| Sticky sport/category headers | FotMob, SofaScore | HPH All mode sport sections |
| Icon+label side rail (desktop) | Linear | HPH expanded rail at ≥640px |
| Headline number + delta + chart | Robinhood, Linear | Strengthen Lab card headers |
| Color-coded live vs. final | SofaScore | HPH Live tab pick state color system |
| Odds toggle (show/hide) | SofaScore | HPH player card book comparison |
| Command palette / quick search | Linear | HPH Games tab player search |
