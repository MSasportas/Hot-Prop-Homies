# Design Decisions — Hot Prop Homies (Documented)
**Source:** Code analysis + live inspection  
**Purpose:** Record notable design decisions so future changes understand the original intent

---

## Decision 001: Side Rail Navigation (not bottom tab bar)

**What:** Navigation is a fixed left side rail (~52–60px wide) rather than a mobile bottom tab bar.

**Why it makes sense:** A side rail preserves the full vertical height for content. Bottom tab bars consume 50–60px of the bottom viewport, which is doubly impactful when combined with iOS safe area insets. For a data-dense app, every pixel of vertical height matters.

**Trade-off:** Side rails are less discoverable on mobile than bottom tab bars. Users accustomed to Instagram/Twitter expect bottom navigation. The active label below the icon only appears when active, so inactive tabs are icon-only.

---

## Decision 002: Flame Night Dark Theme Always-On

**What:** The app uses a single dark theme (Flame Night) with no light mode toggle.

**Why it makes sense:** Matt uses the app at night, before or during games. Dark themes reduce eye strain in low-light environments and work well in sports venues. Maintaining a single theme reduces testing surface and design complexity.

**Trade-off:** Users who prefer light mode have no option. A "Flame Day" (light theme) was referenced in product spec but was removed from the current implementation.

---

## Decision 003: Combined NBA + NHL in One Page

**What:** Both sports are served from the same `index.html` with a sport switcher (All / NBA / NHL) in the header.

**Why it makes sense:** Matt bets both sports. Having a single URL/app reduces friction. The sport switcher persists in localStorage so the page remembers his last preference.

**Trade-off:** Every tab now carries the sport switcher even when it's not contextually meaningful (Record, Info). The header is more complex with the switcher present.

---

## Decision 004: 2-Column Pick Grid

**What:** Pick tiles on the Picks tab use `grid-template-columns: repeat(2, minmax(0, 1fr))` — a default two-column layout.

**Why it makes sense:** At 380px with 14px gutters, each column is ~159px. This allows 2 picks above the fold and communicates that there are more picks below. It also mirrors the visual language of card-based interfaces (DraftKings, PrizePicks).

**Trade-off:** Very small screens or large pick counts make the grid feel cramped. Long player names truncate. Single picks show as half-width, which looks odd. The tap target for price info is tight.

---

## Decision 005: Mascot Hero Above Header

**What:** An 88px mascot PNG with a flame-pulse animation appears above the sticky header on page load. It scrolls away on first scroll.

**Why it makes sense:** Branding moment on first open. The mascot (flame-character) establishes the app's personality. The animation is a "living logo" that sets the premium feel.

**Trade-off:** Consumes ~100px of the first viewport impression. On a pick-heavy night when Matt wants to quickly check picks, this decoration delays time-to-data. This is the most impactful negative finding in the audit.

---

## Decision 006: Expand-In-Place Pick Tiles

**What:** Tapping a pick tile expands it in-place (`.tile.open` → `.tile.wide`, grid-column 1/-1) showing the edge meter, odds detail, reason, and HR bet link.

**Why it makes sense:** Avoids a full-page navigation transition. The picks grid stays visible (other tiles dimmed to .6 opacity around the open tile). No "back" button needed.

**Trade-off:** When many picks are open the grid flow gets complex. The expanded tile covers adjacent tiles visually. On mobile, the expanded tile can be very long, pushing other picks far below.

---

## Decision 007: Status Freshness Row as Tap Target

**What:** The status/update row (`.rowbtn`) at the top of each tab is a 44px tap target that opens the Info tab on press.

**Why it makes sense:** Surfaces freshness information ("Updated 9:30 PM") while giving a shortcut to the Info/status tab. Keeps the main content area free from status banners.

**Trade-off:** The tap affordance is subtle — a small chevron on the right. Many users won't know it's tappable.

---

## Decision 008: Minimal Bet Slip

**What:** The slip bar (`.slipbar`) appears as a fixed bottom overlay only when picks are selected. It contains a pick count, warning, DraftKings link (convenience), and Hard Rock CTA button.

**Why it makes sense:** Matt bets on Hard Rock Florida only. The slip is the final step — a prominent button that surfaces only when needed. DraftKings link is a convenience for research, not a primary CTA.

**Trade-off:** The slip could be richer (show individual picks, let Matt review before tapping HR). Currently it's minimal — just a count and a button.

---

## Decision 009: Lab Tab in Main Navigation

**What:** Research/lab experiments ("paper tests") are shown in the main navigation as the "Lab" tab (flask icon).

**Why it makes sense:** Matt and the team want visibility into research without opening a separate admin interface. The lab experiments inform what might become real pick rules.

**Trade-off:** A casual bettor opening the app to check picks sees Lab content in the navigation alongside Picks and Live. This creates information architecture confusion — the Lab is internal research, not a user-facing feature.

---

## Decision 010: 44px Minimum Tap Targets

**What:** All interactive elements use `min-height: 44px` (Apple HIG minimum) even when their visible size is smaller.

**Why it makes sense:** Reduces touch target errors on mobile. Important for a betting app where selecting the wrong pick has real financial consequences.

**Trade-off:** Some label+button pairings look visually smaller than they are (the O/U buttons in player cards appear as 44×44 squares but have thin visible borders), creating a slight disconnect between perceived and actual tap area.

---

## Decision 011: IBM Plex Mono for Numbers

**What:** All numerical data (prices, odds, stats) uses IBM Plex Mono (the `--num` font family).

**Why it makes sense:** Monospace fonts tabularize numbers — columns of prices align perfectly, odds comparisons read cleanly. IBM Plex Mono is a premium, technically precise typeface that communicates data authority.

**Trade-off:** Mixing IBM Plex Sans (body) and IBM Plex Mono (numbers) on the same line creates subtle rhythm breaks. The two fonts don't share identical cap heights, causing vertical alignment issues in some compound labels.

---

## Decision 012: Orbitron for Headings

**What:** Section headers, the wordmark, and the tab cap labels use Orbitron — a geometric, futuristic display font.

**Why it makes sense:** Orbitron is distinctive and unique to Hot Prop Homies. No other major sports app uses it. It signals "tech" and "precision" — appropriate for an algorithmic picks app.

**Trade-off:** Orbitron is very wide. At small sizes (the 11px tab cap labels) it becomes very tight. At large sizes it demands significant horizontal space. The `.wordmark` at 18px/900 weight works well; at smaller sizes the font loses its character.
