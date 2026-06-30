# SimCore — One-Pager Landing Site: Build Plan

## Concept

**Product name:** SimCore  
**Tagline:** *Train on the machine. Not on a manual.*  
**Stack:** Plain HTML/CSS/JS — zero frameworks, Vercel static deployment

---

## Visual Direction

Dark theme. Near-black background (`#0a0a0f`). Single accent color: electric blue (`#4F8EF7`).  
Typography: Inter (already used in the simulations).  
Aesthetic: aerospace / deep-tech — clean grid lines, subtle glow effects, no stock photos.

---

## One-Pager Sections (top → bottom)

### 1. Nav (sticky, minimal)
- Logo: `SimCore` wordmark
- One CTA button: `Book a Demo`

### 2. Hero
- Full-viewport dark section
- Large headline: *"Train on the machine. Not on a manual."*
- Sub-headline: one sentence explaining the value prop
- Two CTA buttons: `Explore Drone Sim` / `Explore SMT Sim` → scroll to section 4
- Background: subtle animated particle grid (CSS only, no lib)

### 3. Problem → Solution (3-column cards)
- Pain: *"PDF manuals. Hundreds of pages. Zero retention."*
- Pain: *"Classroom training. Expensive. Hard to scale."*
- Pain: *"Mistakes on real machines. Dangerous. Costly."*
- Arrow / divider → Solution headline: *"Interactive 3D simulations your team can explore from day one."*

### 4. Simulations Showcase
- Two full-width iframe embeds, side by side on desktop / stacked on mobile
- Each with a label card above: `UAV / Drone` and `SMT Chip Manufacturing`
- Iframes point to the two HTML files (served as static assets)
- "Click to explore" overlay that fades on first interaction

### 5. Who It's For (target audiences)
- 3 pills/cards: `Industrial Manufacturers` / `Defense & Aerospace` / `R&D & Product Teams`
- One short sentence per card explaining the fit

### 6. How It Works (numbered steps)
1. We map your machine or system
2. We build the 3D interactive simulation
3. Your team trains — anywhere, anytime

### 7. Social Proof (placeholder)
- 3 quote cards — placeholder text, styled for real testimonials later

### 8. CTA Banner
- Dark-to-blue gradient strip
- *"Ready to replace the manual?"*
- `Book a Demo` button

### 9. Footer
- Logo, tagline, email placeholder
- Copyright

---

## File Structure

```
/
├── index.html          ← the one-pager
├── simulations/
│   ├── drone.html      ← copy of LetsAI Drone Explorer v2.html
│   └── smt.html        ← copy of LetsAI SMT Machine Explorer.html
└── vercel.json         ← routing config
```

---

## Vercel Deployment

- Static site — no build step needed
- `vercel.json` with rewrites so `/simulations/drone` and `/simulations/smt` resolve correctly
- Deploy via Vercel MCP after build is confirmed locally

---

## What I Need from You Before Building

Nothing — ready to proceed on your approval of this plan.
