# Francis Dogani — UGC Portfolio

Single-page portfolio for Francis Dogani, professional basketball player and UGC creator.

## Build

```bash
python3 build.py
```

Inlines everything in `assets/` into a self-contained `index.html`. No dependencies.

- `template.html` — source of truth (markup, CSS, copy)
- `index.html` — build output, do not edit by hand
- `CLAUDE.md` — full context and constraints

## Deploy

Deployed via Vercel, connected to the `main` branch. Pushing to `main` triggers a production deploy — no build command or output directory needed, it's a static `index.html` at the repo root.
