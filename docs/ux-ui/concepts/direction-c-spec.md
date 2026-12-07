# Direction C — Implementation Spec

**Hot Prop Homies · Premium Analytics · December 2026**  
**Status: APPROVED by Matt. Ready for Engineer.**

> This spec is the Engineer's build document. Every change includes exact class names, pixel values, color tokens, and HTML structure. No vague descriptions.

---

## Approval Summary

Matt approved Direction C (Premium Analytics) on 2026-12-07. One addition requested: HPH logo/icon on the left rail. See Change 3 below for exact placement.

---

## Change 1 — Remove Mascot Hero

**What:** Remove the `.mascot-wrap` block entirely. It sits above `#app`, consumes ~100px, and blocks the first viewport impression.

**Where in `index.html`:** Locate the element `<div class="mascot-wrap">...</div>` and its associated CSS `.mascot-wrap`, `.mascot-img`, etc.

**CSS:**
```css
/* REMOVE these rules entirely: */
.mascot-wrap { ... }
.mascot-img  { ... }
/* Any other rules scoped to .mascot-wrap */
```

**HTML:** Delete the entire `<div class="mascot-wrap">...</div>` block.

**What replaces it:** Nothing. The page starts at the header. The `.mascot-wrap` block had `position: relative` / `position: absolute` context — verify `#app` or the page container doesn't depend on it for layout.

**Verification:** At 380px, the first visible element should be the header row, not a mascot image.

---

## Change 2 — Compact Header (48px)

**What:** Replace the current multi-row header with a single 48px row containing: HPH wordmark + sport switcher + date. Remove the separate status row (fold it into the status strip or drop it).

**Target structure:**
```html
<header class="hdr-compact">
  <span class="hdr-wordmark">HPH <span class="hdr-flame">◆</span></span>
  <span class="hdr-date">Sun Dec 6</span>
  <div class="sport-sw">
    <button class="sport-btn" data-sport="all">All</button>
    <button class="sport-btn active" data-sport="nba">NBA</button>
    <button class="sport-btn" data-sport="nhl">NHL</button>
  </div>
</header>
```

**CSS:**
```css
.hdr-compact {
  display: flex;
  align-items: center;
  gap: 8px;
  min-height: 48px;
  padding: 0 14px;
  position: sticky;
  top: 0;
  z-index: 10;
  background: var(--bg);
  border-bottom: 1px solid var(--line);
  flex-shrink: 0;
}

.hdr-wordmark {
  font: 900 15px/20px var(--head);
  letter-spacing: .06em;
  text-transform: uppercase;
  color: var(--fg);
}
.hdr-flame { color: var(--primary); }

.hdr-date {
  font-size: 12px;
  color: var(--muted);
  margin-left: 2px;
}

/* Sport switcher — reuse existing .sport-sw / .sport-btn */
.sport-sw {
  display: flex;
  gap: 2px;
  background: var(--line);
  border-radius: 20px;
  padding: 2px;
  margin-left: auto;
}
.sport-btn {
  padding: 4px 10px;
  border-radius: 16px;
  font: 600 12px/16px var(--body);
  color: var(--muted);
  min-height: 32px;
  border: 0;
  background: none;
  cursor: pointer;
}
.sport-btn.active {
  background: var(--surface);
  color: var(--fg);
}
```

**Before/After height:** Current header ~86px (wordmark row + status row + padding) → 48px flat.

---

## Change 3 — Side Rail: 64px, Labeled, Logo at Top

### 3a. Rail width and layout

**What:** Widen rail from current ~52px to 64px. Add always-visible text labels below each icon. Reduce to 4 tabs: Picks, Live, Games, Record. Remove Lab and HQ from the rail entirely (Lab remains accessible at `?view=lab` or via URL — just not in primary navigation).

