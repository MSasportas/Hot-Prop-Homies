# Design System — Hot Prop Homies (Current State)
**Documented:** Dec 2026  
**Source:** `index.html` CSS analysis + live browser inspection

---

## Color Tokens

### Flame Night (always-dark theme)

| Token | Value | Usage |
|---|---|---|
| `--bg` | `#090812` | Page background, deepest layer |
| `--surface` | `#1A163A` | Cards, tiles, rail, slip bar |
| `--raise` | `#221E42` | Elevated components (meter bg, calendar cells) |
| `--line` | `#2E2850` | Default dividers, card borders |
| `--line2` | `#3D3666` | Secondary dividers, button borders |
| `--fg` | `#F0EDF8` | Primary text |
| `--fg2` | `#C0B8E0` | Secondary text, labels |
| `--muted` | `#9490B8` | Tertiary text, placeholder labels |
| `--accent` | `#17E9FF` | Active state, links, charts, focus rings |
| `--accent-soft` | `rgba(23,233,255,.12)` | Accent backgrounds |
| `--accent-rgb` | `23,233,255` | Used in rgba() constructions |
| `--on-accent` | `#090812` | Text on accent backgrounds |
| `--primary` | `#D6136F` | CTA, pick counter badge, selected state |
| `--on-primary` | `#FFFFFF` | Text on primary |
| `--primary-soft` | `rgba(214,19,111,.16)` | Selected/open tile background |
| `--selected-bg` | `rgba(214,19,111,.16)` | Selected tile background |
| `--selected-text` | `#F060A8` | Text in selected/open tiles |
| `--cta` | `#D6136F` | Call to action (HR bet button) |
| `--good` | `#22C55E` | Win, over-hit, positive |
| `--good-soft` | `rgba(34,197,94,.12)` | Good backgrounds |
| `--good-rgb` | `34,197,94` | rgba() constructions |
| `--warn` | `#FFB800` | Warning, NEW badge, early status |
| `--warn-soft` | `rgba(255,184,0,.12)` | Warning backgrounds |
| `--bad` | `#F43F5E` | Loss, under-hit, negative |
| `--bad-soft` | `rgba(244,63,94,.15)` | Bad backgrounds |
| `--bad-rgb` | `244,63,94` | rgba() constructions |

### My Tracker (purple accent, supplemental)
| Token | Value | Usage |
|---|---|---|
| `--my-edge` | `#8B7CF0` | Dashed borders, add button background |
| `--my-text` | `#B9AEFF` | My Tracker text, links |
| `--my-soft` | `rgba(139,124,240,.14)` | My Tracker card backgrounds |
| `--on-my` | `#090812` | Text on my-edge backgrounds |
| `--bad-text` | `#FF7A93` | Error text in My Tracker |

---

## Typography

### Font Families
| Token | Fonts | Usage |
|---|---|---|
| `--head` | Orbitron, Graduate, Georgia, serif | Headings, wordmark, pick section headers |
| `--num` | IBM Plex Mono, ui-monospace, Menlo | Prices, odds, stats, counts, monospace data |
| `--cond` | IBM Plex Sans, system UI | Player names, labels, most body copy |
| `--body` | IBM Plex Sans, system UI | General body text |

### Type Scale (observed)

| Size | Line height | Usage |
|---|---|---|
| 9px | 11–12px | Chart date labels, bar values (sub-minimum) |
| 10–10.5px | 13–14px | Calendar labels, day-of-week headers |
| 11px | 14–16px | Tags, chips, badge text, metadata |
| 11.5–12px | 15–17px | Secondary labels, status text |
| 12.5–13px | 17–19px | Pick detail body, expanded text, record entries |
| 13.5–14px | 19–20px | Standard body text |
| 15px | 19–20px | Player name in tiles, record entry primary text |
| 16px | 20–22px | Tile last name, section sub-heads |
| 18px | 24px | Live "Tonight" header |
| 20px | 26px | Main h1 header text |
| 21px | 24px | Pick price in tiles (key data point) |
| 26px | 34px | Record unit count |
| 28px | 32px | Lab pipeline numbers |
| 38px | 46px | Record W-L big number |

