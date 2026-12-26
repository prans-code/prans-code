# Handover: Prangon's GitHub profile page

This repository is the page people see at github.com/prans-code. GitHub shows `README.md` there.
Last updated: 26 December 2026.

## How it fits together

| File | What it does |
|---|---|
| `README.md` | The page: banner, introduction, contact badges, project cards, interests |
| `projects.json` | The words, pictures and order of the nine project cards. **Edit this to change a card** |
| `scripts/build_projects.py` | Builds the cards from `projects.json`, between the PROJECTS markers in `README.md` |
| `.github/workflows/projects-table.yml` | Runs that script every day, and after a change to `projects.json` or the script |
| `assets/` | The pictures on the page |
| `design/` | What the pictures are made from: `make_art.py`, `render.mjs`, `shrink.py` and the screenshots in `shots/` |

## The design

- A climbing route that is also a line chart. The nine holds are the nine projects, in page order, and each card has the colour of its hold.
- Every card opens with the question the project answers.
- Lime `#C6FF00`, ink `#111210` and paper `#F5F5EF`, with Fraunces and Inter, to match the dashboards.
- The banner has four versions: light and dark, wide and phone. It draws itself once when the page opens, and stays still for people who ask their device for less motion.

## Common changes

- **Words on a card:** edit `projects.json` on GitHub. The page follows within a few minutes.
- **A new or removed project:** edit `projects.json`, then change `HOLDS` in `design/make_art.py` so the banner has the right number of holds, and redraw. The introduction also says "nine" and "seven".
- **Redraw the pictures** (needs Python with `uharfbuzz`, `fonttools` and `pillow`, and Node with `@resvg/resvg-js`):

  ```bash
  python design/make_art.py --fonts FOLDER
  node design/render.mjs
  python design/shrink.py
  ```

  `FOLDER` holds `Fraunces.ttf` (the variable font from Google Fonts), `Inter-Medium.otf`, `Inter-SemiBold.otf` and `Inter-Bold.otf`.

## Decisions

- Send links to the app only, not its code, so nothing breaks if that repository goes private.
- If any repository goes private, the daily run removes its code link and keeps the app link.
- If GitHub can't be reached, the daily run changes nothing.
- YouTube Autopilot, TripMate and GRE Practice Centre are credited as shared work.
- The pictures for Glance and YouTube Autopilot are drawings, because there is no public screenshot. The figures in the Glance drawing are examples.
- The "top languages" picture was taken out: it came from an outside service and no longer loaded.

## Next steps

- Replace the Glance drawing with a real screenshot (`assets/glance.png`, 1200 by 600).
- Take the dashboard screenshots again when a dashboard's look changes.