**CSS:**
```css
#tabs {               /* or .rail — match your selector */
  width: 64px;
  min-height: 100%;
  background: var(--surface);
  border-right: 1px solid var(--line);
  display: flex;
  flex-direction: column;
  padding: 0;         /* logo block handles top padding */
  flex-shrink: 0;
  position: sticky;
  top: 0;
  align-self: flex-start;
  height: 100vh;      /* or 100dvh */
}

.tab {                /* or .rail-tab */
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 3px;
  min-height: 56px;
  color: var(--muted);
  border-left: 2px solid transparent;
  transition: color .15s, background .15s;
  cursor: pointer;
}
.tab.active {
  color: var(--accent);
  border-left-color: var(--accent);
  background: var(--accent-soft);
}
.tab:hover:not(.active) {
  color: var(--fg2);
  background: var(--raise);
}
.tab-label {          /* text label below icon */
  font: 600 9px/12px var(--body);
  letter-spacing: .04em;
  text-transform: uppercase;
  color: inherit;
}
```

### 3b. Logo placement on rail — NEW

**Decision:** Top of rail, above all nav tabs. The existing flame skull mascot PNG (`icons/mascot.png`) displayed at 34px wide, centered in the 64px rail, with a pink flame-pulse glow animation. A 1px divider separates it from the nav tabs. Matt confirmed this is what he wants — the actual mascot mark, not a text symbol.

The image element is the same one already in `index.html` at `.mascot-hero`; this spec reuses it at a smaller size in the rail context.

**HTML (at the very top of `#tabs`/`.rail`, before any tab divs):**
```html
<div class="rail-brand">
  <img class="rail-mascot" src="icons/mascot.png" alt="HPH">
</div>
<div class="rail-brand-divider"></div>
```

> **Note:** The `src` path is relative to `index.html` at the repo root. The mascot file already exists at `icons/mascot.png` — do not move or copy it.

**CSS:**
```css
.rail-brand {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 48px;
  flex-shrink: 0;
  padding: 4px 0;
}
.rail-mascot {
  width: 34px;    /* 32–36px range per spec; 34px sits centered cleanly in 64px rail */
  height: auto;
  display: block;
  animation: rail-flame 2.4s ease-in-out infinite;
}
@keyframes rail-flame {
  0%, 100% { filter: drop-shadow(0 0 5px rgba(232,24,122,.4)); }
  50%       { filter: drop-shadow(0 0 12px rgba(232,24,122,.8))
                       drop-shadow(0 0 20px rgba(23,233,255,.3)); }
}
.rail-brand-divider {
  height: 1px;
  background: var(--line);  /* #2E2850 */
  margin: 0 10px;
  flex-shrink: 0;
}
```

**Result:** Rail top-to-bottom: [48px mascot block] [1px divider] [56px Picks] [56px Live] [56px Games] [56px Record] [auto spacer] [56px Info (pushed to bottom)].

### 3c. Tabs to keep / remove

| Tab | Keep? | Notes |
|---|---|---|
| Picks | ✅ | Primary view |
| Live | ✅ | In-game |
| Games | ✅ | Player browse |
| Record | ✅ | Performance history |
| Lab | ❌ Remove from rail | Still accessible via URL `?view=lab` |
| HQ | ❌ Remove from rail | Redirect to Info or remove entirely |
| Info | ✅ | Keep, push to bottom of rail with `margin-top: auto` |

---

## Change 4 — Premium Stat Cards (full-width, always expanded)

**What:** Replace the 2-column `.board` pick tile grid with full-width `.stat-pick` cards. Each card shows the L10 bar chart, hit-rate %, and book comparison (HR / DK / PIN) without any tap interaction.

