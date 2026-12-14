# buildbelong.org: BuildBelong Culture Kit

Cooperative learning, SEL and classroom culture for grades 6–12.

## How changes go live
- Repo: github.com/dsblocker/BuildBelong.org, branch `main`.
- Hosting: Netlify project **wwwbuildbelong** (dsblocker's team), linked to this repo. Every push to `main` deploys automatically to https://buildbelong.org (www redirects to it).
- Static site, no build step. Netlify publishes the repo root.
- Do the whole job end to end: edit, commit, push to `main`, then confirm the live page returns 200 and shows the change. Don't hand pushing or uploading back to Dan.

## Fonts
- Cafeteria (subheader, CSS `cafeteria`, 700/800) and Trailmade ("Culture Kit" title, CSS `trailmade`) come from the Adobe Fonts web project **BuildBelong Site**: `<link rel="stylesheet" href="https://use.typekit.net/tbd2qwc.css">`. The kit only works on buildbelong.org, www.buildbelong.org, buildbelong.netlify.app, wwwbuildbelong.netlify.app and localhost. Never download or self-host Adobe font files.
- Passion One (headlines) and Rubik (body) load from Google Fonts.

## Brand
- Logo: `img/buildbelong-logo.webp` (master: Drive > BuildBelong Design System > BuildBelong Logo COLOR.png).
- Colors: navy #0b1f5c, blue #1d5bff, sky #3cc6ff, pink #ff4f9a, purple #7b3dff, sun #ffd84d, lilac wash #f6f0ff.
- Midnight Aurora look (chosen 2026-11-25), on a black background (#000) with aurora glows. Text should pop without looking juvenile. Pages still set `color-scheme: light only` and force their own colors so browser dark mode never repaints them.
- Fonts in use: Trailmade with pink/purple layered shadow ("Culture Kit" title, chosen 2026-11-25), Cafeteria (subheader), Rubik (body), Instrument Serif + Unbounded (section headings).
- Hero: logo, "Culture Kit" and tagline sit on top over an aurora glow; the rotating editorial-illustration scenes (img/hero/scene-*.webp, darker neon-lit style) sit BELOW them at full width so text never covers faces (Dan asked for this 2026-11-25). sticky black glass ribbon nav; tabs use realistic black-and-white pencil/ink sketch icons (img/icons/*.webp, 160px, AI-generated in a skilled-artist style with fine lines, shading and paper texture) cropped into 54px round badges with a colored ring. Dan rejected cartoon sketchnotes, colorful icons, coded SVG doodles and silhouettes. Instruction = archery target with arrow; Cooperative Learning = team hands stacked in the middle; Culture = open high-five hand, five fingers spread, small sparks; SEL = teen in a hoodie with both arms up in triumph; Tools = simple closed toolbox with ruler and pencil. Keep icons light and uncluttered (Dan found dark, crowded ones hard to read).
- Hero tagline (Cafeteria subheader): "Where Students Grow, Learn & Thrive" (chosen 2026-11-25).
- Cartoon art follows the BuildBelong cast bible: teens ages 13–17, warm expressions, not juvenile.

## Cooperative Learning section (built 2026-11-28)
- `structures/index.html` is the Cooperative Learning tab: search plus filters over `structures/index.json` (251 structures in 9 categories, numbered 1-251; each item keeps its pre-merge number in `old`).
- `structures/sheet.html?n=N` renders a 2-page letter-size sheet from `structures/data.json`: page 1 has the steps with an illustration slot per step, page 2 is the teacher side. Text auto-scales to fill each page. `?n=all` renders every sheet.
- `handouts/handout-01..70.pdf` are the branded printables; each footer links to its structure sheet. `_layers.html` + `_an.json` are the build inputs for the header/shadow layers.

## Cooperative Learning tab rebuild (2026-12-12)
- `structures/index.html` is now the full hub (hash routes): #home overview, #library, #collections / #collection-N, #skills (Skill finder with hover-to-enlarge photo peek), #printables, #slide-decks / #deck-N, #s-N structure pages. It reads `data.json` (content) and `site.json` (categories, collection blurbs, skill columns, handout list, starters/hero/stack picks, `photos` = structure numbers that have a photo, `steps` = structures with step photos). `sheet.html` print sheets are unchanged.
- Photos: Dan's photoreal Canva prompt (cinematic neon-lit teens, LANDSCAPE_4_3). Files `structures/img/s/NNN.webp` (1200x900) + `NNN-t.webp` (400x300), numbered by the NEW 1-251 numbers. A structure with no photo yet shows a branded numbered tile, so add a number to `site.json` `photos` only when its files exist.
- Printables in this tab: `structures/img/h01..70.jpg` previews, `structures/img/mat_*.jpg`, `structures/print/team-mat-*.pdf`; handout buttons open `../handouts/handout-NN.pdf`.
- Status 2026-12-12: all 251 structure photos live; step storyboards (img/st/NNN-i.webp, 1200x900) live for 73, 32, 99, 120, 125, 233. To add a storyboard: make one photo per step, set `stepimg[N]` to the step count and add N to `steps` in site.json.

## Slide-deck template: deck #73 is the model (Dan, 2026-12-14)
Dan wants every structure's slide deck built from `structures/decks/073/index.html` (Think-Pair-Share & Think-Pair-Square). Copy its structure, CSS and JS; swap content, colors per step and photos. Decisions to carry into every deck:
- **Title slide:** goal box label is "🎯 **The Goal:**" (never "Today's goal").
- **How it works slide:** heading only, no "say it with me!" tagline. Cards are teacher-revealed one at a time (click on slide, → / Space / PageDown / ▶ button; ← hides the last card); a faint "Click or press → to reveal the next step" hint shows until all cards are in; returning from a later slide shows all cards without animation. Cards pop in with the `pop` keyframe. No 👯 emoji (partner card uses 🤝).
- **Prompt is for the back row:** the step where students first think about the prompt makes the prompt the hero: big editable `<textarea class="pIn">` card labeled "💬 THINK ABOUT THIS", Rubik 800, auto-fits from 4.4u down to 1.8u (`fitP`). It shares `localStorage` with the 💬 Question button and the `.q` bar on later step slides, so typing it once carries through the deck. Use a deck-specific key (`bbNNq`).
- **Think-style layout:** one header row = Step badge + big title + subtitle + mini timer at right; below, a 28u left column (smaller photo, then the rule pills stacked vertically) and the prompt card filling the right.
- **Timers:** slides show only the countdown (`.tface` ring + digits; click to start/pause; status line + small "⏱ Set timer" button). Presets, Start, Reset and +15s live in the shared `#tdlg` popup; Start closes it. `.timer.mini` is the compact pill version for header rows. Space/R shortcuts skip textareas; Esc closes the popup.
- After pushing, the hub's deck iframe may show a cached copy: reload it with a `?v=` query to check.
- **Decks built:** #73 Think-Pair-Share, #32 RoundRobin, #99 StandUp–HandUp–PairUp, #120 Numbered Heads Together, #125 Quiz-Quiz-Trade, #233 Jigsaw (2026-12-14). Copy the newest deck as the starting point: it has the generic reveal code. Register each new deck in `site.json` `decks` ("N": "decks/NNN/") and list its slides in `deckSlides` (the hub's "In this deck" panel reads it). Step photos come from `img/st/NNN-i.webp` when a storyboard exists.
- **Turn tracker (from #32):** `<div class="card timer turns" data-turns="4">` gives seat bubbles 1–4, a per-turn countdown that dings and passes clockwise on its own, a "⏭ Next turn" button, clickable seats, a lap counter, and "↻ Another lap" when the lap ends. Reuse it for any structure where teammates take timed turns.
- **Reveal anything (from #99):** put `data-build` on any container and its children reveal one per click/→ (generic `BS`/`shown` arrays). Add `data-auto="1"` on the slide to auto-start its timer when the last child appears. `data-done="…"` on a timer replaces "⏰ Time’s up!" (e.g. "🙋 Still looking? Hands up!").
- **No think step?** The big prompt goes on the slide where students first talk (#99: Step 4 Pair task, labeled "💬 TALK ABOUT THIS"). Dan approved this.
- **Number caller + Show me flash (from #120):** `.caller` card with a giant number, fair rotation (shuffled bag, no repeats until all numbers are called, never the same number twice in a row), tally and reset; Space calls a number on that slide. A timer with `data-flash="1"` ends in a full-screen "SHOW ME!" overlay (`showMe()`), also on a "🪧 Show me now!" button. Reuse it for any structure that calls a student number or uses a simultaneous reveal.
- **Round Runner (from #125):** `.timer.runner` is a phase sequencer for repeating rounds (Pair up 10s → A quizzes B → B quizzes A → Trade 5s). It auto-advances with a ding, swaps the slide title, instruction and step photo per phase, lights the matching chip in `#rnStrip`, counts "Round X of N", has ⏭ Skip, and ends with "Game over!" + bell. The shared timer popup gains a Rounds stepper (`#tRndRow`) for it; presets set quiz time per partner. Adapt the `PH` array for any structure built on repeating timed rounds (e.g. Inside-Outside Circle, Mix-Pair-Share). Structures with no shared prompt use the prompt card as "📚 TODAY’S TOPIC" and the footer button reads "📚 Topic".
- **Pieces (from #233 Jigsaw):** the teacher names 4 or 5 color-coded pieces on one slide (`#pzGrid`, saved in `localStorage` `bb233p`); `paintPieces()` feeds them into table signs (`.signs`), tap-to-check tiles (`#checks`) and a turn tracker with `data-pieces="1"` (seats colored per piece, status says "<piece> expert is teaching", 4/5 seats follow the piece count). Reuse it for any structure split into named segments, roles or stations.
