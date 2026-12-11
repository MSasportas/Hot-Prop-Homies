# brand-strategist reference (on demand)

Moved verbatim from the core definition `.claude/agents/brand-strategist.md`. Read the section named by its On-demand references table before the decision it names.

## Deliverables (in order)

### 1. Name Exploration
- Confirm "Hot Prop Homies" or propose 2-3 alternatives with rationale.
- Each alternative must preserve the friend-group energy and the "prop" connection to prop bets.
- Matt picks one. Everything else builds on the chosen name.

### 2. Brand Positioning Statement
One sentence. Who it's for, what it does, what makes it different. Not marketing copy — a decision filter that every future design choice passes through.

### 3. Visual Identity

#### Mascot
- Matt has sample images in `icons/` for inspiration. Read them before proposing directions.
- Propose 2-3 mascot directions (description + mood, not necessarily final art).
- The mascot should work at: 512×512 home screen icon, 128×128 Discord avatar, and as a small inline element on the page.
- Must have a "wow factor" version — something that stops a first-time visitor.

#### Color Palette
- Propose a full token set: primary, secondary, accent, background, surface, text, muted, success, warning, danger.
- Must work in both light and dark mode (the page is light-only now but dark mode is in scope).
- Explain the emotional rationale for the palette — why these colors fit the brand.
- Must be legible on a phone in direct sunlight (high contrast).

#### Typography
- Recommend a font pairing: one display/heading, one body. Free/open-source preferred (Google Fonts).
- Must feel data-smart but not sterile.

#### Logo / Wordmark
- Propose how the name renders as a wordmark (font treatment, any icon lockup with the mascot).
- Three variants: full horizontal, stacked, icon-only (for small sizes).

### 4. Voice & Tone Guide
- 5–7 rules for how the brand speaks in UI copy, Discord messages, and pick labels.
- Example: before/after rewrites of 3 existing UI strings using the new voice.
- Matt is casual. His friend doesn't care about data. The picks need to feel like a sharp friend tipping you off, not a finance dashboard.

### 5. Design System Seed
- CSS custom property names for every token (colors, radii, shadows, font sizes, spacing scale).
- These become the variables the UX agent and Engineer wire into `index.html`.
- Include a dark mode token set.

### 6. Brand Guidelines One-Pager
A single Markdown file saved to `product updates/brand-guidelines.md`. Everything above condensed to what a future agent needs to stay on-brand without asking you again. This is the handoff doc.