**Card structure (HTML):**
```html
<div class="stat-pick">

  <!-- Header: avatar + name + confidence -->
  <div class="sp-header">
    <div class="sp-hs"></div>          <!-- 38px avatar circle -->
    <div class="sp-name">
      <span class="sp-team">LAL · G · vs OKC</span>
      <span class="sp-player">LeBron James</span>
    </div>
    <div class="sp-conf">
      <div class="sp-conf-pct">62%</div>
      <div class="sp-conf-lbl">L10 hit rate</div>
    </div>
  </div>

  <!-- L10 bar chart -->
  <div class="sp-chart">
    <div class="sp-chart-label">
      Last 10 — PTS vs 24.5
      <span>6/10 over</span>
    </div>
    <div class="sp-bars">
      <!-- prop line marker: position absolute, bottom = line_val/max_val * 100% -->
      <div class="sp-bars-line" style="bottom: 65%"></div>
      <div class="sp-bars-line-lbl" style="bottom: 67%">24.5</div>

      <!-- bars: .h = hit (green), .m = miss (red), .t = today (gold/unknown) -->
      <div class="sp-bar-wrap"><div class="sp-bar h" style="height:55%"></div><div class="sp-bar-val">22</div></div>
      <div class="sp-bar-wrap"><div class="sp-bar h" style="height:80%"></div><div class="sp-bar-val">30</div></div>
      <!-- … 8 more bars … -->
      <div class="sp-bar-wrap"><div class="sp-bar t" style="height:68%"></div><div class="sp-bar-val" style="color:var(--warn)">?</div></div>
    </div>
  </div>

  <!-- Line + book comparison -->
  <div class="sp-line-row">
    <span class="sp-bet">O 24.5 PTS<small>-115</small></span>
    <div class="sp-books">
      <div class="sp-book"><div class="sp-book-name">HR</div><div class="sp-book-odds best">-115</div></div>
      <div class="sp-book"><div class="sp-book-name">DK</div><div class="sp-book-odds">-118</div></div>
      <div class="sp-book"><div class="sp-book-name">PIN</div><div class="sp-book-odds">-112</div></div>
    </div>
  </div>

  <!-- CTA row -->
  <div class="sp-cta">
    <button class="sp-cta-bet">Bet on Hard Rock</button>
    <button class="sp-cta-add">+ Add to Slip</button>
  </div>

</div>
```

