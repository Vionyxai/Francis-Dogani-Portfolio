# CLAUDE.md — Francis Dogani UGC Portfolio

## What this is

A single-page UGC portfolio for **Francis Dogani** — professional basketball player and UGC creator. It exists for one job: he sends the link to marketing agencies (currently Ki Marketing) and they decide to hire him. Everything on the page serves that.

**This is a finished, approved page.** Your job is to build it and deploy it — not to redesign it, "improve" the copy, or restructure it. If you think something should change, say so and wait for a human. Do not change it on your own initiative.

---

## CONFIG

```
REPO:     francis-dogani-portfolio
OWNER:    resolve from `gh auth status` (the authenticated account)
BRANCH:   main
HOST:     GitHub Pages
DOMAIN:   (none yet)
```

The repo name is `francis-dogani-portfolio`. Resolve the owner from the authenticated GitHub account rather than guessing at a username.

If the repo doesn't exist yet, create it and push:

```bash
gh repo create francis-dogani-portfolio --public --source=. --remote=origin --push
```

If it already exists, just add the remote and push to `main`. Either way, **confirm with the human before force-pushing over anything that's already there.**

---

## File structure

```
.
├── CLAUDE.md         # this file
├── build.py          # inlines assets into index.html — the only build step
├── template.html     # the source of truth for markup, CSS, and copy
├── index.html        # BUILD OUTPUT — never edit by hand
└── assets/           # source images (15 files)
```

### How the build works

`template.html` contains `{{TOKEN}}` placeholders. `build.py` swaps each one for a base64 data URI of the matching file in `assets/`, runs sanity checks, and writes `index.html`.

```bash
python3 build.py
```

No dependencies, no node, no bundler. Python 3 only.

**Why single-file:** the page renders with zero external image requests. If an image 404s or a CDN hiccups, an agency sees a broken page and moves on. Everything is inlined deliberately. The only external requests are Google Fonts (Anton, Archivo, IBM Plex Mono) — that's acceptable, since the page degrades gracefully to system fonts.

**Never hand-edit `index.html`.** It's generated. Edit `template.html`, then rebuild. If `index.html` and `template.html` ever disagree, `template.html` wins.

`build.py` aborts if any check fails. A failed check means something broke — do not deploy, fix it first.

---

## Content that must not change without a human saying so

These were chosen by Francis himself. Not suggestions, not drafts.

**Video card labels — exact strings:**

| Label | Links to |
|---|---|
| Talking Head | `instagram.com/reel/DVlO_akjObc/` |
| Kyrie AI | `instagram.com/reel/DacTARwtkw1/` |
| Storytelling | `instagram.com/reel/DVqVYAdlzHB/` |
| Fitness | `instagram.com/reel/DWKt-BpjS54/` |
| Basketball That Does Well | `instagram.com/reel/DVc_AXSDLlC/` |
| Saphe Clothing | `instagram.com/p/DaBJo3ZmthU/` |

"Basketball That Does Well" is his wording. Do not "fix" it.

**The Saphe card is different on purpose.** It's a still post, not a Reel, so it has no play button — it uses a "View post" pill instead. The other five keep their play buttons. That contrast tells a viewer which is which. Don't normalize them.

Note the Saphe post lives on the brand's account (`@_saphe_`), not Francis's. That's intentional — it shows a brand posting his content.

**Contact details:**
- Email: `FrancisDogani0@gmail.com`
- Instagram: `@_francis0_` (with leading and trailing underscores — an old draft said `@franchisefrancis`; that is wrong and must never come back)
- Location: `California, USA / Abroad`

**Stats bar** — Francis confirmed these are real. Don't round, embellish, or drop them:
- 950K — Organic views in a month
- 300+ — Followers gained / mo
- Pro — Basketball player
- 4 — Brand collaborations

**Collaborations:** Liftoff, Kyrie AI, Blueprints Basketball, Saphe Clothing. Section is titled "Selected Collaborations" deliberately — not "Brand Partnerships" — because not all were paid. Keep it.

**The jump shot photo** (`life_jumpshot.jpg`) carries a Thailand Global Basketball League watermark. It stays. It's a real league photo and it's the proof behind the "professional basketball player" claim.

---

## Design constraints

- **Mobile-first.** Agencies open this on a phone. Check every change at 390px wide before anything else.
- Dark background (`--ink: #0e0d0b`), orange accent (`--orange: #f26b1d`), chalk text. Basketball-court visual language: the hero headshot sits inside a free-throw lane frame, the stats bar is a scoreboard.
- Type: Anton (display), Archivo (body), IBM Plex Mono (labels).
- Grids: content 2×3 mobile / 3×2 desktop. Collaborations 2×2 / 4-across. Lifestyle 2×2 / 4-across.
- No frameworks, no build tooling, no JS beyond the small IntersectionObserver scroll-reveal. Keep it that way.
- `prefers-reduced-motion` is respected. Don't add animation that ignores it.

---

## Deploy

### GitHub Pages (default)

```bash
git add -A
git commit -m "Build portfolio"
git push origin main
```

Then: repo → Settings → Pages → Source: `main` branch, `/ (root)`. Live at `https://<owner>.github.io/francis-dogani-portfolio/` in a minute or two.

That can also be done from the CLI:

```bash
gh api -X POST repos/<owner>/francis-dogani-portfolio/pages \
  -f "source[branch]=main" -f "source[path]=/"
```

Pages serves `index.html` at the root automatically. Nothing else is needed — no workflow file, no Jekyll config. If Jekyll causes trouble, add an empty `.nojekyll` at the root.

### Vercel (alternative)

Import the repo, framework preset **Other**, no build command, output directory `.`. It serves `index.html` directly.

### Before every deploy

1. Run `python3 build.py` and confirm all checks print OK.
2. Open `index.html` in a browser at phone width. Click through all six cards — each must open the right Instagram post in a new tab.
3. Commit both `template.html` and the rebuilt `index.html`.

Do not commit an `index.html` that wasn't produced by the current `template.html` + `assets/`.

---

## Common tasks

**Swap a video or thumbnail:** drop the new image in `assets/`, update the filename in the `ASSETS` dict in `build.py`, update the `href` and label in `template.html`, rebuild. Thumbnails are 9:16 (540×960). Lifestyle photos are 3:4 (600×800).

**Add a video card:** copy an existing `<a class="vcard">` block in `template.html`, give it a new `{{TOKEN}}`, add the token to `ASSETS` in `build.py`, and update the check count in `CHECKS` from 6 to 7. Keep the grid to a multiple that doesn't leave an orphan card in the last row.

**Add a domain:** add a `CNAME` file at the repo root containing the bare domain, then point DNS at GitHub Pages.

---

## Things that will get this page thrown out

- A broken Instagram link. Agencies click one, it 404s, they're gone.
- The wrong Instagram handle. `@_francis0_`, always.
- Inflated or invented stats.
- A slow page. It's ~1MB fully inlined — that's the ceiling. If you add images, compress them (`quality=72–82`, progressive) and keep the total under about 1.5MB.
- AI-sounding copy. The current voice is his. Don't rewrite it into marketing filler.