### Observed Font Weight Usage
- 400: body text, expanded detail, secondary content
- 500: player first name in tile (.fn)
- 600: most UI labels, prices, stat numbers
- 650: emphasized body, pick names
- 700: strong emphasis, badges, sportswear-style caps
- 900: Orbitron wordmark

---

## Spacing & Layout

| Variable | Value | Purpose |
|---|---|---|
| `--w` | `clamp(52px, 14.5vw, 60px)` | Side rail width |
| `--h` | `clamp(50px, 7.2vh, 58px)` | Tab item height |
| `--sab` | `env(safe-area-inset-bottom, 0px)` | iOS bottom bar |
| `--sat` | `env(safe-area-inset-top, 0px)` | iOS notch |
| `--sal` | `env(safe-area-inset-left, 0px)` | Left safe area |

**Content column:** `max-width: 560px`, margin-left = rail width + 14–24px padding  
**Content padding:** `0 14px` horizontal  
**Gap between tiles:** `8px`  
**Section top margin:** `18px`

---

## Component Catalog

### Pick Tile (`.tile`)
State variants: default, `.open` (expanded), `.wide` (full-width), `.late` (too late), `.isnew` (new pick, warn border), `.sel` (selected for slip), `.selmode` (selection mode active)

Sub-elements:
- `.hs` — 26px headshot circle (30px when open)
- `.nm .fn/.ln` — first/last name stacked
- `.bt` — bet description (13.5px mono)
- `.pr` — price (21px mono, main data point)
- `.cv` — hit rate display ("57% over (12/21)")
- `.ft` — footer tag row (status chips, sport badge)
- `.xp` — expanded detail (edge meter, odds, reason, HR link)
- `.stp` — settled state stepper (Early → Lineup → Locked)

### Live Pick Tile (`.lv`)
Extends `.tile` with:
- `.trk2` — progress tracker container
- `.meter` — 96px × 8px progress bar with tick mark
- `.pips` — round dot trail of past games
- `.lvn` — current stat value
- `.lvg` — game context block (score, period)

### Player Card (`.ph-pcard`)
- `.ph-pcard-name` — player name
- `.ph-pcard-badge` — position badge
- `.ph-pcard-line-hero` — large line number (21px mono, accent)
- `.ph-pcard-szn` — season hit rate
- `.ph-mini` — 46px mini bar chart
- `.ph-pcard-btn.over/.under` — O/U selection buttons

### Record Calendar (`.cal`)
7-column CSS grid. Each `.cd` cell:
- Min height 46px
- Background intensity indicates W unit count
- `.wl-sm` — small W-L-U text
- `.u` — unit total
- `.cd.dark` — high-win days get dark text on colored background

### Slip Bar (`.slipbar`)
Fixed bottom bar, slides up from `translateY(100%)`. Contains:
- Pick count + selection warning
- DraftKings link (convenience)
- Hard Rock button (CTA, `--cta` background)

### Side Rail Navigation (`.tabs`)
- Fixed left position, full height
- `.tab` — each item (flex column, icon + label)
- `.tab[aria-current="page"]` — accent color, accent-soft icon bg
- `.rail .ind` — sliding 3px accent indicator bar (animates between tabs)
- Label tooltip shows on hover (desktop only)
- `.tab .cnt` — pink badge with pick count

### Status Row (`.rowbtn`)
- 44px tall, full-width tap target
- `.live` dot indicator (cyan/warn/pink)
- `.statusline` — update text
- Acts as button to open Info tab

### Banners (`.banner`)
- Left-border accent (3px solid, --warn, --accent, or --cta)
- Matching soft background fill
- Icon + text layout

### Filter Chips (`.rf-btn`)
- 32px height pill buttons
- `.rf-btn.on` — selected-bg + selected-text
- Used in Record tab for market/sport filtering

---

## Shared Controls (Dec 10 2026 review fixes)

One system per job. Every page control is built from these; do not add a one-off.