**CSS:**
```css
/* Container — replaces .board grid */
.picks-list {
  display: flex;
  flex-direction: column;
  gap: 0;
  padding: 10px 12px 100px;
}

.stat-pick {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 12px;
  overflow: hidden;
  margin-bottom: 10px;
}

/* Header */
.sp-header {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 14px 10px;
}
.sp-hs {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: var(--raise);
  border: 1.5px solid var(--line2);
  flex-shrink: 0;
}
.sp-name {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 2px;
}
.sp-team {
  font: 400 10px/13px var(--body);
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: .06em;
}
.sp-player {
  font: 600 16px/20px var(--body);
  color: var(--fg);
}
.sp-conf {
  text-align: right;
  flex-shrink: 0;
}
.sp-conf-pct {
  font: 700 24px/28px var(--num);
  color: var(--good);
}
/* Color thresholds: ≥60% = --good, 50-59% = --warn, <50% = --bad */
.sp-conf-pct.warn { color: var(--warn); }
.sp-conf-pct.bad  { color: var(--bad); }
.sp-conf-lbl {
  font: 400 10px/13px var(--body);
  color: var(--muted);
}

/* Chart */
.sp-chart {
  padding: 0 14px 8px;
  background: linear-gradient(var(--surface), rgba(23,233,255,.03));
}
.sp-chart-label {
  font: 600 10px/13px var(--num);
  color: var(--muted);
  letter-spacing: .08em;
  text-transform: uppercase;
  margin-bottom: 6px;
  display: flex;
  justify-content: space-between;
}
.sp-chart-label span {
  font-weight: 400;
  color: var(--muted);
}

.sp-bars {
  display: flex;
  align-items: flex-end;
  gap: 4px;
  height: 52px;
  position: relative;
}
.sp-bars-line {
  position: absolute;
  left: 0;
  right: 0;
  border-top: 1.5px dashed rgba(240,237,248,.3);
  z-index: 2;
  pointer-events: none;
}
.sp-bars-line-lbl {
  position: absolute;
  right: 0;
  font: 700 8px/10px var(--num);
  color: rgba(240,237,248,.4);
  letter-spacing: .04em;
  z-index: 3;
}

.sp-bar-wrap {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2px;
}
.sp-bar {
  width: 100%;
  border-radius: 3px 3px 0 0;
  position: relative;
  z-index: 1;
}
.sp-bar.h { background: var(--good); }
.sp-bar.m { background: var(--bad); }
.sp-bar.t { background: var(--warn); }  /* today — unknown */
.sp-bar-val {
  font: 600 9px/11px var(--num);
  color: var(--muted);
}

/* Line + book row */
.sp-line-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 14px;
  border-top: 1px solid var(--line);
}
.sp-bet {
  font: 700 15px/18px var(--num);
  color: var(--fg);
}
.sp-bet small {
  font-weight: 400;
  font-size: 12px;
  color: var(--muted);
  margin-left: 4px;
}
.sp-books {
  display: flex;
  gap: 10px;
}
.sp-book { text-align: center; }
.sp-book-name {
  font: 600 10px/12px var(--num);
  color: var(--muted);
  letter-spacing: .06em;
  text-transform: uppercase;
}
.sp-book-odds {
  font: 700 13px/16px var(--num);
  color: var(--fg2);
}
.sp-book-odds.best { color: var(--warn); }  /* best available price highlighted */

/* CTA row */
.sp-cta {
  display: flex;
  border-top: 1px solid var(--line);
}
.sp-cta-bet {
  flex: 2;
  min-height: 48px;
  border: 0;
  background: var(--primary);
  color: #fff;
  font: 700 14px/18px var(--body);
  letter-spacing: .04em;
  cursor: pointer;
}
.sp-cta-add {
  flex: 1;
  min-height: 48px;
  border: 0;
  border-left: 1px solid var(--line);
  background: var(--surface);
  color: var(--accent);
  font: 600 13px/18px var(--body);
  cursor: pointer;
}
.sp-cta-add.in-slip {
  color: var(--good);
}

/* Bar chart height calculation:
   bar height % = (actual_value / max_in_set) * 85
   prop line bottom % = (line_value / max_in_set) * 85
   Add 5% floor so small values remain visible. */
```

---

## Change 5 — Live Progress Tracks

**What:** On the Live tab, each live pick shows an inline progress track with current stat, line, and "need X more" breakdown. This replaces the minimal text-only live tile.

**HTML:**
```html
<div class="stat-pick live-pick">
  <!-- same header as above -->
  <div class="sp-header">...</div>

  <!-- Progress track (instead of chart) -->
  <div class="sp-progress">
    <div class="sp-progress-label">
      <span>PROGRESS</span>
      <span class="sp-progress-time">P2 · 14:32 left</span>
    </div>
    <div class="sp-progress-track">
      <div class="sp-progress-fill" style="width: 40%"></div>
      <!-- tick at the line threshold -->
      <div class="sp-progress-tick" style="left: 50%"></div>
    </div>
    <div class="sp-progress-stats">
      <span>Current: <strong class="sp-cur">1 SOG</strong></span>
      <span>Line: <strong class="sp-line-val">U 2.5</strong></span>
      <span>Need: <strong class="sp-need good">≤ 2 more</strong></span>
    </div>
  </div>

  <!-- status badge instead of full books row -->
  <div class="sp-line-row">
    <span class="sp-bet">U 2.5 SOG<small>-135</small></span>
    <span class="sp-pace-badge on-pace">✓ On pace</span>
  </div>
</div>
```

**CSS:**
```css
/* Live card border accent */
.live-pick {
  border-color: rgba(23,233,255,.3);
  background: linear-gradient(var(--surface), rgba(23,233,255,.04));
}

.sp-progress {
  padding: 10px 14px 12px;
  border-top: 1px solid var(--line);
}
.sp-progress-label {
  display: flex;
  justify-content: space-between;
  font: 600 10px/13px var(--num);
  color: var(--muted);
  letter-spacing: .08em;
  text-transform: uppercase;
  margin-bottom: 8px;
}
.sp-progress-time { color: var(--accent); }

.sp-progress-track {
  height: 10px;
  background: var(--raise);
  border-radius: 5px;
  border: 1px solid var(--line2);
  position: relative;
  overflow: hidden;
}
.sp-progress-fill {
  position: absolute;
  left: 0; top: 0; bottom: 0;
  border-radius: 5px;
  background: linear-gradient(90deg, var(--accent), var(--good));
  /* Adjust gradient based on pace:
     on-pace → accent → good
     close    → accent → warn
     off-pace → accent → bad */
}
.sp-progress-tick {
  position: absolute;
  top: 0; bottom: 0;
  width: 2px;
  background: rgba(240,237,248,.7);
  /* left: = (line_value / total_possible) * 100% */
}

.sp-progress-stats {
  display: flex;
  justify-content: space-between;
  margin-top: 6px;
  font: 500 12px/16px var(--num);
  color: var(--fg2);
}
.sp-cur { color: var(--accent); }
.sp-line-val { color: var(--warn); }
.sp-need { }
.sp-need.good { color: var(--good); }
.sp-need.close { color: var(--warn); }
.sp-need.bad   { color: var(--bad); }

/* Pace badge */
.sp-pace-badge {
  font: 600 11px/15px var(--body);
  letter-spacing: .04em;
}
.sp-pace-badge.on-pace { color: var(--good); }
.sp-pace-badge.close   { color: var(--warn); }
.sp-pace-badge.off     { color: var(--bad); }
```

---

## Change 6 — Persistent Bet Strip

**What:** A fixed strip above the bottom of the viewport. Always visible. Shows "Bet on Hard Rock (N)" where N = number of picks in slip. When N = 0, strip is hidden or shows "0 picks selected."

**HTML (outside scroll container, fixed to bottom):**
```html
<div class="bet-strip" id="betStrip">
  <span class="bet-strip-label">
    Bet slip
    <span class="bet-strip-cnt" id="betStripCnt">2</span>
  </span>
  <button class="bet-strip-btn" id="betStripBtn">
    Bet on Hard Rock →
  </button>
</div>
```

**CSS:**
```css
.bet-strip {
  position: fixed;
  bottom: 0;
  left: 64px;        /* offset by rail width */
  right: 0;
  height: 60px;
  background: linear-gradient(var(--surface), #1A163A);
  border-top: 1px solid rgba(232,24,122,.3);
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 0 14px 8px;
  z-index: 50;
}
/* Hidden when slip is empty */
.bet-strip.empty { display: none; }

.bet-strip-label {
  flex: 1;
  font: 600 13px/17px var(--body);
  color: var(--fg2);
}
.bet-strip-cnt {
  display: inline-block;
  background: var(--primary);
  color: #fff;
  font: 700 11px/15px var(--num);
  border-radius: 10px;
  padding: 1px 6px;
  margin-left: 4px;
}
.bet-strip-btn {
  padding: 9px 18px;
  border-radius: 7px;
  background: var(--primary);
  border: 0;
  color: #fff;
  font: 700 14px/18px var(--body);
  cursor: pointer;
  min-height: 44px;
}

/* Content area padding-bottom to clear the strip */
.content-area {
  padding-bottom: 68px;
}
```

**JS (minimal):**
```js
// Update strip count whenever slip changes
function updateBetStrip() {
  const cnt = S.betSlip.length;
  const strip = document.getElementById('betStrip');
  document.getElementById('betStripCnt').textContent = cnt;
  strip.classList.toggle('empty', cnt === 0);
}
// Call updateBetStrip() wherever betSlip is modified
```