### Scale
- Type: 10 (rail labels and chart numerals only), 11, 12, 13, 14, 16, 18, 20, 26, 38 (Record hero only). Tokens `--fs-10` ... `--fs-38`.
- Radii: 4 `--r-sm` (tags, badges, calendar cells), 8 `--r-md` (buttons, inputs, cards, tiles), 16 `--r-lg` (sheet top corners), 999 pills (chips, switches, count badges), `50%` circles.
- `--head` (Orbitron) only draws text with no digits.
- New tokens: `--scrim`, `--surface-deep`, `--heat-good-1..3`, `--heat-bad-1..3`.

### Components
| Class | Use |
|---|---|
| `.btn` `.primary` `.secondary` `.ghost` (`.block`, `.lg`, `.my`) | 44px min, 8px radius. Pink primary is the one action that places a bet. |
| `.chipx` | Single-select filters and tabs. 44px tap, 36px painted pill; selected = accent fill. |
| `.seg` | Segmented control (sport switch, Live Our Picks / My Tracker, book tabs). `.seg.off` + `aria-disabled` when it does nothing. |
| `.sp-badge` via `sportBadge()` | The only way a sport tag is drawn. 11px, 4px radius, 6px gap after. |
| `.nu` `.nu-s` `.nu-m` `.nu-l` | Units: mono 600, signed, two decimals, `u` suffix (14 / 18 / 26px). |
| `.dir` via `dirTag(side)` | Direction is a word plus an arrow, neutral colour. Green and red are for outcomes. |
| `.px` | Hard Rock price, 18px `--fg`; best price `--good`. Never amber. |
| `.count` | Count badge next to a heading. |
| `.avatar` via `avatar()` | Round, initials when there is no photo or it fails. |

## Motion

| Component | Animation | Duration | Easing |
|---|---|---|---|
| Mascot hero | `flame-pulse` drop-shadow | 2.4s | ease-in-out, infinite |
| Side rail indicator | transform slide | 0.28s | cubic-bezier(.3,.7,.2,1) |
| Tab label tooltip | opacity + translateX | 0.16s / 0.2s | ease / cubic-bezier |
| Slip bar | translateY | 0.18s | ease-out |
| Tile expand/collapse | CSS grid rows | 180ms | ease-out (`lc-grow`) |
| Tile nudge (error) | translateX ±6px | 0.24s | — |
| My Tracker sheet | translateY | 0.26s | cubic-bezier(.2,.8,.2,1) |
| Toast | opacity + translateY | 0.2s | ease-out |
| Lab meter fill | width from 0 | 0.6s | ease-out |
| Lab sparkline draw | clip-path | 0.5s | ease-out |

All animations have `prefers-reduced-motion: reduce` fallbacks (transitions removed, animations disabled).

---

## Icon System

Custom SVG paths drawn for the application, stored inline as the `ICONS` object. All icons are 24×24 viewbox, 1.9px stroke. Rendered via a `makeIcon()` function.

Icons: info, warn, stop, check, ring, lock, right, left, clock, dash, ticket (Picks), pulse (Live), court (Games), ledger (Record), flask (Lab), bulb, ask, next, pass, hq (HQ), sliders, x

---

## Data Sources

| Source | Path | Used by |
|---|---|---|
| NBA slate | `sports/nba/data/slate.json` | Picks, Live, Games |
| NBA gamelogs | `sports/nba/data/gamelogs.json` | Games tab player history |
| NBA line trends | `sports/nba/data/line-trends/*.json` | Player detail line movement |
| NBA rules | `sports/nba/data/rules.json` | Info tab |
| NHL slate | `sports/nhl/data/slate.json` | Picks, Live, Games |
| NHL rules | `sports/nhl/data/rules.json` | Info tab |
| Record (all-sport) | Derived from slates | Record tab |

---

## Responsive Breakpoints

| Breakpoint | Change |
|---|---|
| `< 640px` | Content margin = `var(--w) + 0` (tight) |
| `≥ 640px` | Content margin = `var(--w) + 24px` (more breathing room) |
| `≥ 600px` | My Tracker pick list becomes 2-column grid |

**No breakpoints above 640px.** The app does not adapt above phone width.