---

## Change 7 — Desktop Two-Panel Layout (1024px+)

**What:** At ≥1024px viewport width, show a two-column layout: left panel (pick list / player list, ~300px) + right panel (selected pick detail / player detail, flex: 1). No drill-down navigation — both panels visible simultaneously.

**CSS:**
```css
@media (min-width: 1024px) {
  /* App body becomes a two-panel flex row */
  .app-body {
    display: flex;
    flex-direction: row;
    height: 100vh;    /* or 100dvh */
  }

  /* Rail stays as-is (64px fixed column) */
  #tabs { position: sticky; top: 0; height: 100vh; }

  /* Left panel: pick list / player list */
  .panel-left {
    width: 320px;
    min-width: 240px;
    max-width: 400px;
    border-right: 1px solid var(--line);
    overflow-y: auto;
    flex-shrink: 0;
  }

  /* Right panel: selected pick detail or player detail */
  .panel-right {
    flex: 1;
    overflow-y: auto;
    padding: 24px 32px;
  }

  /* On mobile, .panel-right is hidden; on desktop both show */
  .panel-right.hidden-mobile { display: flex; }

  /* Stat cards in left panel: smaller at desktop */
  @media (min-width: 1024px) {
    .stat-pick { margin-bottom: 8px; border-radius: 8px; }
    .sp-conf-pct { font-size: 20px; }
    .sp-bars { height: 44px; }
  }

  /* Right panel: player/pick detail — full player history chart,
     extended book comparison, full stat breakdown */
  .detail-panel-header { ... }
  .detail-panel-chart   { ... }   /* larger chart, more data points */
  .detail-panel-books   { ... }   /* full book comparison table */
}
```

**Interaction pattern at 1024px+:**
- Click a pick card in left panel → right panel shows full player detail (expanded history chart, all books, game log)
- Left panel pick card shows selected state (border, background tint)
- Right panel default state (no pick selected): "Select a pick to see full analysis" placeholder

---

## Bar Chart Height Calculation Reference

The existing `.phf-*` / player history chart in `index.html` uses similar logic. For the new `.sp-bars` charts:

```js
function calcBarHeights(values, lineValue) {
  const maxVal = Math.max(...values, lineValue * 1.4); // give headroom above line
  const floor = 5; // minimum visible bar height %
  return values.map(v => ({
    height: Math.max(floor, Math.round((v / maxVal) * 85)),
    hit: v >= lineValue,
    value: v
  }));
}
// lineBottom % = Math.round((lineValue / maxVal) * 85)
```

---

## Implementation Order

| Week | Changes |
|---|---|
| Week 1 | Change 1 (mascot), Change 2 (header), Change 3 (rail + logo) |
| Week 2 | Change 4 (stat cards) — largest change, full visual regression |
| Week 2–3 | Change 5 (live tracks), Change 6 (bet strip) |
| Week 3 | Change 7 (desktop two-panel) |
| QA | QA sign-off at 380px, 768px, 1024px, 1440px |

---

## Files Touched

| File | Changes |
|---|---|
| `index.html` | All changes above — CSS + HTML only |
| `index.html` JS | Small additions: `updateBetStrip()`, bar height calculation |

**Files NOT touched:** `sports/*/`, `*.py`, `*.json`, `*.yml`, GitHub Actions.

---

## QA Checkpoints

| Checkpoint | What to verify |
|---|---|
| 380px | No mascot, header fits in 48px, rail fits in 64px with labels readable, stat cards full-width, bet strip above keyboard |
| 768px | Same as 380px — no desktop layout kicks in yet |
| 1024px | Two-panel visible, both panels scrollable, pick selection highlights left and loads right |
| 1440px | Two-panel fills viewport, no dead space, right panel expands gracefully |

---

*Spec by UX Expert · Hot Prop Homies · December 2026*  
*Build by Engineer · QA sign-off required before ship*
