# XRP Python Curriculum — Website Project

Context for anyone (human or AI) continuing work on this site. This is a
Docusaurus web version of Brad's XRP Python curriculum, styled like the
VEX STEM Labs lessons. **Read this first before making changes.**

**This repo is `LearningPython` — the website only.** It was split out of the
`IntroToPython` repo on 2026-09-18, carrying its full history with it (§16). The
source curriculum it was converted from still lives in `IntroToPython`.

---

## 1. What this project is

Turn the existing markdown curriculum (the separate `IntroToPython` repo — see §2)
into a browsable, VEX STEM Labs-style **website**: multi-page lessons with a sidebar,
prev/next navigation, embedded videos and graphics, interactive knowledge
checks, and a teacher-notes toggle.

- **Reference we're matching:** VEX AIR virtual-flight curriculum on
  education.vex.com (clean layout, teacher-notes switch, knowledge checks,
  media-rich lessons).
- **Audience:** high school students (no prior programming); teachers use the
  same pages with teacher-only notes toggled on.
- **Status (current, 2026-10-15):** **ALL SIX MODULES ARE BUILT.** Module 1 (13:
  kickoff lesson-00-what-is-a-robot + lessons 1–12), Module 2 (11: overview + lessons
  1–10), Module 3 (5: overview + lessons 1–4), Module 4 (7: overview + lessons 1–6),
  Module 5 (8: overview + lessons 1–7, BFS pathfinding; was 1–9 until the 2026-12-09
  three-lesson rework), Module 6 (6: overview + lessons 1–5, Dijkstra, optional) — 45
  numbered lessons + 5 overviews = 50 pages
  (the 2-0, 3-0 and 5-0 overviews were added 2026-11-05). Site builds clean (`npm run build`).
  `docs/module-01-driving/lesson-01-meet-the-xrp.mdx` is the canonical template.
- **Evaluation pass in progress (Brad, since 2026-09-15).** Conversion is done;
  the work now is Brad reading lessons and correcting them. **Module 1 lessons 0–6
  have been through it** (see §9 for every rule that came out of it): Lesson 0
  written and fully illustrated, Lesson 1 given the parts diagram + Bluetooth,
  Lesson 2 rebuilt for discovery learning, Lessons 3–5 renamed and re-shot,
  Lesson 6 rebuilt from Brad's motor deck and re-framed. **Lessons 7–11 and
  Modules 2–5 have NOT been reviewed yet** — expect the same kinds of correction
  there, and apply §9's rules pre-emptively when touching them.
- **Blockly vs. Python by module:** Module 1 is the Blockly→Python arc (lessons
  1–7 are Blockly; 8–11 are Python, though L8 and L9 each still show one block
  figure as the bridge). **Module 2 onward is
  all Python** — plain ```python code blocks, no block images. Handy: the
  block-screenshot workflow (§6) only matters for Module 1.

## 2. Source content (what we convert from)

The curriculum content lives in a **separate repo**, `IntroToPython` — on Brad's
machine at `/Users/bradmiller/GitHub/IntroToPython`, and on GitHub at
`bradamiller/IntroToPython`. It is NOT a parent directory of this repo any more
(it was until the 2026-09-18 split, which is why older notes say `../`). A cloud
sandbox holds a copy of THIS repo only, so reach the source through the device
bridge (§13) — it has to be a connected folder before you can read it:

- `<IntroToPython>/module-01-driving/` … `<IntroToPython>/module-06-dijkstra/` (Module 5 is `module-05-pathfinding/` since 2026-10-14), each with:
  - `lessons/NN-*.md` — teacher lesson plans (objectives, key concepts, lesson flow, exercises, misconceptions, assessment)
  - `worksheets/NN-*.md` — student worksheets (great source for knowledge-check questions)
  - `code/starter/` and `code/solutions/` — Python/Blockly code
  - `slides/` — slide outlines + generated .pptx

**Content model (important):** we picked the **VEX model** — merge the teacher
lesson plan and the student worksheet into **one student-facing lesson page**,
and put teacher-only material (timing, setup tips, differentiation, assessment)
into `<TeacherNote>` boxes that only show when teacher mode is on. See
`docs/module-01-driving/lesson-01-meet-the-xrp.mdx` for the worked example —
copy its structure for new lessons.

## 3. Tech stack & layout

Docusaurus (classic preset, JavaScript). Docs are served at the site root
(`routeBasePath: '/'`).

```
LearningPython/                            # repo root — the site itself
├── docs/
│   ├── index.mdx                         # welcome / landing page (slug: /)
│   ├── module-01-driving/                # lesson-00 kickoff + 11 lessons (Blockly→Python) — DONE
│   │   └── lesson-01-meet-the-xrp.mdx    # THE TEMPLATE lesson — copy its structure
│   ├── module-02-line-tracking/          # lesson-00-overview + 10 lessons (all Python) — DONE
│   ├── module-03-grid-driving/           # lesson-00-overview + 4 lessons — DONE
│   ├── module-04-manhattan/              # lesson-00-overview + lessons 1–7 (top-down, 2026-11-15)
│   ├── module-05-pathfinding/            # lesson-00-overview + lessons 1–7 — BFS as the required planner — DONE
│   └── module-06-dijkstra/               # OPTIONAL — lesson-00-overview + lessons 1–5 — DONE
├── src/
│   ├── components/
│   │   ├── Lesson.js      # LessonHeader, Objectives, TeacherBanner, CardGrid, InfoCard, Decide
│   │   ├── TeacherNote.js # gray teacher-only box
│   │   ├── KnowledgeCheck.js # interactive multiple-choice quiz
│   │   ├── Media.js       # Video, Figure (real src OR labeled placeholder)
│   │   ├── Blocks.js      # Block (inline), BlockProgram (composed), BlockShot (real screenshot)
│   │   ├── Quiz.js        # QuizSheet, QuizLink, QuizIndex — printable checks (§14)
│   │   ├── Callout.js     # student-facing callout box (:::admonitions don't work — §5)
│   │   ├── Reveal.js      # click-to-reveal answer box (§15)
│   │   └── cblocks.json   # GENERATED geometry for C-shaped blocks (see §6) — don't hand-edit
│   ├── data/checks.json   # GENERATED question data (§14) — gitignored
│   ├── pages/checks/      # GENERATED printable sheets + keys (§14) — gitignored
│   ├── theme/
│   │   ├── Root.js        # the floating Teacher-mode toggle + persistence
│   │   └── MDXComponents.js # registers all components globally (no imports needed in .mdx)
│   └── css/custom.css     # ALL styling + brand color tokens (top of file)
├── scripts/
│   ├── figures/                # Python generators for the hand-drawn and animated SVGs (§12)
│   ├── slice_c_blocks.py       # slices container block art into bar/spine/foot (§6)
│   ├── extract_checks.js       # lessons → src/data/checks.json (§14)
│   └── generate_quiz_pages.js  # checks.json → src/pages/checks/*.mdx (§14)
├── static/
│   ├── img/
│   │   ├── logo.svg
│   │   ├── blocks/        # 91 real XRP Blockly block PNGs
│   │   │   ├── c/         # GENERATED slices of the C-shaped blocks (§6)
│   │   │   └── programs/  # real XRP Code screenshots of whole programs (§6)
│   │   ├── lesson-01/     # Lesson 0 robot gallery (8 JPGs) + xrp-parts.png (Lesson 1)
│   │   ├── lesson-04/     # gear-icon walkthrough stills, cut from the screencast (§12)
│   │   ├── lesson-08/     # library-shelf.svg — hand-drawn diagram (§12)
│   │   ├── lesson-m2-01/  # reflectance-sensor.svg — hand-drawn diagram (§12)
│   │   └── lesson-06/     # motor-motion stills + the two effort diagrams (§12)
│   ├── videos/            # gort.mp4, ballshooter.mp4, l4-square-parameter.mp4 (§12)
│   ├── CNAME              # the custom domain, re-asserted on every deploy (§8)
│   └── .nojekyll          # already there for GitHub Pages (§8)
├── .github/workflows/
│   └── deploy.yml         # build + publish to GitHub Pages on push to main (§8)
├── sidebars.js            # curriculum outline (modules → lessons)
├── docusaurus.config.js   # site config, navbar, Montserrat font, footer
└── README.md              # run + deploy instructions
```

`.gitignore` excludes `static/videos/*.mov` — only transcoded MP4s get committed
(§12). Not listed above: `package.json`/`package-lock.json`, an empty
`src/pages/`, and leftover Docusaurus scaffold art in `static/img/`
(`docusaurus*.{png,jpg}`, `undraw_*.svg`). `img/favicon.ico` is also there and IS
referenced by `docusaurus.config.js`, so leave that one alone. Everything under `static/img/blocks/c/` and `src/components/cblocks.json` is
generated; re-run `python3 scripts/slice_c_blocks.py` instead of editing by hand.

MDX gotcha: don't put escaped double-quotes inside a JSX attribute string. For a
`KnowledgeCheck` question that must contain quotes (e.g. `print("hi")`), use a JS
expression: `question={'... print("hi") ...'}` — not `question="... \"hi\" ..."`.

## 4. Design system (XRP / Experiential Robotics brand)

Matched to **experiential.bot** (the official Experiential Robotics site). All
values are CSS tokens at the top of `src/css/custom.css` — change them there,
not inline.

| Role | Color |
|------|-------|
| Brand red — primary CTA, accents, links, knowledge-check badge, teacher toggle | `#D1182C` |
| Steel blue — navigation, lesson-header gradient start, section headings | `#22527B` |
| Deep navy — lesson-header gradient end | `#142D50` / `#0F2543` |
| Dark slate — body text, headings | `#343A40` |
| Light gray — section backgrounds | `#E9ECEF` / `#F8F9FA` |
| Teacher-note background / border | `--xrp-teacher-bg: #f1f3f5` / `--xrp-teacher-border: #adb5bd` |
| Success green (knowledge-check correct) | `#2E7D32` |

- **Font:** Montserrat (loaded via Google Fonts in `docusaurus.config.js`).
- **Lesson header:** blue→navy gradient band with red accent dots.
- **Shape language:** rounded corners (10–14px), generous whitespace, like VEX.
- Dark mode is supported (Docusaurus theme toggle) with a lighter blue primary.

## 5. Custom components (use these in lesson `.mdx`)

All are registered globally — **no import lines needed** in `.mdx` files.

```mdx
<LessonHeader
  eyebrow="Module 1 · Learning to Drive"
  title="Lesson 1 · Meet the XRP"
  meta={['50–60 min', 'Blockly Foundation', 'No experience needed']} />

<TeacherBanner>Shown only in teacher mode — the "you're seeing teacher view" note.</TeacherBanner>

<Objectives>
- Bulleted learning objectives
</Objectives>

<TeacherNote title="Timing tip">
Gray box, hidden unless teacher mode is on. Teacher-only guidance.
</TeacherNote>

<KnowledgeCheck
  question="..."
  options={[
    {text: 'A wrong answer'},
    {text: 'The correct answer', correct: true, feedback: 'Optional nudge, shown when they answer WRONG'},
    {text: 'Another wrong answer'},
  ]}
  explanation="Shown after answering. Works for true/false too (just two options)." />
{/* NB: KnowledgeCheck reads `feedback` only from the CORRECT option — putting it
    on a wrong option does nothing. `title` is optional on TeacherNote (default
    "Teacher Note") and Objectives (default "Learning Objectives"). */}

{/* Code in a question goes in the `code` prop, never in the question string
    (2026-09-29). It renders as a real code block — monospace on the grey panel —
    on the page AND on the printable sheet. */}
<KnowledgeCheck
  question="After these three lines, what is total?"
  code={'total = 10\ntotal = total + 5\ntotal = total + 5'}
  options={[…]} />

<Video placeholderLabel="Intro clip (1–2 min)" caption="..." />   {/* placeholder */}
<Video src="https://www.youtube.com/embed/XXXX" caption="..." />  {/* YouTube/Vimeo */}
<Video src="/videos/first-drive.mp4" mp4 caption="..." />         {/* local mp4 */}

<Figure placeholderLabel="Labeled diagram of the XRP" caption="..." />  {/* placeholder */}
<Figure src="/img/lesson-01/xrp-parts.png" alt="..." caption="..." />   {/* real image */}

<CardGrid>
  <InfoCard tag="Warehouses" title="Delivery robots">Real-world connection card.</InfoCard>
</CardGrid>

{/* A per-item fill-in: Yes/No buttons + a "Why?" line. Lesson 0 uses one under
    each gallery picture so a class can answer on the projector without
    scrolling back to a table. State is in-memory only — a reload clears it. */}
<Decide device="Camera drone" />
<Decide device="Mars rover" prompt="Robot?" why="Why? — what makes it one?" />

{/* Printable knowledge checks (§14). The QuizLink goes right after </Objectives>
    in every lesson; the sheet pages are generated, so you never write those by
    hand. */}
<QuizLink id="module-01-driving/lesson-01-meet-the-xrp" />
<QuizSheet id="module-01-driving/lesson-01-meet-the-xrp" />        {/* student sheet */}
<QuizSheet id="module-01-driving/lesson-01-meet-the-xrp" answers /> {/* answer key */}
<QuizIndex />                                                       {/* all sheets, by module */}

{/* Click-to-reveal answer box (§15). Closed by default, so opening it is a
    deliberate act — and closed content doesn't print, which is what you want on
    a handout. Never put anything students HAND IN in here. */}
<Reveal>Default title is "Check your work".</Reveal>
<Reveal title="Check your trace" hint="fill the table in first">…</Reveal>

{/* Student-facing callout. Use sparingly — a page with five callouts has none.
    kind: warn (amber, default) | tip (blue) | note (gray). */}
<Callout title="Give the robot a few seconds of stillness">…</Callout>
<Callout kind="tip" title="Proof of concept">…</Callout>

{/* Optional Extension — the classes track, per student (decisions doc D1).
    Closed by default; the header carries the standing rule "after the
    functions version works; not graded" (override with gate="…"). Put the
    class version of the lesson's working code in here, opening with a
    SideBySide: exactly two fenced code blocks, functions left, class right,
    the same names aligned. Closed content doesn't print. Added 2026-10-14. */}
<OptionalExtension title="The BFS class">
  <SideBySide left="Functions — what you have" right="Class — the extension">
    ```python
    …
    ```
    ```python
    …
    ```
  </SideBySide>
  …prose, knowledge checks, the four mechanical changes…
</OptionalExtension>
```

**⚠️ Docusaurus `:::` admonitions DO NOT RENDER on this site** — they come out as
literal `:::tip` text. That bit us twice: the home page shipped a literal
`:::tip Proof of concept` for weeks, and a Lesson 1 callout written that way did
the same on 2026-09-19. Root cause not chased; `<Callout>` exists precisely so
nobody has to. If you ever fix the directive parsing, the component can stay —
it's styled to match the course, prints as a bordered box, and takes MDX
children (leave blank lines inside the tags so markdown is parsed).

**License** (Brad's pick, 2026-10-31): the course is GPL-3.0, matching the
Open-STEM XRP repos. `LICENSE` is the standard GPL v3 text; the footer's copyright
line names it and links the GNU page.

**Teacher mode** (Root.js): a floating switch (bottom-right) sets
`html[data-teacher='on']` and saves to `localStorage['xrp-teacher-mode-v2']`.
`.teacherNote` and `.teacherBanner` are `display:none` by default and revealed
by that attribute (pure CSS). Default = student view. Since 2026-10-29 turning it
on asks for a teacher password (Brad's ask); turning it off locks it again. Root.js
keeps only a salted SHA-256 (`TEACHER_SALT`, `TEACHER_HASH`), never the password.
It's a speed bump Brad accepted: teacher content is still in the static pages.
To change the password, regenerate the hash with node's crypto (salt + password).
**Getting the password (Brad, 2026-12-08):** teachers send Brad a private message on
the XRP support forum (xrp.discourse.group). The password dialog in Root.js and the
Teacher mode section of `docs/teacher-guide/index.mdx` both say so, naming him (Brad
Miller) rather than a forum username, since none was given (2026-12-26 draft). The
Teacher Guide also names his course post on the forum so teachers can find him.

## 6. Blockly blocks (real block images)

`static/img/blocks/` holds **all 91 real XRP Blockly block images**, taken from
the XRP User Guide's Blockly Dictionary (repo `Open-STEM/XRPUsersGuide`,
`course/blocks/*.png`). They were post-processed: the dark `#1F1F1F` workspace
background was flood-filled to transparent and each image auto-cropped tight, so
they float on a light canvas and interlock when stacked.

Render them with:

```mdx
The <Block name="straight" /> block drives in a straight line.   {/* inline */}

<BlockProgram
  blocks={[
    {name: 'straight', note: 'forward — cm: 20, Effort: 0.5'},
    {name: 'straight', note: 'back — change cm to -20'},
  ]}
  caption="A stacked program, like the real workspace." />
```

**Function-call blocks are generated, not from the dictionary (2026-09-20).** The
dictionary has no call block, because Blockly builds one per user-defined function
name. `scripts/make_call_block.py` synthesizes one, with or without parameters:

```bash
python3 scripts/make_call_block.py square static/img/blocks/call_square.png
python3 scripts/make_call_block.py polygon static/img/blocks/call_polygon_4_30.png \
    --param sides=4 --param side_length=30
```

Every **silhouette is lifted from a real block's alpha channel** and stretched
through one constant-profile row/column, so corner radii, the top notch, the
bottom tab, the input socket and their antialiasing are the real artwork's and a
generated block stacks pixel-perfectly against real ones. Only fill `#885498`,
border `#6A4377`, highlight `#AA83B6` (sampled from `function_def.png`, so it
reads as the Functions category) and the labels are drawn. Two details that were
bugs before they were rules: the label is anchored on the **ascender line**, not
the glyph bbox (bbox anchoring floats a word with no capitals or descenders), and
the socket is cut with the plug's **exact** alpha, not a dilated one, or a 1px
transparent seam shows between block and plug.

With parameters the block gets a `name  with:` label row plus one 26px row per
parameter, each with a real `numeric_const.png` widened through its own field and
relabeled, plugged into a socket cut in the right edge — the external-input
layout XRP Code actually uses, confirmed against Brad's `square-function.png`
screenshot (which is at dictionary scale, so measurements transfer 1:1).

Existing: `call_square.png` (L1-3), `call_square_{20,35,60}.png` (L1-4),
`call_polygon_{4_30,3_30,6_20,8_15}.png` (L1-5).

**A ```text fence showing block calls is a bug** — use these images. The
exception is genuine plain-English pseudocode, e.g. L1-12's planning step, which
is explicitly "not Python" and should stay a text fence.

A no-parameter call block is labeled with **just the function name** — no "call"
prefix. That's inferred from Brad's real L1-4 screenshot, where a call *with* a
parameter reads `square with: side_length`. If XRP Code actually shows something
else for the no-parameter case, regenerate with the right label and fix the L1-3
prose that points this out.

**Container / C-shaped blocks (Repeat, If, function def):** give the block a
`children` array and the component draws a real, stretching C — not a bracket.
`scripts/slice_c_blocks.py` cuts each container image in `static/img/blocks/` into
four pieces in `static/img/blocks/c/`: `<name>-bar.png` (top bar + inner notch),
`<name>-do.png` (the spine slice carrying the "do" label), `<name>-fill.png` (a 1px
tileable spine slice) and `<name>-foot.png` (closing lip + bottom tab), plus the
geometry manifest `src/components/cblocks.json`. `CBlock` in `Blocks.js` stacks
bar → spine (do slice on top, fill tiled beneath, stretched by flexbox to the
children's height) → foot, so the container grows around its contents exactly like
XRP Code. Detection is automatic (a narrow left-aligned band with a wider bar above
and foot below), so re-running the script picks up any new container art:

```bash
python3 scripts/slice_c_blocks.py     # after adding/replacing block images
```

Nest `children` inside `children` for a function containing a loop — L3's
`square` renders as a purple function def wrapping a green repeat
(`lesson-03-introduction-to-functions.mdx`). (Do NOT use
a flat list with an `indent` field, and don't reintroduce the old CSS bracket; it
is kept only as a fallback for a container with no sliced art.)

```mdx
<BlockProgram
  blocks={[
    {name: 'wait_for_button_press'},
    {name: 'repeat', note: 'repeat 4 times', children: [
      {name: 'straight', note: 'cm: 30'},
      {name: 'turn', note: 'Deg: 90'},
    ]},
  ]}
  caption="The Straight and Turn blocks sit inside the Repeat." />
```

**Real XRP block vocabulary (use these exact terms — NOT invented syntax):**

- **Straight** — `cm:` (distance; negative = backward), `Effort:` (0–1, not "power %"). Image: `straight.png`
- **Turn** — `Deg:` (angle), `Effort:` (0–1). Image: `turn.png`
- **Sleep** — seconds. Image: `sleep.png`
- **Stop motors**. Image: `stop_motors.png`
- Many more in `static/img/blocks/` (set_effort, arcade, LED_on, if_do, repeat, count, print1, variables, functions, sensors: sonar/reflectance/gyro, etc.) — filenames match the dictionary.

**Preferred for whole programs — real screenshots (`<BlockShot>`):** the composed
`BlockProgram` is an approximation (default field values, bracket-drawn nesting).
When Brad supplies a real screenshot of a program from XRP Code, use it instead —
it shows correct values and exact nesting. Save the PNG under
`static/img/blocks/programs/` and reference it:

```mdx
<BlockShot src="/img/blocks/programs/square-function.png"
  alt="square(side_length) function with a call passing 35"
  maxWidth={520}                        {/* optional; default 480 */}
  caption="The square(side_length) function and a call." />
```

A zoomed-in screenshot (cut from a screencast, say) shows its blocks bigger than every
other block picture. Pass `width={…}` so they match (Brad, 2026-12-25): compare a block's
height with the same kind of block in `static/img/blocks/`. Lesson 1-4's gear bubble is
drawn at 380 and its Variables menu at 405.

XRP Code screenshots have a dark (#222) workspace background; whiten it before
use with an edge flood-fill (preserves the dark digits inside input fields):

```python
from PIL import Image, ImageDraw
im = Image.open('shot.png').convert('RGB'); w,h = im.size
for s in [(0,0),(w-1,0),(0,h-1),(w-1,h-1),(w//2,0),(w//2,h-1),(0,h//2),(w-1,h//2)]:
    ImageDraw.floodfill(im, s, (255,255,255), thresh=60)
im.save('out.png')
```

Real screenshots so far: `square-function.png` (Lesson 4),
`repeat-square.png` (Lesson 2 Part 4) and `polygon-function.png` (Lesson 5 Part 1
— `polygon (sides, side_length)` with `360 ÷ sides` in the Turn slot), the last two
from Brad on 2026-09-17. **Heads-up on `repeat-square.png`:** it shows a Repeat block at
its default count of **10**, not the 4 a square needs, and it has no
`wait_for_button_press` on top; the caption covers both ("a new Repeat block starts
at 10, so change the count to 4"). Swap it if Brad re-shoots with 4.

**Composed `BlockProgram`s still in use — L1, L2, L3, L6, L7, L8, L9** (L2 has one
*and* a real screenshot: the eight-block square is composed, the Repeat reveal is
Brad's shot). Those are the candidates for replacement as more screenshots arrive.

**Composed-block limitation — SOLVED for field values (2026-09-27).** Dictionary
art carries whatever value a block has when you first drag it out: `cm: 20`,
`repeat 10 times`, `to do something`. Lessons used to paper over that with a note
beside the block ("← cm: 30"), which means a figure whose whole job is "this
Blockly equals that Python" showed values disagreeing with the Python beside it.
Brad caught exactly that in L1-11 on 2026-09-27. **Students compare the pictures;
they do not read the apology.** So repaint the field instead:

```bash
python3 scripts/relabel_block.py straight straight_cm30 0 30
python3 scripts/relabel_block.py repeat   repeat_4      0 4
python3 scripts/relabel_block.py function_def function_def_square 0 square
#                                <src>    <out>  <field #, L→R>  <new text>
python3 scripts/slice_c_blocks.py     # REQUIRED if the block is a container
```

Everything but the glyphs is the real artwork, same principle as
`make_call_block.py`. Four things it learned the hard way, all of them still in
the code as comments: erase **only** the old glyphs (repainting the whole paper
squares off a rounded inset, and tiling a row to get the tone right smears the
corners across it); match glyph pixels by **distance from the paper color**, not
brightness, or antialiasing and descender tails survive; the ink is the *darkest*
tone and the paper the *lightest*, never medians of either; and a descender can be
drawn **past the bottom of its field** onto the block body, so flat text fields get
an extra sweep below — but pill fields must not, or their bottom edge is repainted
as a pale scar.
It does not resize a field, and refuses text wider than the one it has. Narrower
text leaves a roomy box, which is what Blockly looks like mid-edit and reads fine.
**Naming:** `<block>_<value>` — `straight_cm30`, `repeat_4`, `function_def_square`.
**Existing:** those three, used by L1-10 and L1-11. **Still on default values with
correcting notes:** L1-3's figures and the other composed programs in §6's list —
worth a sweep.

## 7. Authoring a new lesson (the repeatable process)

1. Read the source `lessons/NN-*.md` and `worksheets/NN-*.md` in the parent repo.
2. Create `docs/module-XX-name/lesson-NN-slug.mdx` with frontmatter:
   ```
   ---
   title: "Lesson N · Title"
   sidebar_label: "N · Short Title"
   sidebar_position: N
   ---
   ```
3. Follow the Lesson 1 structure: `LessonHeader` → `TeacherBanner` → intro →
   `Objectives` → content sections (with `Video`/`Figure` placeholders and real
   `BlockProgram`s for any code) → `KnowledgeCheck`s built from the worksheet
   questions → `TeacherNote`s for teacher-only material → real-world `CardGrid`
   → wrap-up → Resources.
4. Add the page to `sidebars.js` (under its module category — all 46 lessons are
   listed explicitly there now; no "Coming soon" placeholders remain).
5. Use **real block vocabulary** (§6) — Straight/Turn/Effort/Sleep, not power %.
6. `npm start` and eyeball it in both student and teacher mode.

## 8. Build, run, deploy

```bash
npm install     # first time
npm start       # dev server, live reload, http://localhost:3000
npm run build   # static site → build/
npm run serve   # preview the build
```

**Deploy: GitHub Pages, automatically (set up 2026-09-18).** Netlify was never
connected and its config is gone; `.github/workflows/deploy.yml` builds on every
push to `main` and publishes to Pages. Live site:
**https://learningpython.bradhouse.com/**. The workflow runs `npm ci && npm run
build` on Node 20 (so the `prebuild` hook regenerates the printable checks, §14),
uploads `build/` with `actions/upload-pages-artifact@v3` and deploys with
`actions/deploy-pages@v4`; permissions `contents: read`, `pages: write`,
`id-token: write`, and a `pages` concurrency group so deploys queue instead of
racing. Repo setting, done once: **Settings → Pages → Source: GitHub Actions**
(Pages also needs a public repo on a free personal account).

**The domain, and the three places it lives (settled 2026-09-18).** The site is
served at the root of its own subdomain: DNS has a `learningpython` CNAME under
`bradhouse.com` pointing at `bradamiller.github.io`, and the **`LearningPython`
repo's** Settings → Pages custom domain is `learningpython.bradhouse.com`. Because
it's a root, `baseUrl` is `/` and `url` is the subdomain. `static/CNAME` carries
the domain into every deploy. **Change the domain and you change three things:**
`static/CNAME`, `url` + `baseUrl` in `docusaurus.config.js`, and the repo setting.

History worth knowing, because it was an hour of confusion: the site first went up
as a project site at `bradamiller.github.io/LearningPython/` with
`baseUrl: '/LearningPython/'`. It 404'd, because the **user-site** repo
`bradamiller.github.io` had a `CNAME` of `bradhouse.com` — a user site's custom
domain applies account-wide, so every project site is served at
`bradhouse.com/<repo>/` and the github.io address 301-redirects there. Deleting
that CNAME restored the github.io URL (and Safari cached the 301, which needed
Develop → Empty Caches plus a restart). Then the subdomain replaced it. Two rules
fall out: a custom domain on the **user-site** repo means project sites live at
`<domain>/<repo>/`; a custom domain on **this** repo means the root of that
domain. Only the second is in play now.

**⚠️ Any component that takes a `src` MUST pass it through `useBaseUrl`.** A raw
`/img/...` string works at a domain root and breaks under a subpath — and the site
has now been both. `Media.js` (`Video`, `Figure`) was fixed for this on
2026-09-18; `Blocks.js` (`Block`, `BlockShot`, the C-block slices) and `Quiz.js`
already did it. Lessons keep writing site-absolute paths; components resolve them.
That discipline is why moving from `/LearningPython/` to `/` touched no lesson
file.

**Verifying a build locally** — `npm run build && npm run serve` is enough now
that the site is served at a root. If it is ever moved back under a subpath,
verify it one directory deep instead, because a server at the root hides subpath
mistakes:

```bash
mkdir -p /tmp/pub/<subpath> && cp -r build/* /tmp/pub/<subpath>/
npx serve /tmp/pub    # NOT `serve -s`, which shows a directory listing
```

Then check for 4xx responses and images with `naturalWidth === 0`.

## 9. Decisions already made (don't re-litigate without reason)

- **Framework:** Docusaurus (Brad had already started one; best fit for the interactive components).
- **Content model:** merge lesson plan + worksheet into one student page; teacher content in toggle-able gray boxes.
- **Branding:** XRP/Experiential palette + Montserrat (see §4), tokens in custom.css.
- **Blocks:** real images from the XRP User Guide, transparent + cropped; "Effort" not "power %". Prefer real `<BlockShot>` screenshots from Brad when available (§6).
- **Videos/graphics:** Brad produces them and hands them off; lessons use labeled placeholders until then.

**Open / unresolved (flag for Brad's evaluation pass):**
- **MODULE 2 STEERING SIGN — RESOLVED 2026-10-28.** Brad ran it on a robot: a positive
  `arcade()` turn bends LEFT (counterclockwise), matching XRPLib (`left = (straight - turn) *
  scale`, `right = (straight + turn) * scale`). L2-5 now explains arcade that way (with the
  scaling) and steers with `arcade(BASE_EFFORT, -correction)` (error = setpoint - reading,
  positive means drifted onto white, so steer right). L2-6 onward (error = left - right,
  positive means steer left) uses `arcade(BASE_EFFORT, correction)` with no minus, and L2-6
  teaches why the minus comes out. `build_templates.py` 2-6 uses `EditOutline` to drop
  "minus" from test_follow()'s steer comment. kp-tuning figure redrawn as kp-tuning-v2.svg.
  Not yet watched on a robot: the L2-6 two-sensor follower with the new sign.
- **MODULE 1 FUNCTION NAMING — current, settled 2026-09-17.** One set of names in
  **both** languages: **`square(side_length)`**, **`triangle(side_length)`**,
  **`polygon(sides, side_length)`** — bare names (no `draw_` prefix), `sides`
  first, and **no `effort` parameter on `polygon`** in Blockly or Python. Effort
  stays `0.5` in the blocks and appears only as an optional challenge (L4 Part 3,
  L10 Part 2 prose). This is what the lessons and Brad's real XRP Code screenshots
  now agree on; `grep -rn "draw_square\|draw_polygon\|draw square\|draw polygon" docs/`
  should stay empty (don't grep bare `size` — it's ordinary English all over the
  lessons). *(Caveat: only `square` and `polygon` exist in both languages — no Python
  lesson defines `triangle`.)*
  - *History, so nobody "restores" it:* the 2026-09-15 review had standardized on
    `draw_square(size)` / `draw_polygon(sides, size, effort)`. Brad's screenshots
    then showed `square(side_length)` and `polygon(sides, side_length)`, and on
    2026-09-17 he chose to follow the screenshots rather than re-shoot, and to
    align the Python lessons exactly. **The site is now ahead of Brad's SOURCE
    repo**, which still says `draw_square(size)` in
    `../module-01-driving/lessons/04-*.md` and `draw_square(distance)` in
    `../module-01-driving/code/solutions/lesson-10-functions.py`. Open question:
    whether to bring the source markdown/slides/solutions in line.
- **Block screenshots — done so far / still wanted:** real XRP Code shots are in
  for **L2** (`repeat-square.png`), **L4** (`square-function.png`) and **L5**
  (`polygon-function.png`). Composed `BlockProgram`s still stand in for
  **L1, L2, L3, L6, L7, L8 and L9** — whiten (§6) and drop into
  `static/img/blocks/programs/` as Brad supplies them. Two things a new shot
  should have: the program starts with `wait_for_button_press`, and no trailing
  `stop_motors`. (`repeat-square.png` predates that and is captioned around it.)
- **Lesson 0 · What Is a Robot? (added 2026-09-15):** a no-code discussion kickoff
  built from Brad's *WhatIsARobot.pdf* slide deck (WPI). Gallery of "is this a
  robot?" devices with answers hidden in TeacherNotes → 1979 RIA definition →
  WPI sense/think/act → where the XRP fits. Numbered 0 (not renumbered to 1) so
  the site stays aligned with the source repo's 01–11 lesson/slide/worksheet
  numbering; matches Module 4's lesson-00 precedent. No matching lesson-plan .md
  exists in the source repo's `module-01-driving/lessons/` yet — the site page is
  the only version.
  **Media is DONE (2026-09-15/17):** Part 1 plays `/videos/gort.mp4`, the Part 2
  gallery shows all eight devices from `/img/lesson-01/` (RadioControlledAirplane,
  Drone, ManualVacuum, RobotVacuum, RedCar, ClothesFolding, MarsRover,
  WashingMachine) and Part 4 plays `/videos/ballshooter.mp4`.
  **Discussion design — do not re-scaffold (Brad, 2026-09-15):** students must
  reach "sensors + acting on what was sensed" THEMSELVES. The student page gives
  only a neutral "Think about it" prompt per picture (most ask what happens if the
  person walks away); every answer lives in a `TeacherNote`. An earlier draft with
  Q1–Q4 prompts and a multi-column table was rejected for giving it away.
  **Answers are recorded per picture, not in a table (Brad, 2026-09-16):** each
  image is followed by `<Decide device="…" />` — Yes/No buttons plus one "Why?"
  line — so a class answers in place instead of scrolling to a table during a
  presentation. Keep that pattern if more devices are added.
- **EXPERIENTIAL LEARNING IS THE CORNERSTONE (Brad, 2026-09-15).** When a lesson
  introduces a new construct, students must build up to *needing* it (try → run →
  hit the limitation → discover/search for the construct) before it's named or the
  finished code is shown. Lesson 2 was rebuilt as the model (straight → turn →
  eight-block square → find Repeat; triangle fails at 90° → derive 360 ÷ sides).
  Lesson 1's square "challenge" no longer gives the recipe. Objectives/headings
  must not spoil the construct. Paper reasoning comes *after* the motivating
  attempt, not before all coding. **Apply this pattern when revisiting Lessons 3
  (functions), 4 (parameters), 5 (polygon), 9–10 (Python loops/functions).**
- **ACTIVITY HEADINGS, NOT PART NUMBERS (Brad, 2026-09-18).** Lessons are short
  enough that "Part 3" earned nothing, and it never told a student whether to read
  or to do. **All five modules are converted** (M1 first, then M2–M5) — 55
  activities across the 46 lessons; `grep -rn "^## Part " docs/` stays empty. The
  scheme:
  - A section that is student work is `## Activity · <title>`; everything else is
    just `## <title>` with no number. Lesson 7's `## Challenge 1 · …` headings
    count as activities too.
  - The **DO THIS** badge is pure CSS in `custom.css`, matched on the heading id
    Docusaurus derives from the text (`h2[id^='activity']`, `h2[id^='challenge']`),
    so activities stay ordinary markdown headings — still in the right-hand
    contents (where they also get a red dot), still linkable, no wrapper
    component. Nothing to remember when authoring beyond the heading text.
  - **A long build-up is ONE activity with `### Step N · …` subheadings**, not one
    activity per step (Brad, 2026-09-18) — L2's drive-straight → add-a-turn →
    make-a-square sequence is the model.
  - Cross-references must name the section ("when they hunt for the Repeat block"),
    never "see Part 4". `grep -rn "Part [0-9]" docs/module-01-driving/` stays empty.
  - Every lesson should have at least one activity. Two M1 lessons had none and got
    new ones on 2026-09-18: **L6 · Drive a figure-eight** (two mirrored Arcade
    curves — the shape `Straight`/`Turn` cannot draw) and **L1-10 · Draw a nest of
    squares**, which needed a new teaching section first (**A loop inside a loop**,
    nested `for` loops where the outer counter sets each square's size — Brad's
    design). M2 L8 got its activity (test the toolkit by hand) when it became
    **Sensor Functions** on 2026-10-14.
  - Staged builds in M4/M5 follow the same one-activity-many-steps rule: the
    Manhattan algorithm (2 steps), the Manhattan class (3), the Dijkstra class (3)
    and `compute_path` (5 — the whole lesson is one activity). Each opens with a
    sentence saying what the steps add up to. **Watch for duplicated wording** when
    grouping: titles that already began "Step 1 — …" or "stage 1 —" had to be
    trimmed, or the heading renders "Step 1 · Step 1 — …".
  - For a final-project lesson, "The mission" and "The rubric" stay plain — they're
    the brief, not the work; the planning/testing/reflecting sections carry the
    badge.
- **LESSON NUMBERING IS `module-lesson` (Brad, 2026-09-20).** Every lesson is
  "Lesson 1-7", "Lesson 5-3" — module number, hyphen, lesson number — in the
  frontmatter `title`, the `sidebar_label` (without the word "Lesson"), the
  `<LessonHeader title>`, and every cross-reference in prose. **Cross-references
  are always fully qualified now**, so "see Lesson 1-2" reads the same from any
  module; there is no such thing as a bare "Lesson 2" any more. Ranges read
  "Lessons 5-4 and 5-5" (adjacent) or "Lessons 2-1 through 2-6" (wider) — an
  en-dash range like "5-4–5-5" is unreadable next to the hyphens. Edge cases:
  Module 1's kickoff is **1-0**, Module 4's overview is **4-0** (its title stays
  "Module Overview · The Big Picture"), and the final-project titles dropped the
  redundant "Module N" — "Lesson 2-10 · Final Project". File names are
  `lesson-NN-slug.mdx` with NN matching the lesson number.
- **MID-MODULE INSERTION IS ALLOWED NOW (Brad, 2026-09-21).** The site's lesson
  numbers used to be pinned to the source repo's 01–11 slide/worksheet numbering
  (that's why the kickoff is `lesson-00`, not a renumber of 1–11). Brad has
  dropped that constraint: "I don't think there is any reason to have the section
  numbers relate to the prior version of the course any more." So a new lesson
  goes in at its right place and everything after it shifts. The renumber touches
  five things, and missing any one of them breaks the build or a link:
  file name, `sidebar_position`, frontmatter `title` + `sidebar_label`,
  `<LessonHeader title>`, the `<QuizLink id>` (it is the file path, so it MUST
  change with the file name), `sidebars.js`'s explicit `items` list, and prose
  cross-references anywhere in `docs/`. Rename highest-number-first so the moves
  never collide. `src/data/*.json` and `src/pages/checks/**` are generated — leave
  them alone, they regenerate. Also re-point the **preview line** in the teacher
  note of the lesson *before* the insertion: it names what comes next, and an
  insertion silently makes it wrong.
  Printable checks and the pacing guide read titles from frontmatter, so both
  followed automatically.
- **2026-11-19: 4-1 REACHES THE LIST AND THE LOOP AS A FIX (Brad: "a similar introduction of
  a feature to solve a problem").** The skeleton no longer has `DELIVERY_STOPS`, and
  `test_delivery()`'s outline is one delivery to (2, 3). Steps: 1 tuple + planner stub (one
  plan), 2 drive and unpack the pose, 3 copy the four lines for a second delivery to (1, 0)
  and predict where leg 2 starts (the dropped-return check lives here), 4 "Now five. Or
  fifty?": count the lines, then the list and the `for` loop arrive, and students rewrite
  `test_delivery()`. The end state (teacher copy, every later lesson, templates, samples)
  is unchanged. `build_templates.py` gives the 4-1 template the loop outline with a
  multi-line `EditOutline` (EditOutline now accepts a multi-line `old`). The deck has
  Question/Answer slides for Step 3 and Step 4's discussion, teacher prompts in their notes.
- **2026-11-18: MODULE 4 REWORKED LIKE 5-3 (Brad: "Do all of Module 4").** Every coding
  lesson (4-1 to 4-5) is now "Activity · ..., one piece at a time": numbered Steps, each
  predict, run, compare to a Reveal, with the Python taught inside the step that first needs
  it (tuple in 4-1 Step 1, list/for in 4-1 Step 4; `[]`/`append()`/`len()` in 4-2 Step 1; `==` in 4-3
  Step 1 by shell prediction; indexing, `range(len(...))` and `IndexError` in 4-4 Step 1;
  `%` in 4-5 Step 2). **4-2 Step 1 (Brad, 2026-11-18) is the paper trace done in code:** five typed `append()` lines, each followed by `print(path)`, so students watch the list grow; Leg 2 repeats Leg 1's path, and a count (Leg 2 needs 4, all legs 18, a 10x10 corner-to-corner trip 18) shows typing can't scale. The figure `appends-to-loops.svg` (was `trace-to-loops.svg`, `f44loops.py`) brackets those appends into the two loops. The east loop stays given as the one worked example; students write north, then west and south in 4-3. Each has a "Break it on purpose" step except 4-1 (Brad cut it 2026-11-18; Step 3 now says in one paragraph why the left side of the `drive_path()` call matters): 4-2
  indent, 4-3 append-before-step in the west loop (+ the `added:` debug print; NOT flipping
  `+ 1`, which loops forever), 4-4 dropped `current_heading =`, 4-5 no `% 4` (spins; press
  Stop). **Lesson 4-7 is deleted** (page, deck, pptx, sidebar, slides.json; old URL 404s):
  "tuple can't change" + rule of thumb is 4-2 Step 5, references ("two names, one list",
  move()/extend(), number-vs-list.svg, both checks) are 4-2 Step 6, the index loop is 4-4,
  the exit ticket is in 4-6's last teacher note. Dropped: list-item replacement
  (`path[0] = (0, 1)`), the Real-world cards, the tables-side-by-side. Cross-refs now say
  4-2 (Module 1-9 page and deck), 5-4 (Module 6 pages/deck), or nothing (5-4, 5-2 deck).
  New StepFigures `lesson-m4-04/drive-path-steps.svg` and `lesson-m4-05/turn-to-steps.svg`
  from `scripts/figures/m4drive.py`; `gridanim.py` gained op `'pause'` (a hold that is not a
  Step stop). 4-2 no longer shows `path-list-xy.svg` (it indexes before 4-4).
  *Builds:* `build_templates.py` 4-1 recipe now uses the single skeleton (no `pick=1`). The
  4-4 Step 1 shell snippet is fenced ```py, not ```python, so the template's `Setting`
  keeps the skeleton's `HEADING_NAMES` line with its comment. Both builders currently stop
  on Module 5 (renamed 5-1 to 5-3 pages, old recipe): Module 4 decks and templates were
  built with a temporary copy limited to Modules 1 to 4, and only Module 4 outputs kept.
- **2026-11-15: MODULE 5 IS CONCEPT FIRST, DATA STRUCTURES AS NEEDED (Brad: "BFS concept
  first, then the implementation"; no trial, done in place).** New order: **5-1 Finding a
  Way Around** (`lesson-01-finding-a-way-around`: Manhattan fails, detour by eye and the
  Manhattan-distance lower bound, "explain your method to a computer", ripples, the trace with
  the to-visit list, the 8 by 6 fan-out) · **5-2 The Walk Back** (`lesson-02-the-walk-back`:
  came-from table, the step-through `bfs-steps-xy.svg`, more than one right answer, the wall and
  dead end, the demonstration program) · **5-3 From Pencil to Program**
  (`lesson-03-pencil-to-program`: the method as a plain-English step list with no ring numbers,
  a table of what each step must remember and where it lives in code, then the graph (nodes,
  edges, neighbors, blocking removes node AND edges), then dictionaries, motivated by "looked up
  by intersection", with `previous` shown as the second dictionary, then `build_grid_graph()`).
  5-4 to 5-9 are unchanged apart from cross-references. **`remove_blocked()` is gone:** 5-4
  turns `build_grid_graph()` into `build_graph(rows, cols, blocked)` directly, so blocking was
  never built twice. No graph or dictionary vocabulary before 5-3 ("intersection" and
  "neighbor" are enough on paper). Image folders `lesson-m5-01/02/03` keep their names.
  **Then (2026-11-16, Brad: lead them to the algorithm, and "be mindful of the bridge to the
  computer") 5-1 and 5-2 became guided discussions.** 5-1's "Discuss · How far away is
  everything?" (what shortest means; the 1s; the 2s and "how did you find them?" -> "every
  unnumbered neighbor of a 2 gets a 3"; why the first number on D is shortest so you can stop;
  the wall needs no new rule), then "What you found: ripples". 5-2 is now **From Rings to Steps**
  (`lesson-02-rings-to-steps`): "Discuss · Where's the path?" (walk back downhill, ties),
  "Discuss · How a computer numbers the grid" (was "Teaching it to a computer"; renamed 2026-11-19 after Brad found "it"/"them" unclear: it now defines **visiting** an intersection and asks about a pictured 4×4 state) (one at a time -> oldest first -> the to-visit list;
  came-from so the walk back never searches; the numbers aren't needed), the trace done the
  computer's way (blank table + Reveal), then **"Review: the algorithm"**, then "Be the
  computer" (pairs run the review on a dead end).
  **2026-11-17 (Brad): the review is plain prose, not code-looking text, and "rings" are gone.**
  Brad: "don't keep calling it 15 sentences"; he wanted "a readable explanation of the
  algorithm all in one place", the way you'd explain it if asked. So 5-2 is now **Finding the
  Path** (`lesson-02-finding-the-path`) and ends with two short prose parts, *Spread out from
  the start* and *Walk back to get the path*. 5-3's table maps parts of the algorithm (not
  numbered sentences) to what the program remembers. Only 5-5's skeleton numbers the steps,
  as code comments ("The algorithm from Lesson 5-2, one line of code per step"; steps 11 and
  15 take two lines). **Say "wave", not "ring" or "ripple"**: BFS on a grid is a wavefront
  algorithm, and 5-1's "What you found: a wave" explains it once (a stone in a pond; the wave
  front is the intersections just numbered; a blocked intersection is a rock it flows
  around). `bfs_rings()`/`test_rings()` were renamed **`bfs_distances()`/`test_distances()`**
  (pairs with Module 6's `dijkstra_distances()`), in the lessons, Module 6 and
  `build_templates.py`'s recipe. Figures renamed for it: `bfs-wave-xy.svg`,
  `fanout-bfs-wave.svg` (a StepFigure, one step per distance), and in Module 6
  `fanout-bfs-vs-dijkstra-v2.svg` and `cost-grid-xy-v2.svg`.
  **2026-11-17 (Brad's idea): BFS SEARCHES FROM THE DESTINATION, AND THE PATH IS WALKED
  DOWNHILL FROM THE START.** No came-from notes, no walk back, no reverse: the wave of numbers
  starts at D (5-1's discussion numbers from D; S gets its number last), and the path is
  "from S, keep stepping to an open neighbor one less, until 0". 5-2's "Teaching it to a
  computer" now asks when the wave is finished (the list is empty: the code lets it fill the
  grid, no early stop) and what the walk needs (just the numbers). 5-3's second dictionary is
  `distance`, not `previous`. 5-5 is two functions in two stages: **`bfs_distances(destination)`**
  (the search; numbered-once is `if neighbor not in distance`) then **`compute_bfs_path()`**,
  which calls it and walks downhill (`for` + `break` inside `while`; it appends only AFTER
  stepping, so the start is never in the path; "start has no number" is the one no-path check).
  Class track: `BFS.bfs_distances(self, destination)` and `compute_path()` calls it.
  **Every printed path is unchanged**: with the same neighbor order (left, right, down, up),
  walking downhill gives exactly the old came-from path for every start/destination pair on
  every layout the course uses (checked, including the 8 by 6 figure grid), so 5-5 to 5-9 and
  Module 6 outputs still hold. New figures: `bfs-wave-from-d-xy.svg` (grings.py),
  `fanout-bfs-from-d.svg` (fanout.py, kind 'bfsd'), `bfs-downhill-visit-xy.svg`
  (g52downhill.py; g53steps.py still makes the old came-from one), and from g55.py
  `code-pencil-downhill.svg` and `bfs-vs-dfs-downhill-xy.svg` (pop() still gives 9 steps on
  Test 4, by a different route). **Module 6 NOT updated yet** (Brad: Module 5 first): 6-3
  still builds Dijkstra by copying the came-from `compute_bfs_path`, and 6-5 and
  course-design D6 describe it that way.
  Answers to every discussion question live in teacher notes.
  **2026-11-17 (Brad): less explaining, more small runnable pieces.** Every 5-3 step:
  predict, run, compare to a Reveal. 5-3 is the model for 5-4 and 5-5 once Brad has reviewed
  it (5-5 will also get the stop-when-the-start-is-numbered change).
  **2026-11-19 (Brad): lead students to each Python tool from the problem they're solving.**
  5-3 now runs: Discuss "Where does the program keep the numbers?" (a list finds by position;
  real-life lookup by name -> a dictionary) -> "Python's dictionary" -> practice
  `try_distance()` in three printed steps (Step 1's reveal notes that the robot's MicroPython
  may print dictionary keys in a different order; add the same note wherever expected output
  prints a whole dictionary;
  store/look up/`len`, one more than a neighbor,
  `in` + a deliberate `KeyError`; deleted at the end, 5-5 writes the real `distance`) ->
  Discuss "Where does the program keep the neighbors?" on a 3x3 with (1,1) blocked (try four
  directions with two checks -> do them once before the search, so the search never checks
  for blocked again -> another dictionary; the case is made with blocked intersections, not
  speed) -> the grid as a graph -> `build_grid_graph()` in five printed steps (nested loop,
  all four neighbors wrong on purpose, bounds checks, store in `graph`, return +
  `test_grid_graph()`). **Every discussion on the 5-1 to 5-3 pages follows the slides:**
  `**Question n.**`, then `<Reveal title="Answer n" hint="discuss first">`, then
  `<TeacherNote title="Question n">`, after one general "Leading the discussion" note.
  **Decks for 5-0 to 5-2 rebuilt 2026-11-19 (Brad: "the slides follow that same discussion
  path ... one step would be the question, and then the next slide would be a description of
  the answer").** `decks/m5/l01.py` and `l02.py` follow the new pages; every discussion
  ("How far away is everything?", "Where's the path?", "How a computer numbers the grid") is a
  setup slide, then for each question a "Question n of N" slide and an "Answer n of N" slide
  (key rule in a green callout where the page underlines one). The teacher note for that
  step is in the question slide's notes; what to say after the answer is in the answer
  slide's notes. Slide-only grids, one per step, from `decks/m5/fig/make_discuss_grids.py`
  (numbers circled in orange on the answer slide that writes them). 5-0's roadmap table
  uses the new lesson names. The old 5-1 to 5-3 decks (`l03.py`, three pptx) are deleted, so
  `build.py` runs again. The 5-3 deck (`l03.py`, 2026-11-19) follows the new 5-3 page, same
  Question/Answer slides plus a predict slide and a check slide per activity step. The 5-4 and 5-5
  decks were rebuilt the same day to match their pages (Brad: "Yes, update them"): 5-4 opens
  with the obstacles question and answer, 5-5 follows `bfs_distances()` then the walk downhill,
  with predict/check slides for each stage, the five tests and both break-its.
  **2026-12-01 (Brad: the downloadable files didn't match the rewrite):** `build_templates.py`'s
  Module 5 recipe now follows the rewrite: robot.py first changes in **5-3** (GRID GRAPH,
  `build_grid_graph()`, invented `test_grid_graph()`), so the template is
  `robot-after-5-3.py` and `robot-after-5-2.py` is deleted; no `remove_blocked()` anywhere;
  5-5 adds `bfs_distances()` above `compute_bfs_path()` and the tests in page order
  (`test_distances`, `test_bfs_open`, `test_bfs_walls`); class track deletes
  `bfs_distances()` too, `BFS` gets four methods, and tests call `planner.bfs_distances(`.
  Templates, `templates.mdx` and `_module-5-files.mdx` (and the cumulative Module 6 files)
  regenerated and `--verify` passes. The 5-5 teacher copy's tests now print exactly the
  page's expected output ("=== Test 1: no obstacles, ..." headers, no extra header in
  `test_distances()`).
  **2026-12-03 (a reviewer's Module 5 comments; Brad: "do the worth doing list, except the
  sorted graph part. Instead have a quick explanation about dictionaries not coming out in
  sorted order"):** 5-3 Step 5 keeps `for node in graph` (no `sorted()`) and its reveal says
  the order can differ because a dictionary doesn't keep keys sorted or in stored order.
  5-3 shows the `{key: value}` literal ("that's also how Python prints one") and Step 3 adds
  `print(1 in distance)`: `in` on a dict checks keys only. Nodes with 3 neighbors are **side**
  nodes, never "edge" nodes (edge = the line between nodes); figure renamed
  `graph-3x3-sides-xy.svg`. 5-4's build_graph reveal, teacher copy and sample programs use
  the **four-if version** (`if (x, y) not in blocked:` around the body, `and (nx...) not in
  blocked` on each neighbor `if`, no `continue`); the `for dx, dy in [...]` loop is an
  OptionalExtension only. 5-5 opens with "Activity · The to-visit list in Python"
  (`try_to_visit()`: append, `pop(0)`, `pop()`), then Step 2 "Watch the to-visit list"
  (`print(current, to_visit)` on 5-2's 3x3 trace, ROWS/COLS 3 for one run), Step 3 is the
  walk; 55-65 min. 5-2 Answer 2 names the **queue**; 5-5 Break-it 1 names stack/depth-first,
  Break-it 2 may end in `MemoryError`. Trace references say "Lesson 5-2's trace". The
  rangefinder reading in 5-7/5-8 is `ahead_cm`, not `distance` (clashes with BFS's dict).
  Decks l02-l05 and l07 were rebuilt with a stub `cairosvg` (no figures) and their old
  figure pictures copied back in, since cairosvg and the fonts aren't installed; the 5-3
  "grid as a graph" slide picture still says "edge: 3" until a real rebuild.
  **2026-12-03 (Brad: "Do it", 5-3 order):** 5-3 opens with ONE discussion, "What does the
  program have to remember?" (4 Qs: visiting (2,3) needs its number and its neighbors; so a
  number and the neighbors for every intersection; kept by intersection, not position; a
  dictionary). Python's dictionary is introduced once for both (`distance` and a one-line
  `graph[(2, 3)] = [...]`); numbers first only because a number is the simpler value. The old
  "Where does the program keep the neighbors?" discussion (blocked 3x3, "do the checks once")
  is gone; "The neighbors: the grid as a graph" follows the distance activity and builds the
  open grid only. Blocking (figure `graph-blocked-xy.svg`, "(0,1) after (1,1) is blocked"
  check, teacher note on the two halves, wrap-up question) moved to 5-4 Step 2. 5-4's
  OptionalExtension with `for dx, dy in` and `0 <= nx < cols` is cut (and its python-skills
  line). 5-3 meta 60-70 min. Decks l03/l04 rebuilt with a strict stub cairosvg after filling
  `.figcache` from the pictures already inside the committed decks (so no figure is lost).
  **2026-12-06 (Brad: plan on a known map first; "leave out the graph stuff"):** Module 5
  assumes every blocked intersection is known before the robot moves, so the planner works
  out the whole path first and the robot drives it, as in Module 4 (5-1 slide/section "Plan
  first, then drive"; obstacles found while driving come back in 5-7 as "add it to the blocked
  list and work out the numbers again"). 5-1 no longer has "Explain your method to a computer"
  or any "the computer only sees one intersection" framing. It opens a walk-first discussion,
  "What does the planner need to know?" (numbered wall grid `discuss-wall-xy.svg`: Q1 first
  step from S, Q2 always step to a neighbor one less and stop at 0, Q3 only the numbers are
  needed, so the real job is working out the numbers), THEN "How far away is everything?";
  its Q5 numbers the same wall grid from D. 5-2 opens with "Two questions about the walk"
  (ties, why number from D), then writes the walk down as the path; "How a computer numbers
  the grid" starts from "you found all the 2s at once, from the neighbors of the 1s".
  get_neighbors() and BLOCKED in 5-3 to 5-5 are unchanged (no stored graph). Decks l00, l01,
  l02, l07 rebuilt with the stub cairosvg after filling `.figcache` from the committed decks.
- **2026-12-08: MODULE 5 FOLLOWS ANIMATIONS -> STEPS -> WORKSHEET -> CODE (Brad).** 5-1's
  wave section is the pond animation, then the fan-out StepFigure, then four short "what the
  wave does" steps. 5-2's middle (tightened 2026-12-08, Brad: it taught the method four times) is
  "How a computer numbers the grid" with ONE question (which goes next and why: the oldest,
  so the to-visit list, add to the end, take from the front, a queue), then "The steps"
  (Get ready / Repeat 1, 2a, 2b / walk downhill), then "Watch the
  computer do it" (`bfs-worksheet-steps-xy.svg`, from g52downhill.py: Brad 2026-12-08, 880 wide via
  StepFigure's `maxWidth`, the worksheet's steps beside the grid with the one being done bold
  and highlighted, two presses per current intersection, 24 steps; the deck gives one slide
  per step through `'still': True` figure slides), then the ONE paper activity, the wave worksheet
  (`static/printables/lesson-5-2-wave-worksheet{,-key}.pdf`, from
  `scripts/printables/lesson_5_2_wave_worksheet.py`: 4x4, (2,1) and (2,2) blocked, S (0,1),
  D (3,1)). The 3x3 trace table, the plain-prose review and "Be the computer" are gone, and
  "Check your paper against the computer" is now an optional teacher note on the demo
  program. 5-2 is 40-45 min with three knowledge checks.
  5-5's `bfs_distances()` comments are the worksheet's steps word for word, and Step 2 runs
  `test_worksheet()` on the worksheet grid. **Say "current intersection", never "visit"**
  (it matches `current = to_visit.pop(0)`); the discussion figures were renamed
  `current-d-xy`, `which-current-xy`, `to-visit-list-v2-xy`. The
  sample-programs demo traces the worksheet grid. Also 2026-12-08 (Brad: "Do all of it"): 5-3's discussion merges its first two
  questions (4 questions, 10 min), and 5-5 dropped its queue re-explanation paragraph and the
  "Before you type" slide.
- **2026-12-09: MODULE 5's BFS IS THREE LESSONS, NOT FIVE (Brad: his own BFS is 66 lines;
  "I don't want to sacrifice any learning").** Live on main (161449b)
  since Brad said make it live, 2026-12-09. Old 5-1 to 5-5 became:
  **5-1 Finding the Path by Hand** (`lesson-01-finding-the-path-by-hand`, 80–90 min: the old
  5-1 discussions and wave, then old 5-2's "How a computer numbers the grid", the steps, the
  step-through and worksheet 1, `lesson-5-1-wave-worksheet{,-key}.pdf`, no code);
  **5-2 Numbers and Neighbors in Python** (`lesson-02-numbers-and-neighbors`, 90–100 min:
  worksheet 2 Part A walk downhill, the dictionary and `try_distance()`, the grid as a graph,
  worksheet 2 Part B find the neighbors, GRID GRAPH with `get_neighbors()`, then BLOCKED,
  `add_blocked()`/`clear_blocked()` and the blocked check in each `if`);
  **5-3 Implementing compute_bfs_path()** (`lesson-03-compute-bfs-path`, 75–85 min since
  2026-12-10: the to-visit list in Python, the two planner rules, BFS PLANNER with `bfs_distances()` and the
  walk downhill, the five tests and both break-its).
  **5-3 Step 3 "Your own grid" (Brad, 2026-12-10):** an open-grid copy of the wave worksheet,
  `lesson-5-3-your-own-wave-worksheet.pdf` from `scripts/printables/lesson_5_3_your_own_wave_worksheet.py`
  (reuses the 5-1 script's drawing code). The teacher writes S and D and X's two to four
  blocked intersections by hand, different on each copy; students do it on paper, then
  point `test_worksheet()` at their grid and check the printed to-visit list, `print_grid()`
  and later the walk's step count. No answer key: the student's program is the check. The
  walk is Step 4. Worksheet 2 is
  `lesson-5-2-walk-and-neighbors-worksheet{,-key}.pdf` from
  `scripts/printables/lesson_5_2_walk_neighbors_worksheet.py`. Old 5-6 to 5-9 are now 5-4 to
  5-7 (testing-and-swapping, obstacle-detection, building-experience, capstone-project).
  No redirects (Brad: one person uses the course). Image folders `lesson-m5-0N` keep their
  names, so folder numbers no longer match lesson numbers. `g54.py` wrote
  `blocked-list-3.svg`, deleted 2026-12-10 when `add_blocked()` moved to 5-5 (5-5 uses
  `append-vs-assign.svg`). Decks `decks/m5/l00`–`l07`
  rebuilt; l08/l09 deleted. Earlier entries' 5-N numbers mean the old numbering.
  **The deck fonts (Caveat, Patrick Hand, Fira Mono) install fine from fonts.gstatic.com
  into ~/.fonts**, and cairosvg is installable, so a full deck rebuild works in a cloud
  session; no stub cairosvg needed.
- **2026-12-10: THE BLOCKED LIST IS SET IN THE PROGRAM UNTIL THE ROBOT FINDS ITS OWN (Brad:
  "just have them statically assign them ... until they need to add intersections
  dynamically").** Live. Function track: 5-2 adds `BLOCKED = []` under COLS (Step 2 makes
  it `[(1, 1)]`); tests set a layout with `global BLOCKED` then `BLOCKED = [...]`; there is
  no `clear_blocked()` anywhere. `add_blocked()` first appears in 5-5's OBSTACLES skeleton
  (append inside an `if`, no `global`, and 5-5 asks why), tested by `test_add_blocked()`.
  5-6/5-7 have no `KNOWN_OBSTACLES`: Run 2 types the printed list into the `BLOCKED` line.
  Class track: `BFS.__init__(self, rows=4, cols=4)` sets `self.blocked = []`; tests set
  `planner.blocked = [...]`; `Manhattan` gets `__init__` with a never-read
  `self.blocked = []` in 5-3; `BFS.add_blocked()` arrives in 5-5 (prose only on the page,
  `build_templates.py` has it as `BFS_ADD_BLOCKED_*`). 5-4 class harness: `run_all_tests`
  sets `HARNESS_BLOCKED = [...]` then `planner.blocked = HARNESS_BLOCKED`; `check_path`
  reads `HARNESS_BLOCKED`; no `block`/`clear`/`slow` helpers. Module 6 the same way:
  `SLOW_EDGES` is a list tests set with `global SLOW_EDGES` (no `add_slow_edge`/
  `clear_slow_edges`); `Dijkstra` methods are get_neighbors, add_blocked, weight,
  dijkstra_distances, compute_path; Manhattan and BFS `__init__` gain a never-read
  `self.slow_edges = []` in 6-5; the harness does `planner.slow_edges = SLOW_EDGES`.
  Figures renamed `run1-run2-xy-v3.svg`, `capstone-thread-xy-v3.svg`, `three-planners-2.svg`;
  `blocked-list-3.svg` deleted. Harness results unchanged (4/7, 6/7, 7/7).
- **2026-11-28: 5-1 check on stopping the wave at S (Brad: leave the animation, "add a knowledge
  review question about cutting it off as soon as the start is reached").** New last check on 5-1,
  after "The wave on a bigger grid" (answer: yes, numbers after S are never used), with a teacher
  note on why the animation keeps going (shape only; 5-7 replans from scratch; 5-2's loop is
  simpler). Same check in `decks/m5/l01.py`; 5-2 Question 3's teacher note and deck notes point
  back to it.
- **2026-11-19: guided discussions open 4-2 and 4-4 (Brad: "Add both").** 4-2 "Discuss · Where
  does the path go?" (8 questions on S (0,0), D (2,3): fewest blocks, the list without S,
  one number changes by 1, stop when x matches, Leg 2 and the four directions, edge cases,
  length = steps across plus steps up or down, does across-first matter) replaced "One step at
  a time"; 4-3 still writes west and south. Manhattan distance is NOT named in 4-2 (cut from
  Module 4 Nov 11; 5-1 names it). 4-4 "Discuss · Driving the path" (4 questions: which way to
  face, compare the two positions, turn right once or twice, then drive) sits before "Heading is
  a number"; the driving discussion is kept separate from the planner one on purpose (Brad: the
  planner is done top-down with driving stubbed). Same page pattern as 5-1 (Question n, Reveal,
  TeacherNote) and the same deck pattern (setup slide, then Question n of N / Answer n of N,
  ask()/answer() helpers in decks/m4/l02.py and l04.py). Grids: `scripts/figures/m4discuss.py`
  -> `static/img/lesson-m4-discuss/`, used by pages and decks. 4-2 is now 60-75 min, 4-4 65-75.
- **2026-11-15: THE TOP-DOWN TRIAL IS NOW MODULE 4 (Brad: "Replace module 4 with the trial
  version").** It lives at `docs/module-04-manhattan`; the old bottom-up Module 4 is only in
  git history (last on main at `ca490e9`). Old lesson URLs 404 (no redirects plugin).
  Explanations the old module had and the new one needed were carried over (paper test
  named in 4-2, the caller passes `start` in 4-2, path length and "edge cases need no code"
  in 4-3, `ValueError` on a count mismatch in 4-1, index loops and `for x, y in` in 4-7,
  `-1 % 4` in 4-6's challenge note). Everything below written about "the trial" or "the
  standard Module 4" predates the swap: the trial's rules now ARE Module 4's.
- **2026-11-14: THE MODULE 4 TEST IS TOP-DOWN ALL THE WAY, PYTHON TAUGHT AS NEEDED (Brad).**
  Written while it was a trial at `docs/test-module-04`. Brad's goal: students write the highest-level
  code first and as soon as possible, each stub prints enough to verify the program, and
  tuples and lists are explained where the program needs them, with a high-school-level
  understanding by the end. The first cut (2026-11-13) still opened with the two standard
  data lessons, so the main program arrived on day 4; those two lessons are now dissolved.
  **Order:** 4-0 Big Picture · 4-1 The Main Program (tuple and list literals, `for item
  in list`, two-value return and unpacking; `test_delivery()` over two stubs) · 4-2 A
  Path That Grows (`[]`, `append()`, `len()`, `x, y = start`, tuples can't change; east
  given, north written) · 4-3 Every Direction (`==`, `run_test()` run BEFORE the fix,
  west and south, the three promises) · 4-4 The Driver (indexing, `HEADING_NAMES`,
  `get_desired_heading()`, `drive_path()`) · 4-5 Turning · 4-6 On the Robot · 4-7 Tuples
  and Lists: What You Now Know (consolidation, predict-then-run assessment, references
  and "assigning versus changing"; Module 5 relies on the references section).
  **Rules for this module:** stub signatures never change (heading rides along from 4-1,
  explained in 4-4); a concept is taught in the lesson that first needs it and nowhere
  earlier (4-0's teacher note has the table). Every printed output block was produced by
  running the lesson's code. The tree figure is
  `lesson-m4t-00/decomposition-topdown-v2.svg` from `scripts/figures/fdecomp_topdown.py`.
  **Aligned to Brad's own mockup the same day** (`manhattan_mockup.py`, his print-only
  version of the whole program):
  - **The prints are his, and that set is the right amount (Brad).** "It lets the students
    see exactly what the robot will do, including each turn ... More print statements
    would make it too verbose and might not get used. Fewer and it might not be obvious."
    Per leg: `computing path from: A to: B` (printed by the planner, stub and real), the
    path, one `moving: from A to: B heading: E` per step, one `turning clockwise` per
    quarter turn, `tracking to intersection`, then `new position: P heading: H`. Flat, no
    indentation, no `STUB` prefixes, no end-of-run line. A stub prints what the real
    function will print (4-1's driver stub prints the `moving:` line without a heading;
    4-4's `turn_to` stub prints `turning: from N to: E`). The final run is 77 lines, the
    same count as his mockup. Don't add prints. The heading shows as a letter from 4-4 on
    (that is what `HEADING_NAMES` and the indexing lesson are for); in 4-1 to 4-3 it is the
    number 0.
  - **Main-program names are his:** `robot_position`, `robot_heading`,
    `delivery_destination`, and `DELIVERY_STOPS` (capitals, the course rule for file-level
    settings; his was lowercase). Function parameters keep different names on purpose
    (`start, destination`; `current_position, current_heading`): his mockup reused
    `robot_position` as both the global and the parameter, which hides 4-1's lesson that
    assigning inside a function doesn't change the caller's variable.
  - **Positions are unpacked everywhere, driver included** (`x, y = position`,
    `next_x, next_y = next_pos`). Indexing is taught in 4-4 for `HEADING_NAMES` only, with
    a tuple shown once for comparison.
  - **`get_desired_heading()` uses four plain comparisons (Brad, 2026-11-14):**
    `if next_y > y: return 0`, `next_x > x` 1, `next_y < y` 2, `next_x < x` 3. No
    subtraction, no `and`: it finds the one number that changed and trusts the planner's
    tests for adjacency. (The old module tested both differences; the "FAIL WHERE THE
    PROBLEM IS" entry below describes that version.) The optional "Catching
    mistakes early" extension keeps the `raise`, which now fires only for a move that goes
    nowhere (a path that includes the start), and says plainly that a diagonal or a
    two-block jump still gets a heading. Without the raise, the failure is a `TypeError`
    at `HEADING_NAMES[None]` on `drive_path()`'s print line, not a spinning robot, so
    `raise-spin.svg` is not used.
  - **Kept from the module, not his mockup:** the driver is still split into
    `get_desired_heading()` (optional `raise`) and `turn_to()`
    (the `% 4` loop), because the split is what gives 4-4 and 4-5 their stub-then-fill
    steps; `x = x + 1`, not `+=` (no lesson teaches it); comma prints, not f-strings;
    `track_to_intersection`, the Module 2 name, not `track_to_cross`.
  - 4-1's pose figure is `lesson-m4t-01/pose-robot.svg`, written by the end of
    `scripts/figures/fpose.py` (the standard `pose.svg` is unchanged).
  - **Its materials (since the 2026-11-15 swap).** *Decks:* `scripts/slides/decks/m4/l00.py`
    to `l07.py` (4-0's tree slides are `decks/m4/fig/topdown-decomp-1..4.svg`, from
    `fdecomp_topdown.py`); every code line on a slide matches its lesson. Image folders
    `lesson-m4t-00/01` keep their names; `lesson-m4-0N` folder numbers no longer match lesson
    numbers. *Templates and sample:* `build_templates.py`'s Module 4 recipe builds 4-1 to 4-6
    (4-7 adds nothing to `robot.py`). Function track = Brad's lessons exactly. Class track
    builds the `Manhattan` class at 4-3 and the `Navigator` class at 4-6 (with `planner` and
    `navigator` objects), because Modules 5 and 6 need both; the fake stubs stay in the
    file. `--verify` runs `test_planner` (5 PASS), `test_headings` and `test_delivery`
    (ends `new position: (0, 0) heading: S`). When a Module 4 lesson changes: rebuild its
    deck, re-run `build_templates.py --verify`, and re-run the deck code check.
  - Brad's own mockup (`manhattan_mockup.py`) is not in the repo. On 2026-11-14 he asked
    for it refactored with `get_desired_heading()` and `turn_to()` as their own functions;
    that version was sent to him, not committed.
- **2026-11-10: Module 4 lessons 4-5 and 4-6 merged (Brad: "Fold into 4-6").** The new
  4-5 is "Naming and Testing the Planner" (`lesson-05-naming-and-testing-the-planner`):
  the rename, the docstring and three promises, then run_test() and the six-case suite.
  The old "told, not remembered" section was dropped (Brad: position is a parameter,
  so it's obvious); 4-4 now says in a few sentences that the caller supplies the start.
  `test_from_everywhere()` was dropped with it. Old 4-7 to 4-9 are now 4-6 to 4-8
  everywhere (files, decks, image folders `lesson-m4-0N`, templates, cross-references).
  Anything older in this file that says 4-6 to 4-9 means the pre-merge numbers.
- **2026-11-11: Manhattan distance cut from Module 4, then 4-1 and 4-2 merged (Brad).**
  "Get rid of the manhattan distance stuff", "Module 4 only": 4-1's Counting steps section
  and 4-2's `compute_distance()` activity are gone; 4-3 says "steps across plus steps up
  or down"; Module 5-1 now introduces the term Manhattan distance itself, and 5-6's
  `manhattan_distance()` stays. Then "merge the coordinates and tuples lessons": the new
  4-1 is "Coordinates and Tuples" (`lesson-01-coordinates-and-tuples`, 60–70 min, grid on
  paper then tuples). Old 4-3 to 4-8 are now 4-2 to 4-7 everywhere (files, decks, image
  folders, deck figures, templates, printables, cross-references). Anything older in this
  file that says 4-2 to 4-8 means the pre-merge numbers.
- **2026-11-10: planner parameters are `(start, destination)` everywhere (Brad).** 4-4's
  `compute_path(start, destination)`, 4-5's `compute_manhattan_path(start, destination)`,
  BFS, Dijkstra, the class `compute_path(self, start, destination)`, and the test helpers
  (`run_test`, `run_path_test`, `run_no_path_test`, `check_path`, `check_cost`, `compare`,
  `bfs_rings`, `dijkstra_distances`). The
  4-5 rename changes only the name, so it is a short paragraph, not an activity. Callers
  still pass the robot's pose variable `position` (and `navigator.position`); pose functions
  (`desired_heading`, `drive_path`, `navigate`, `path_cost`) keep `position`.
- **Module 1 style rules applied in the 2026-09-15 review** (keep enforcing):
  the middle header chip names the TOPIC, matching Modules 2–5 ("while loops",
  "Python data"). Module 1's reads "Blockly Foundation" (1-1 to 1-5), "Driving
  Challenges" (1-6, 1-7) or "Transition to Python" (1-8 to 1-12) — **the "Phase A ·
  / B · / C ·" prefixes were dropped 2026-09-20** (Brad: only Module 1 had phases,
  so the letters implied a course-wide scheme that doesn't exist; the grouping
  labels stay because Module 1 really does change tools partway through).
  **WAIT FOR BUTTON — ON PROGRAMS STUDENTS RUN, NOT ON EVERY SNIPPET (Brad,
  2026-09-23).** A program students type in and press RUN on starts driving the
  instant it uploads, so it opens with Wait for button press /
  `board.wait_for_button()`. An *illustrative* snippet — a three-line
  block-to-Python comparison, a `def` shown on its own, a loop body with no
  imports, a deliberately broken fragment to debug — does **not** get one: it is
  never run as printed, and the extra lines bury the one idea the snippet exists
  to show. Judge by "would a student paste this and press RUN?", not by whether
  the text contains a drive call. Applied to M1 L8 (its Activity got the wait; its
  four teaching snippets deliberately did not) and M1 L12 (the project skeleton, at
  the top of its run section); M1 L10's only complete program already had it, and M1 L11 is
  all definitions and fragments, so neither needed anything. Same judgement was
  used for the M3–M5 sweep on 2026-09-22, where two fragments were left alone on
  purpose. **⚠️ Still open:** five of the nine composed Blockly programs omit the
  block (L3 ×2, L7, L8, L10 — L3's first one is the deliberate copy-paste "before"
  figure, so judge it on its own). Python editor is
  **XRP Code for everything** — Blockly first, then MicroPython files in the same
  browser editor (`File → New File` → MICROPYTHON; filesystem left, editor middle,
  shell bottom; green RUN button). **Corrected 2026-09-19:** earlier notes and
  four lessons said VS Code + the MicroPython extension, which came from the
  source repo and is not what the course uses. If you see VS Code anywhere, it's
  a leftover;
  student-facing "on paper first" step in L2 and "say it in English first" in L3;
  3–4 objectives per lesson. **Connecting (L1 Part 2, 2026-09-17):** XRP Code
  connects over **USB cable or Bluetooth** — every robot needs one USB connection
  first (that's how XRP Code installs/updates its MicroPython), after which it
  pairs wirelessly by its per-robot ID shown under the RUN button. Bluetooth needs
  a Chromium browser (Chrome/Edge); low battery kills Bluetooth first; a running
  program can block pairing (press reset). Don't describe uploading as USB-only.
  **No trailing stop (Brad, 2026-09-17):** motors stop automatically when a
  program ends, so NO program ends with **Stop motors** / `drivetrain.stop()`.
  Keep stops only where they're functional mid-program (stop → turn; a
  `track_until_cross()` that ends its motion before returning).
- **M2-L6 DRIFT DIRECTION (fixed 2026-09-22).** With black = 0.8, the sensor reading
  high is the side the LINE is on, so the robot is on the **other** side: left sensor
  high → the robot drifted **right** → steer left. The lesson had this inverted in six
  places (including the teacher's reference card) while the code was correct, so
  nothing failed and the explanation was still wrong. If you touch two-sensor
  material, derive the direction; don't copy a remembered table.
- **DIJKSTRA TAKES A GRID SIZE (fixed 2026-09-22).** `Dijkstra.__init__` is
  `(self, start, blocked, rows=4, cols=4)` and `build_graph` reads `self.rows` /
  `self.cols`. The defaults keep `Dijkstra((0,0), [])` working, and the 3×3 that L5-3
  traces by hand is now reachable — which L5-5 has always instructed students to test
  against. Verified by running the assembled class: 16/15/14 nodes on the 4×4, 8 on
  the 3×3, 6 steps across a clear 4×4, and the 3×3 route matches L5-3's hand trace
  with the start dropped. `Manhattan` still takes only `start`; that constructor
  difference is real and is the open question in REVIEW's section 2.
- **`Kp` KEEPS ITS CAPITAL — the one exception to snake_case (Brad, 2026-09-24).** The
  proportional gain is `Kp` everywhere: L2-5, L2-6, L2-7, and as `self.Kp` in L2-9 and
  L2-10, which previously used `self.kp` and made the course disagree with itself. It is
  the ONLY name in the course that departs from L1-9's rule, and a `<Callout kind="note">`
  at its first use in L2-5 says why rather than leaving students to notice the
  contradiction: every control-systems text, datasheet and paper writes the proportional
  gain as K-sub-p, so `kp` would be more Pythonic while quietly cutting the link to
  everything a student will ever read about PID tuning. The rule as stated there: *name
  your own variables the Python way; when a name comes from the engineering world rather
  than from you, keep the engineering spelling.* If a second such name ever appears, it
  joins that sentence — don't start a second explanation somewhere else. L1-9 is
  deliberately left alone; the exception is explained where it is met, not pre-empted.
- **NO FILE PERSISTENCE — THE BLOCKED LIST IS CARRIED BY HAND (Brad, 2026-09-27).** M5 L8
  used to save and load `obstacles.txt` with `save_obstacles` / `load_obstacles`. That is
  gone. Run 1 **prints** what it discovered; the student **types that list into the top of
  the program** for Run 2 and hands it to the planner with `set_blocked_intersections()`.
  Rangefinder discoveries during a run still go through the same setter, unchanged.
  **Why it is better, not just simpler:** the lesson's claim is "same algorithm, better
  data", and copying the list across makes the student the one supplying the better data —
  they do the point with their own fingers. It also keeps a module about graph search from
  spending a section on `open`, `with`, line parsing and `FileNotFoundError`, none of which
  appear anywhere else in the course. The lesson says plainly that a real system would do
  this for itself, and that *what* gets carried is identical either way.
  **This removed the course's last `try`/`except` and its only `with`**, which settles the
  inconsistency with L4-7's decision not to teach exception handling.
  **Touched:** L5-8 (the activity, its knowledge check, objectives, meta chip 'Memory +
  file I/O' → 'Better data, same algorithm', wrap-up, both teacher notes, Resources) and
  L5-9 (objectives, the brief, the program skeleton, the thread paragraph and its check, the
  simulation note, the rubric row, the demo check, wrap-up, teacher note).
  `grep -rn "obstacles.txt\|save_obstacles\|load_obstacles" docs/` should stay empty.
- **OBSTACLES ARE TOLD TO THE PLANNER, NOT PASSED TO IT (Brad, 2026-09-24).** `Dijkstra`
  is `__init__(self, start, rows=4, cols=4)` with `self.blocked = []`, plus
  `set_blocked_intersections(blocked)`, which stores the list **and rebuilds the graph**.
  Both lines matter: `build_graph` builds *around* the blocked nodes in one pass (it does
  not build-then-prune, and L5-4 argues for that), so storing a new list without rebuilding
  leaves routes through a node you just blocked.
  **Why:** `Manhattan(start)` and `Dijkstra(start)` are now created identically, so the
  L5-6 swap really is one word — the interchangeability the philosophy page has promised
  since Module 4. The deeper reason is that obstacles are something a planner *discovers*
  while driving, not part of what it is; `start` is identity, `blocked` is knowledge.
  **Rejected:** giving `Manhattan` optional `rows`/`cols` to make the signatures match
  character for character (Brad proposed it). Manhattan's arithmetic works on any grid and
  would never read them, so they would be parameters that lie about what the class needs;
  the call sites already match, which is the only place matching matters. If Manhattan ever
  gains an off-grid `raise` (the L4-7 convention) they become real — a separate decision.
  **Touched:** L5-4 (constructor comparison flipped to "the same", the setter section, both
  knowledge checks, Step 3, the InfoCard pair, wrap-up, exit ticket), L5-6 (both test
  snippets, the swap activity), L5-7 and L5-9 (reactive loops now tell the existing planner
  rather than building a new one each time). `grep -rn "Dijkstra(" docs/` should show no
  call passing a blocked list positionally.
  **`__init__` calls the setter with `[]`** rather than calling `build_graph` itself, so
  `build_graph()` is invoked from exactly one place in the class. "A brand-new planner is
  one that has been told there is nothing in the way" is both true and one fewer thing to
  keep in sync. Brad spotted that the graph is therefore built twice whenever a setter call
  follows construction; that is intentional and costs a 16-entry dictionary, and the
  constructor build is not redundant in general — `Dijkstra(start)` with no obstacles ever
  mentioned is exactly what L5-6's clear-grid test and the swap itself rely on.
  **Do NOT make the setter prune the existing graph instead.** Deleting the blocked keys
  and removing them from neighbor lists is a one-way door: `set_blocked_intersections([])`
  after a block can no longer restore the node (verified — the graph stays at 15). It would
  appear to work in this course only because the blocked list happens to grow and never
  shrink within a run, which is an invariant nobody wrote down; the rebuild has no such
  dependency and matches the taught semantics that the list handed over is the complete set.
  **The subtlety that is now taught rather than tripped over:** the planner holds a
  *reference* to your blocked list (L4-3), so appending to yours updates `self.blocked`
  immediately — but `self.graph` was computed earlier and nothing rebuilds it by itself.
  That is exactly why the setter exists, and L5-4's teacher note stages the mistake
  deliberately.
  **Verified** by assembling the class with L5-5's `compute_path` and running it: 16/15/14
  nodes, 8 on the 3×3 from L5-3's hand trace, the setter replacing rather than accumulating,
  Dijkstra matching Manhattan's 6 steps on a clear 4×4, the L5-6 obstacle test avoiding both
  blocked nodes, and a mid-journey reroute going around a newly discovered obstacle.
- **L1-6's FIGURE-EIGHT IS "EARTH – MOON – EARTH" (Brad, 2026-09-24).** Brad has run this
  with students before: tape an Earth and a Moon to a whiteboard panel 18–24 in (45–60 cm)
  apart, orbit the Moon, cross to the Earth, orbit it the other way, cross back and rejoin.
  Same figure-eight, but a mission gives students a reason to care whether the robot ends up
  *pointing the right way*, which is the part that teaches heading — "your eight is
  lopsided" gets a shrug, "you missed the Earth" does not.
  **Both bodies are drawn the same size (Brad).** Not remotely true and entirely deliberate:
  equal bodies mean equal orbits, so one pair of Straight/Turn numbers serves both loops.
  The not-to-scale note is on the printable and in the lesson so nobody learns it wrong.
  **Two SVGs, and they are not interchangeable:** `earth-moon.svg` is the tight inline
  figure (both discs plus the dashed flight path, 680×300) and `earth-moon-cutouts.svg` is
  a US-Letter print sheet with cut lines and center crosses, linked from the lesson's
  Resources. The print sheet was inlined first and rendered as a page of whitespace — a
  printable is not an illustration.
  **The flight path is real geometry, not a freehand curve (Brad, 2026-09-24).** The first
  version was drawn with beziers and he was right that it looked wrong — flat on the
  outsides, oblong on the insides. It is now two true circles of radius `r` with centers
  `2d` apart, joined by their **internal common tangents**, which meet at the midpoint. A
  tangent leaves at angle `t` where `sin(t) = r/d`, so `t = 45°` exactly when
  `d = r / sin 45° = 1.4142 r`. The drawing uses r = 116, d = 164. The derivation is in a
  comment at the top of the file — keep it there if the art is ever redrawn.
  **The two kinds of move are drawn differently, and that is load-bearing (Brad,
  2026-09-25).** Drawn as one dashed path the crossings were geometrically straight and
  *visually invisible*: a tangent joins an arc smoothly, so the eye reads a single
  continuous curve and Brad reasonably reported that the picture had no straight sections
  in it. The arcs are now dashed (Arcade + Sleep — timed, approximate) and the crossings
  solid and thicker (a `Straight` block — measured, repeatable), with open dots at the four
  tangent points marking where one becomes the other. That happens to be the lesson's own
  finish/don't-finish distinction, so the figure now teaches the four-move table beneath it.
  Don't merge it back into one path for tidiness; the file says so too.
  **That geometry then gave the lesson two numbers it had been guessing at.** Each tangent
  touches its circle 135° round from the center, leaving a **270° arc** on the outside — so
  "three-quarters of a turn per swing" is exact, not a starting estimate, and the lesson now
  says so. And the bodies belong `2d = 2.83r` apart, i.e. **about 1.5× the orbit's
  diameter** (a 14-inch circle wants them ~21 inches apart), which is its own Callout. The
  18–24 inch spacing already in the lesson happened to match; the rule is now stated rather
  than implied.
  **The program mixes block kinds on purpose:** the crossings are `Straight` blocks (they
  *finish*, so they land the same every run) and the orbits are Arcade + Sleep (they don't,
  so they need timing). That is this lesson's own finish/don't-finish distinction doing
  real work, and the lesson says so.
  The Apollo free-return trajectory really is a figure-eight and really did bring Apollo 13
  home; it's a real-world card and a line in the teacher note, deliberately not a section.
- **ARCADE'S FIRST FIELD IS `Straight`, NOT "speed" (fixed 2026-09-24).** The real block
  reads `Arcade  Straight: [0.8]  Turn: [0.2]` — checked against the dictionary art in
  `static/img/blocks/arcade.png`. M1 L6 had been calling it "speed" throughout, which is
  what it *means* but not what a student sees on the block, so §6's real-vocabulary rule
  was being broken in the one lesson that introduces it. L6 now names both fields on first
  use ("**Straight** — how fast it drives forward (this is the one people call *speed*)")
  and uses `Straight`/`Turn` everywhere after. **Module 2 is deliberately unchanged:**
  there it's Python (`drivetrain.arcade(base_effort, correction)`) and the argument names
  are the author's own, so "speed" is fine there.
- **`turn_to()` IS A LOOP, NOT `(desired - heading) % 4` (Brad, 2026-10-21).** The
  required version turns clockwise a quarter at a time until the heading matches:
  `while heading != desired: turn_clockwise(); heading = (heading + 1) % 4`, then
  `return heading`. It reuses Module 2's loop-until-a-condition shape and needs only the
  odometer wrap, not `%` on a negative number. It always turns clockwise, so South to East
  is three right turns; that is accepted on purpose. Turning whichever way is fewer turns
  is an **optional** challenge at the end of L4-8 (answer in a teacher note: check
  `desired == (heading + 3) % 4` first, turn counterclockwise once and set `heading`, and
  the loop then has nothing to do). Do not make the shortcut required again without Brad.
  Knock-on: with the loop, `turn_to(heading, None)` spins forever instead of raising a
  TypeError, so L4-7's "Say so when you can't answer" now tells that story
  (`raise-spin.svg`). The 4-8 paper test runs the same loop with prints.
- **GRID COORDINATES ARE (x, y) WITH (0, 0) AT THE BOTTOM-LEFT (Brad, 2026-10-22).**
  From Module 3 on, (0, 0) is the corner **nearest the student** as the grid lies in front
  of them; **x** counts across to the right (East), **y** counts away from the student
  (North, up the page). (1, 0) is one to the right of the origin, (0, 1) one away. Headings
  are unchanged as numbers (0 N = y + 1, 1 E = x + 1, 2 S = y - 1, 3 W = x - 1), and the
  usual start, (0, 0) facing North, now points *into* the grid. This replaced
  **(row, column) with (0, 0) at the top-left, rows counting down** — don't restore it.
  **How it was converted, and why nothing broke:** every tuple kept its numbers. Only the
  meaning changed (first number row -> x, second column -> y), which is a rotation of the
  grid, so adjacency, every path, step count, BFS ring and Dijkstra cost are identical as
  tuples (checked: all three planners, all 256 start/destination pairs, five obstacle
  layouts). What changed: direction words ("down" -> right/east, "right" -> up/north, "same
  row" <-> "same column"), `desired_heading` (`x_diff`/`y_diff`, y + 1 is North),
  `compute_manhattan_path` (`x, y`; x first, then y — same tuples as "rows first"),
  `build_graph` (`for x in range(cols): for y in range(rows)`; neighbor order **left,
  right, down, up**, same tuples as the old up/down/left/right), `print_grid` (prints the far
  row first, y labels down the left, x labels along the bottom; `for i in range(rows): y =
  rows - 1 - i` rather than a negative-step range), every heading-dependent output (4-7
  `test_headings`, 4-8 traces, 4-9 leg headings, 5-7 "facing E"), every printed grid, M3's
  start corner (bottom-left facing away; the L and square figures turned with it), and M6's
  running example — the slow segment (0, 1)-(0, 2) is now on the **left edge, x = 0**, and its
  test names are "open grid"/"slow grid". `weight()` unpacks `(end1, end2, cost)`, not
  `(x, y, cost)`, because x and y now mean the two numbers inside one intersection.
  `ROWS`/`COLS`/`rows`/`cols` keep their names: x runs 0..COLS-1, y runs 0..ROWS-1.
  **Figures:** the 29 grid figures in M3-M6 were redrawn and renamed `*-xy.svg` (the §12
  cache rule). The figure generators map a tuple `(a, b)` to screen
  `(x0 + a*sp, y0 + (n-1-b)*sp)`; any new grid figure must do the same.
- **FAIL WHERE THE PROBLEM IS — `raise` on impossible input (Brad, 2026-09-24).** A
  function that cannot answer the question it was asked ends with a `raise`, not an
  implicit fall-off-the-end. Three places do this and they are the whole set:
  `desired_heading` in **L4-7** and again in **L4-8**, and `get_next_intersection` in
  **M5 L7**. All three were silently returning `None`, which then travelled — `None`
  into `turn_to` spins the robot forever (`self.heading` is only ever 0–3), and `None`
  into `blocked_list` corrupts the graph the planner reasons about without crashing
  anything.
  **L4-7 owns the teaching**, in a section called "Say so when you can't answer"; the
  other two cite it in a sentence. The point Brad asked for, and the one to keep if this
  is ever rewritten: *checking for failure conditions puts the error where the problem
  is, which is what makes it findable.* The worked example is that the symptom of the
  missing check appears in `turn_to`, which is completely correct — so a student hunting
  the bug reads the one piece of code that isn't wrong. Implicit `None` on fall-through
  is named explicitly there too; it is a beginner trap and that is the place it bites.
  **The four conditions now test BOTH differences** (`col_diff == 0 and row_diff == -1`
  …). The original one-sided form looked equivalent and wasn't: (2,1) → (3,3) has
  `row_diff` of 1, so it returned South and never reached the `raise` for a pair that is
  plainly not a step apart. A check with a hole in it is worse than none, since the
  section's whole claim is that the error lands where the problem is. It also writes down
  the lesson's own "one change at a time" premise. Verified against every case the lesson
  states, including the four knowledge-check pairs.
  **Deliberately NOT taught:** `try`/`except`. Students never catch these — they read the
  message. As of 2026-09-27 the course contains **no** `try`, `except` or `with` at all: the
  only one had been M5 L8's `load_obstacles`, and that went when file persistence did (see
  below). So `raise` is now the course's whole exception story, which is the intended shape.
  Don't turn L4-7 into an exceptions lesson; its teacher note says so.
  **Rejected alternative:** returning a sentinel like `-1`. It reproduces the same bug —
  `turn_to(-1)` loops forever exactly as `turn_to(None)` does — so it only helps at call
  sites that remember to check, and it puts error-handling noise into the very lessons
  whose point is that the main program reads as a list of intentions.
  **Unverified:** an uncaught exception mid-drive leaves the motors running until the
  program dies. §9's "motors stop when a program ends" rule should cover it, but that
  rule was written about normal termination — worth one check on a real robot.
- **VARIABLES, EXPRESSIONS AND SCOPE (Brad, 2026-09-21).** Before this, nothing in
  the course explained what a variable is: the first assignment students met was
  `drivetrain = …` in L1-8, presented only as "make an instance", and `snake_case`
  appeared nowhere in the repo. **L1-9 · Variables & Expressions** now owns it —
  **the memory-location model (Brad, 2026-09-23)** — memory is a bank of
  **locations**, each holding one value and each carrying a number called its
  **address**; a variable is one of those locations with a **name** you chose; `=`
  works out the right side and *stores* the result there; reassigning *overwrites*
  what was there. The picture is a wall of **post office boxes** (Brad's, and it is
  load-bearing — see below), with the **processor as the clerk**: nothing goes into
  a location or comes out of one except through it. That is what makes
  `count = count + 1` explainable — the processor reads the location, adds one,
  writes it back, same location twice in one line.
  **Two framings that were tried and rejected, in order:** "a name attached to a
  value" (Brad, 2026-09-21 — confusing, and it makes `count = count + 1` unexplainable)
  and then "a labeled box" (Brad, 2026-09-23 — accurate enough but it has to be
  *retracted* in L4-3, where the box turns out not to contain the list). Don't
  restore either.
  **Why post office boxes specifically:** the number is printed on the front and is
  separate from the contents, so the address is visible from L1-9 onward without
  being used. That makes L4-3 an **extension** rather than an amendment — no sentence
  from L1-9 becomes false when references arrive, which is the whole reason for the
  model. So: L1-9 shows the addresses on the figure and says in one sentence that
  they exist and aren't needed yet; L4-3 is where they do work. Don't teach addresses
  in Module 1, and don't hide them from the diagram either.
  **The honest caveat, for whoever edits this next:** in MicroPython *every* variable
  holds a reference, integers included. "Numbers live in the location, lists live
  elsewhere" is itself a simplification — it is safe only because ints are immutable,
  so no student experiment can catch it out. It was chosen over the fully accurate
  version because it never needs taking back. Do not "correct" L1-9 into a lecture on
  object identity.
  **Figures — three, and they do different jobs.** L1-9 opens with
  `static/img/lesson-09/memory-post-office.png`, Brad's illustration of a post office
  wall, which carries the *analogy*; then
  `static/img/lesson-09/memory-locations.svg` carries the *mechanism* (a bank of five
  locations drawn as box doors: address plate on top, value inside, red name card at
  the bottom; two unnamed). L4-3 has
  `static/img/lesson-m4-03/two-names-one-list.svg` (`path` and `same_path` both
  holding `5120`, arrows to one list). The two SVGs are hand-drawn in the course
  palette per §12.
  **The PNG was repaired before use and the original is not usable as supplied.** It
  is AI-generated, and every box label came out as garbled squiggles — fatal for a
  figure whose subject is *the boxes have numbers*. The plates were detected as
  near-neutral rectangles, refilled with their own sampled tone and repainted with
  real numbers (101–105, 111–113, 121–125, …, one series per column), then the
  leftover garbled marks sitting directly on the box fronts were inpainted with the
  surrounding tan. If it is ever regenerated or replaced, that pass has to be redone —
  check at the rendered width (~549 px), not at full size, and in particular check for
  stray glyphs *above* a plate rather than on it.
  **The rest of the lesson covers:** reassignment including
  `count = count + 1`, snake_case, the Capitalized-class / lowercase-instance
  convention (which had been living in a teacher note only), arithmetic operators,
  precedence and parentheses, and one note on `/` always giving a float. Its
  examples are deliberately real lines from later lessons — `size = 20 + square * 5`
  (L1-10) and the threshold midpoint `(white + black) / 2` (L2-1) — because a
  precedence mistake raises no error, it just produces a wrong number.
  **Deliberately NOT in it:** comparison operators (`<`, `==`, …) stay in L2-2
  where a `while` condition first needs them, and `//` and `**` are never used
  anywhere in the course so teaching them would be padding. **`%` is the exception
  and the note here used to be wrong:** it appears exactly once, in M2 L5's
  throttled-print line (`i % 50 == 0`), and until 2026-09-24 nothing anywhere had
  said what it does. It is now explained in one sentence *at that line* rather than
  taught in L1-9, because one use does not earn a section — but if a second use ever
  appears, move it into L1-9's operator list. The activity is
  robot-free (predict, then `print()`), which makes it the lesson to reach for when
  hardware or batteries are unavailable.
  **Scope lives in L1-11,** rewritten the same day. The old lesson asserted "local"
  in an objective and discharged it with a single quiz question — while its own
  example called `drivetrain` from inside a function, which flatly contradicts the
  naive reading. The rule taught is **local first, then look outward**: locals and
  parameters die when the function returns, a function *can read* an outer name
  (this is why one `drivetrain` at the top serves every function), and *assigning*
  to an outer name makes a new local instead — which is the gap `self.` closes in
  Module 2. Don't simplify this back to "functions can't see outside themselves",
  and keep `global` out of the course; it is needed nowhere. *(Amended 2026-10-14:
  the source's 2-8 teaches `global` for `set_threshold()`, and the design review
  kept that — see the decisions doc, D7. It is still needed nowhere else, and the
  planner design was shaped so `add_blocked` doesn't need it either.)*
- **SENSOR FUNCTIONS COME BEFORE THE ROBOT DRIVES ON THEM — M2 L7 AND L8 SWAPPED
  (Brad, 2026-10-15).** Brad: "They should have written the functions they needed in
  the line sensor section", and "write all the line sensor functions at the same time,
  and test them as they are written, so when they go forward and do line tracking they
  have everything they need written and tested." So the order is now **2-7 Sensor
  Functions** (`lesson-07-sensor-functions.mdx`, was 2-8) → **2-8 Detecting
  Intersections** (`lesson-08-detecting-intersections.mdx`, was 2-7) → 2-9. Mentions of
  "M2 L8" / "2-8" dated before 2026-10-15 elsewhere in this file mean the sensor-functions
  lesson, and "2-7" the intersections lesson. What changed inside them:
  - 2-7 introduces the cross itself (it used to be a lesson later) so `is_at_cross()`
    can be tested on real tape the moment it's written; the activity is one function,
    one test with a print loop and the robot slid by hand (steps 1–5, `set_threshold()`
    last). The file is `lesson_2_7_sensors.py` and is carried into 2-8 and 2-9.
  - 2-8 no longer has the `if/else`-inside-`while True` follower. It re-tests
    `is_at_cross()` on a *moving* robot with Lesson 2-2's drive-to-the-edge loop
    (Brad's test: robot some distance from a perpendicular line, drive forward
    `while not is_at_cross()`), then writes `track_to_intersection()` as the 2-6 loop
    with the condition replaced — "the looking is in the condition, the following is
    in the body." Then follow/`turn(180)`/follow, and the count-four challenge
    (teacher copy). The old `time.sleep(0.3)` after the 180 is gone: `turn()` blocks and
    the pivot leaves the sensors on the circle behind the robot, so there was never
    anything to clear; the teacher note explains that without pre-teaching 2-9's
    `drive_past_intersection()`.
  - 2-9 therefore adds three functions, not four; its step 1 re-tests
    `track_to_intersection()` after the settings go to capitals and `BASE_EFFORT` goes
    to 0.4. `is_at_cross()`/`track_to_intersection()` knowledge checks moved to 2-8.
  - Brad's reference for the shape is `~/GitHub/RBE100X/linetrack.py` (`LineTrack`
    with `LineSensors`; `at_cross()` there is `is_at_cross()` here — the course keeps
    the `is_` prefix it insists on in 2-7).
  - Source-repo solution files are still named for the old numbers
    (`lesson-08-linesensor-class-addon.py`); the site now cites `lesson-07-…` and
    `lesson-08-detecting-intersections.py`. Rename in `IntroToPython` when porting.
- **ONCE A STUDENT BUILDS A CLASS, THEY USE IT FROM THEN ON (Brad, 2026-10-15).** The
  extensions are additive — every gate says "after your functions version works" — so a
  class-track student has both versions. The course had never said which to use next, and
  Module 3 (no extensions) consumed the toolkit with bare function names and no comment.
  Brad's rule: **a student who has written the class should use it, or they never see the
  benefit of the encapsulation.** Not a course-wide track; a per-student commitment that
  starts the moment the extension works.
  **Where the rule is stated, and why there:**
  - **End of L2-9's `LineTrack` extension** — the fork is fully open here (both M2 classes
    exist), so this is the one place to say "from here on, use your class," and that the
    lessons will show function names because that is what everyone has.
  - **L2-10's brief** — the first project after the fork; says up front to build it on the
    objects. (Its wrap-up already said "you have the same thing as objects"; now it says
    that is the version they should have used.)
  - **L3-1, a `<Callout kind="note">` right after the four-function list** — the first
    *consumption* of the toolkit, and the place the encapsulation payoff is first visible:
    no threshold constant, no sensor to hand in, no `global`; "the tracker brought its
    sensor and settings with it." That paragraph is the whole reason for the rule, so it
    is student-facing, not a teacher note.
  - **L4-9 and L5-9 teacher notes** — "can run with objects" became "should run on their
    objects, not the functions"; 4-9 is named as the first time encapsulation pays off in a
    whole program rather than a snippet.
  - **The component's gate text** gained "Once it works, use it from here on," so all six
    extensions carry the rule without any page repeating it.
  **`how-this-course-works.mdx` was wrong on this and is rewritten.** It listed "Skip the
  classes" as a cut point that costs "the neat swap between planners," and its teacher note
  called the swap "the only thing lost." Neither survives the functions-first rework:
  functions are the baseline, not a cut, and L5-6 does the swap by passing the planner
  *function* to the harness. The paragraph is now "Classes are an extension, not a
  requirement," with the use-it-from-then-on rule, and the note says the functions route
  does the swap too.
  **Design consequence worth knowing:** the translation burden is on the class-track
  student for every required code block after L2-9 (`tracker.` in front of the same name).
  That is deliberate — the names match 1:1 by design so it is mechanical, and spelling it
  out once at 3-1 is the whole cost. Do NOT start showing both forms in required text; the
  SideBySide belongs inside extensions only. The chain is coherent end to end:
  `LineSensor` → `LineTrack` → `Navigator` (4-8 does `self.line_track = LineTrack()`) →
  `BFS`/`Dijkstra` objects → the 6-5 harness.

- **CONSISTENCY PASS AFTER THE MODULE 5/6 REWORK (2026-10-15).** A full verification —
  fresh `npm ci && npm run build`, every `Lesson N-M` cross-reference resolved against the
  lesson inventory, every `def`/`class` signature compared across modules, the recorded
  grep invariants — found the structure sound and six drifts, all in content written after
  the 2026-09-29 pass. Fixed in one commit:
  - **The overview pages still described five modules.** `index.mdx` had "## The five
    modules" over six cards and a "5 modules" chip; `how-this-course-works.mdx` said
    "5 modules · 45 lessons" and, worse, described the swap as Manhattan → "Module 5's
    `Dijkstra` planner". Module 5 is BFS; Dijkstra is Module 6. That page is the one
    students are told to read first.
  - **`draw_polygon()` ×3** in M2 L8 and M3 L2 — the name retired on 2026-09-17; they were
    the only back-references to Module 1's `polygon` outside Module 1, so every one was wrong.
  - **L1-11's defaults teacher note** cited `Dijkstra(start, rows=4, cols=4)` in Lesson 5-4
    and the 3×3 from 5-3. All three stale: 5-4 is BFS functions, the class is
    `BFS(rows=4, cols=4)` with no `start`, and it lives in L5-5's extension and L6-5. Nothing
    in the course overrides those defaults any more, so the "reaches the 3×3" claim was
    dropped rather than re-pointed.
  - **Three dead outline links on M2 L8.** `###` headings inside an `<OptionalExtension>`
    go into Docusaurus's page outline, but a closed extension renders no children, so the
    anchors don't exist until the box is opened. Demoted to bold; **`scripts/check_extensions.js`
    now fails the build on any heading inside an extension** (`npm run lint` runs it with the
    ASCII check from prestart/prebuild; verified by planting one). Rule recorded in the
    component's doc comment too.
  - **Name parity across the two tracks (D8), added 2026-10-28.** `scripts/check_name_parity.js`
    fails the build when a method in an extension has no function of the same name and
    parameters (minus `self`) anywhere in the course. It allows exactly the two differences
    D2/D3 make on purpose: a parameter the class keeps as `self.<name>` (the Navigator's
    `position` and `heading`), and planner `compute_path` against `compute_<planner>_path`.
    Also in `npm run lint`; verified by planting a renamed method and a renamed parameter.
  - "behaviour" in M4 L8, and two British spellings in CSS comments.
  - This file's status line and tree still said Module 6 was overview-only.
  **How to re-run the verification** — the invariant greps in §9, plus:

  ```bash
  npm run lint && npm run build 2>&1 | grep -iE "broken|\[ERROR\]"   # must print nothing
  ```

  and the cross-reference resolver: every `Lessons? N-M` in `docs/` must match a
  frontmatter `title: "Lesson N-M …"`. The identifier check is a def/class signature
  diff across modules; function-vs-`self` method pairs are the intended two tracks, and
  `compute_path(self, start, destination)` must agree in M4, M5 and M6.

- **CODE FENCES ARE ASCII-ONLY, AND THE BUILD ENFORCES IT (Brad, 2026-09-29).** Brad hit a
  `\u2190` (left arrow) in a comment inside M2 L2's `while` program: it renders beautifully
  on the page, and **XRP Code rejects it** when a student pastes the block in. That is the
  worst shape a bug can have here — invisible to whoever wrote it, and it costs a class ten
  minutes at the exact moment they are trying to run their first sensor loop.
  A sweep found **86 lines across 27 lessons**: `->` x38, em dash x35, middot x14,
  `<-` x9, plus `x`, `!=`, `/`, a Unicode minus, `~` and `deg`. All fixed. The spellings
  the course now uses inside code: `<-` `->` for arrows, `--` for a dash, `!=` for
  not-equal, `x` for times, `/` for divide, `~` for approximately, `deg` for degrees.
  **`scripts/check_code_ascii.js` runs from `prestart` and `prebuild`** and fails the build
  with the file, line, character, code point and the suggested ASCII spelling. Verified by
  planting an arrow and watching it exit 1. Without a guard this recurs constantly, because
  the nice character is what you naturally type — and nothing on the rendered page ever
  looks wrong.
  **Two lines had to be rewritten rather than mechanically replaced.** L1-9's operator table
  had `# multiplication -- an asterisk, not x` and `# division -- a slash, not /`, where the
  symbol being warned against was the whole point. That commentary moved into the prose
  under the block, where `\u00d7` and `\u00f7` can be shown properly; the fence now holds
  four bare lines of arithmetic. **When a non-ASCII character is the subject rather than
  decoration, move the sentence out of the fence — do not "fix" it in place.**
  Note this file and §6's `<src> <out> <field #, L->R>` line were swept too.

- **M2 L1 SAYS THE FIRST SENSOR PROGRAM RUNS ONCE AND EXITS (Brad, 2026-09-29).** The
  lesson showed a read-both-sensors program, then offered a `for` loop version with only
  "To watch the values change as you slide the robot across the line, put the read in a
  loop" between them. Nothing said the first program *stops* — so a student presses RUN,
  gets two numbers, slides the robot, and watches nothing happen, with no idea whether the
  sensor is broken, the robot is disconnected, or that is simply what the program does.
  The prose now names it: the two calls are **a snapshot, not a live feed**, Python reaches
  the bottom of the file and the program is over, and the numbers stay frozen until RUN is
  pressed again.
  **It also turns the loop into something needed rather than offered**, which is §9's
  experiential rule applied to a two-paragraph transition: state what you actually want to
  know (how the readings *change*), observe that one reading cannot tell you, then reach
  for the loop. The passage closes by naming the shift from *read once* to *keep reading*
  as the idea behind L2-2's `while` loop — L2-2's own meta chip is "while loops", so the
  forward reference is exact.
  Worth applying elsewhere: any lesson that shows a one-shot program next to a looping one
  should say which is which. This was the first place it bit.

- **THE THREE STEPS ARE NOT THREE CONSECUTIVE LINES (Brad, 2026-09-29).** L1-8 teaches
  import the class → make an instance → use it, and every example squashed all three
  together, which reads as a three-line recipe you write as a unit. **It isn't.** Steps 1
  and 2 are setup that happens **once, at the top of the file**; step 3 is the actual
  program and happens wherever the robot needs that device, as often as it likes —
  twenty lines later, inside a loop, inside a function.
  **New subsection "Steps 1 and 2 happen once. Step 3 happens all day."**, placed
  immediately after step 3 so the reader has it *before* meeting the compressed
  reflectance and rangefinder examples, with a realistic program showing setup at the top
  and four separate uses below. Both compressed examples now say in a following sentence
  that they are squashed for comparison, and that in a real program the first two lines
  would be up with the other setup and the third down where the sensor is actually read
  ("quite possibly inside a loop, running hundreds of times").
  **Why it matters beyond tidiness:** the failure is silent. A student who copies the
  three-line unit re-imports the class or builds a second drivetrain further down the
  file, and nothing breaks loudly — so it survives into Module 2 and beyond, where the
  pattern is reused constantly. The teacher note names that symptom and points at the
  lesson's own Activity, where setup and use are twelve lines apart.
  A seventh knowledge check asks where the three steps actually go; L1-8 now carries 7.

- **NO `main()` AND NO `if __name__ == "__main__":` — XRP CODE SUPPLIES THEM (Brad,
  2026-09-29).** L1-12's project skeleton wrapped everything in a `def main():` and closed
  with the `__name__` guard, described as "the professional way to say run `main()` when
  this file is the program." **XRP Code already does this** — a student writes functions
  and then plain executable lines, and the IDE runs what is in the file. Both were
  ceremony copied from desktop Python, and the guard in particular is unexplainable at
  this level: it turns on a dunder variable and an import/run distinction that has no
  meaning in a course where a file is only ever run directly.
  **The skeleton now ends with a `# ===== RUN =====` banner and the bare lines**
  (`board.wait_for_button()`, the prints, the `polygon` calls), which is also the shape
  every other capstone in the course already uses — M2-L10, M4-L9 and M5-L9 have never had
  a `main()`, so L1-12 was the only file in 46 lessons teaching a structure the rest of the
  course contradicts. `grep -rn "__name__\|def main" docs/` stays empty.
  **What the section teaches instead**, because the layout still needs a reason: everything
  above the RUN banner *defines*, everything below it *happens*, so a reader finds out what
  the program does from the last few lines and then goes looking for the function. That
  also re-states L1-11's ordering rule — definitions above their calls — which is now what
  puts the running code at the bottom.
  **Also changed:** the planning section's pseudocode said `Main:` (it now says `Program:`,
  since it named a function that no longer exists) and the activity's Integrate step said
  "call it from `main()`".

- **COMMENTS AND DOCSTRINGS ARE TAUGHT — `#` IN L1-8, `"""` IN L1-12 (Brad, 2026-09-29).**
  Neither had ever been explained. `#` comments appear in student-facing code from L1-8
  onward and the word "docstring" was used three times (L1-11's teacher note, L1-12 twice)
  without ever being defined, while L1-12's project skeleton showed a module docstring, a
  function docstring and `# ===== BANNER =====` comments all at once.
  **Each is taught where it is first met**, the same rule as `%` and the syntax rules:
  - **L1-8**, at the reflectance/rangefinder snippets whose `# 1 · import the class`
    annotations are the first comments in the course: a `#` means Python ignores the rest
    of the line, comments can stand alone, and they cost nothing to run — so prefer the
    one that records *why*, not the one that restates the code.
  - **L1-12**, new section "The two kinds of note in that program", right after the
    skeleton: what a docstring *is* (a string as the first thing in a file, class or
    function), what triple quotes buy (multi-line), and the one real difference —
    **Python keeps a docstring and throws a comment away**, which is why
    `help(calculate_angle)` and editor hovers work. Summed up as *docstring for what a
    function is for, comment for why a line is the way it is.*
  **The stale-comment argument is the one that lands**, and it is in a Callout and the
  teacher note: `# turn 90 degrees` above `drivetrain.turn(90)` is noise, and becomes a
  lie the moment the call changes to 120. The teacher note has that as a two-minute demo.
  **L1-11's teacher note was adjusted** — it told teachers to encourage docstrings one
  lesson before docstrings existed; it now says to keep it to "a sentence in quotes" and
  leave the mechanics to L1-12. The polish step in L1-12's activity now names both kinds.
  **Self-inflicted, worth remembering:** the first draft of this section wrote "labelled
  regions" — the exact British spelling swept out of the course two commits earlier. Run
  the §9 spelling sweep after writing new prose, not just when Brad reports one.

- **DEFAULT PARAMETERS ARE TAUGHT IN L1-11 (Brad, 2026-09-29).** L1-11's activity had a
  challenge saying "give your function a default value — `def square(side_length=30):`"
  with no explanation anywhere of what a default is or how it behaves. Brad's call was
  teach it properly or cut the challenge.
  **Taught, because it is not a one-off.** `Dijkstra(start, rows=4, cols=4)` in L5-4 is
  the same feature, and those defaults are load-bearing there — they are what lets
  `Dijkstra((0, 0))` stay short while the 3×3 from L5-3 stays reachable. Cutting the
  challenge would have left that constructor unexplained four modules later.
  **New section "Giving a parameter a default"**, placed just before the activity so it
  is fresh when the challenge uses it: the `=30` is a *fallback*, not an assignment that
  runs; the call wins when it supplies a value; **defaulted parameters go last**, because
  arguments fill from the left and a gap in the middle would be ambiguous. One knowledge
  check (`polygon(6)` → hexagon with 30 cm sides) and a teacher note that points forward
  to L5-4 and names the predictable misreading — students read `=` in a `def` line as an
  assignment that executes.
  **The challenge was rewritten** to use `polygon`, the function they build in step 1,
  and to check both call forms: `polygon(6)` and `polygon(6, 50)`. The old one introduced
  a `square` that step 1 never defined.
  Objective 2 absorbed it rather than adding a fifth (§9 keeps lessons to 3–4), the
  wrap-up gained a question, and "default parameters" came out of the differentiation
  note's More-challenge list since it is no longer an extension.
  **Check the duration chip if more goes into this lesson** — it is still `50–60 min`
  and now carries one more section and a sixth knowledge check.

- **CODE IN PROSE GOES IN A CODE BLOCK, NOT AN INLINE SPAN (Brad, 2026-09-29).** Brad
  flagged L1-9's opening, where
  `drivetrain = DifferentialDrive.get_default_differential_drive()` sat inline and broke
  across two lines mid-sentence. His rule, and it applies course-wide: **a complete
  statement gets its own line, in a fenced block**, so the monospace and the grey panel
  say "this is code" before anyone reads a character of it. A sweep found **18** of them
  across 9 lessons; all 18 are now blocks.
  **Inline spans are still right for referring to a name** — `drivetrain`, `range(4)`,
  `self.position`, `print()`. The line is whether it is a *statement being shown* or a
  *name being mentioned*. The sweep that finds violations:

  ```bash
  # inline spans outside fences that look like statements and are long enough to wrap
  python3 - <<'EOF'
  import re, pathlib
  for p in sorted(pathlib.Path('docs').rglob('*.mdx')):
      fence = False
      for i, l in enumerate(p.read_text().split('\n'), 1):
          if l.lstrip().startswith('```'): fence = not fence; continue
          if fence: continue
          for m in re.finditer(r'`([^`\n]+)`', l):
              t = m.group(1)
              if ((' = ' in t) or re.match(r'^(for|while|if|def|class|from|import|return|raise)\b', t)) and len(t) >= 34:
                  print(f'{len(t):3d}  {p.name}:{i}  {t}')
  EOF
  ```

  **Several sentences had to be restructured, not just split** — "What does
  `current_row, current_col = self.position` do?" became "What does this line do?" with
  the block beneath, and M5-L6's list of things-that-didn't-change was rebuilt so the
  block sits at the end of the sentence rather than inside it. Splitting without
  rewriting leaves a sentence with a hole in it.
  **Two improvements fell out of the sweep.** L1-8's three-step pattern was a numbered
  list with the statement crammed into each item; it is now three bold headings with a
  block each, which is the shape the section was always describing. And L1-10's exit
  ticket had `for i in range(6): straight(...); turn(60)` — a semicolon one-liner the
  course never teaches — now written out properly over three lines.
  **In knowledge checks this is the `code` prop** (§5), not a fenced block: `question`
  stays prose, `code` carries the trace, and both the interactive check and the printable
  sheet render it. Four checks use it — L1-9, M4-L3, M5-L4, M5-L5.

- **THE NEST-OF-SQUARES ACTIVITY IS THREE STEPS (Brad, 2026-09-29).** It had five; two
  are gone. **The centering challenge is dropped outright** — "what would you add between
  squares to center them all on one point?" needs a diagonal move and a compensating turn,
  which is geometry Module 1 has not taught and cannot check. **The 5 cm → 10 cm step is
  gone too**: it changes a number and re-runs, which teaches nothing the six-squares step
  has not already taught better.
  What survives is the shape Brad wanted — **four squares growing to six**, then the shrink
  challenge. Step 2 is the load-bearing one: only the outer `range(4)` changes, and the two
  `range(4)`s meaning different things is half the point of the exercise.
  The teacher note lost its centering paragraph and now points at the shrink challenge as
  the early-finisher task, naming both answers (`35 - square * 5`, or `range(3, -1, -1)`)
  since students find the first and the second is the showier one.
  **Note the lesson is 1-10, not 1-9** — CLAUDE.md said L9 in two places, stale since L1-9
  (Variables) was inserted on 2026-09-21 and pushed loops down one. Fixed in the same pass.

- **AMERICAN SPELLING THROUGHOUT (Brad, 2026-09-29).** Brad caught "centre" in L1-10's
  nest-of-squares activity. It was not alone — a sweep turned up **19** British spellings
  across student-facing content: centre, colour, neighbour, behaviour, organise, recognise,
  labelled and grey, spread over 10 lessons, both Earth–Moon SVGs and one component
  comment. All fixed, and this file was swept too. `aria-labelledby` is the HTML attribute
  spelling and stays. The sweep, if it is ever needed again:

  ```bash
  grep -rniE "\b(centre|colour|neighbour|behaviour|organise|recognise|labelled|grey)\w*\b" \
      docs/ src/ static/img --include=*.mdx --include=*.js --include=*.svg
  ```

  Neither SVG needed a cache-busting rename (§12): the cutout sheet is markdown-linked so
  its URL is hashed, and the path SVG's only changes were in comments.

- **FILES STUDENTS CREATE ARE NAMED `lesson_M_N_<what_it_does>.py` (Brad, 2026-09-29).**
  L1-8's activity said `lesson_08_first_drive.py`, which was the only lesson-numbered
  filename in the course and used the *old* two-digit numbering rather than the
  `module-lesson` scheme everything else follows (§9). It is now
  **`lesson_1_8_first_drive.py`** — underscores, because a dot or hyphen in a module name
  is trouble and snake_case is what L1-9 teaches one lesson later. The lesson number comes
  first so a student's growing pile of files on the robot sorts into course order.
  **This is the only file the course tells a student to create by name.** If a second one
  ever appears, follow the same shape rather than inventing a bare descriptive name.
  *(Not to be confused with the two simulation scripts named in M5 teacher notes — those
  are references to source-repo files that don't ship with the site, flagged as TODOs in
  L5-7 and L5-8 on the same day.)*

- **THE FIVE SYNTAX RULES ARE SPLIT 3 + 2 (Brad, 2026-09-29).** L1-8 still calls the
  section **"The five syntax rules"** and still promises five, but teaches only
  **lowercase, parentheses, quotes** — the three that apply to a flat list of one-line
  instructions, which is all L1-8 writes. **Colons and indentation move to L1-10**, as
  rules **4 and 5**, in a section headed *"The two syntax rules you were promised"* that
  opens by naming the debt ("Remember Lesson 1-8 saying there were five, and then only
  showing you three?").
  **Why the promise is kept rather than the count reduced:** the two held-back rules only
  mean anything once code has an *inside*, and the `for` loop in L1-10 is the first thing
  in the course that does. Teaching them in L1-8 is five rules memorized and three
  practiced. Leaving them out silently would be worse — a student who counts three under a
  heading that says five assumes the page is broken. The promise makes the gap deliberate
  and gives L1-10 a payoff to open on, so **do not "fix" the heading to say three.**
  **Parentheses got the fuller explanation Brad asked for:** they are what tells Python the
  name is a **function call**, and what goes inside them are the **arguments** — some
  functions take one, some several, some none, and the parentheses go in either way. That
  replaces the old one-line "function calls need them, even when empty", which said what
  to type without saying what it meant.
  **Touched:** L1-8 (the section, its objective line, the wrap-up questions, a new teacher
  note on the split, and the `print()` teacher note — which had named indentation as the
  #1 stumble in a lesson where nothing is indented; it now says so and points at L1-10) and
  L1-10 (the new section, the intro paragraph, the objective, and "Indentation decides what
  repeats" reworded as rule 5 in action rather than re-introducing the idea).
  **The colon knowledge check moved with the rule** — `for i in range(4)` was being asked
  in L1-8, two lessons before colons were taught. L1-8 got a parentheses question in its
  place, so both lessons still carry 6.
  **A brace aside is in L1-10 on purpose:** most languages use `{ }` and treat indentation
  as a courtesy, Python made the indentation itself the rule, so the shape on the page and
  the behavior can never disagree. It is one paragraph and it earns the "a stray space is
  a real error" point that the teacher note already made.

- **BLOCKLY FUNCTIONS: NO RETURN VALUE (Brad, 2026-09-20).** The Functions palette
  offers two definition blocks — plain **"to do something"** and a version with a
  **return** socket. Module 1 uses the plain one only. The return version's call
  block is a rounded value block, so it will not snap into the program stack, and
  students who grab it think they've broken something. L1-3 calls this out with a
  Callout, a knowledge check on the rounded-call-block symptom, and a teacher note.
  `return` is introduced later, in **L1-11**, in Python, for functions that compute
  an answer (`360 / sides`) — don't frame return as wrong, only as not applicable
  to functions that drive the robot.
- **XRP CODE URL AND BROWSER (Brad, 2026-09-18).** The IDE students use is
  **https://xrpcode.wpi.edu** (moved off `/staging`, Brad 2026-11-02), and it works **only in Google Chrome or
  Microsoft Edge** — the serial and Bluetooth APIs it needs to reach a robot exist
  only in Chromium browsers, so Safari and Firefox load the page, build programs
  fine, and then fail at CONNECT with the robot simply absent from the list. L1
  says this where students are first told to open the tool, with a knowledge check
  on the symptom. Deeper how-to lives in the **XRPCode chapter of the XRP User
  Guide** (`https://xrpusersguide.readthedocs.io/en/latest/course/XRPCode.html` —
  panels, USB connection, troubleshooting); link there rather than re-documenting
  the IDE. **Production URL (Brad, 2026-11-02):** the IDE has been updated from the
  `/staging` version, so every IDE link — the navbar and footer entries in
  `docusaurus.config.js`, the lesson Resources lists, Lesson 1-1's body text and
  its slide deck — now points at `https://xrpcode.wpi.edu`. Don't add `/staging`
  to new links.
- **IMU CALIBRATION: PUT THE ROBOT DOWN BEFORE POWER-ON (Brad, 2026-09-19).** For
  the first few seconds after power-on or reset, the XRP calibrates its IMU, and
  the calibration assumes the robot is completely still. Held in a hand — or
  bumped — it calibrates against a moving reference and **every later turn is off
  by an unpredictable amount**, with no error reported. The sequence students
  learn: robot down → power on (or reset) → wait a few seconds, hands off → press
  the User button to release **Wait for button press**. That's the practical
  justification for the wait-for-button block beyond "don't drive off the table."
  Lesson 1's "Put the robot down *before* you switch it on" `<Callout>` and its
  knowledge check are the canonical treatment; the same symptom is the first
  troubleshooting entry for any turn that misbehaves in later lessons.
- **FINISHING vs. NON-FINISHING BLOCKS — and don't teach timed driving (Brad,
  2026-09-17).** The distinction students need: `Straight`/`Turn` **finish** —
  they do the job and stop the motors themselves; `Set effort`/`Arcade` just
  **start** the motors, which run until something stops them (a Stop motors
  block, another Set effort, or the program ending). **Do NOT build a section
  around `Sleep`.** Timed driving teaches the wrong habit and gives different
  results with battery level, surface and load; students should almost always
  stop on a **sensor** (rangefinder distance, reflectance seeing the line,
  encoder count) instead. Sleep is fine as an occasional pause or as an
  explicitly-flagged stand-in before sensors exist — never a section heading or a
  knowledge-check answer that endorses it. **Brad went further on 2026-09-17: no
  Sleep at all outside L6.** L1 no longer lists Sleep among the starter blocks
  (its Part 5 "add a pause" step is now a change-the-effort experiment) and L3 no
  longer suggests a Sleep between calls. The only Sleeps left in Module 1 are the
  two flagged stand-ins in L6, where `Set effort` needs something to hold the
  program open, plus `time.sleep(1)` between shapes in L11's project skeleton. L6 Part 2 ("Blocks that finish vs. blocks that don't") is the model:
  measure the same timed program on two surfaces, then point at Module 2.
- **🚨 THE SITE IS NOW BEHIND THE SOURCE: classes became OPTIONAL (merged
  2026-09-18, branch `separate-classes`, 170 files).** Brad reshaped the source
  curriculum so **functions are the spine everywhere and classes are an "Optional
  Extension" at the end of selected lessons** — a course can be taught entirely
  without `class`/`self` and still reach the same capstones. Read
  `../teacher-guide/classes-optional.md` first; it has the full lesson-by-lesson
  table. The merge touched NO files under `curriculum-site/`, so **every Module
  2/4/5 page on the site still teaches the old class-first version.** The gap, by
  page:
  - **M2:** source renamed `08-introduction-to-classes` → `08-sensor-functions`
    and `09-object-composition` → `09-line-tracking-functions`. **Site ported
    2026-10-14:** `lesson-08-sensor-functions.mdx` / `lesson-09-line-tracking-functions.mdx`,
    classes in `<OptionalExtension>` blocks; L10 is functions-first.
  - **M4:** L5 (`Manhattan` class) and L8 (`Navigator` class) are now
    `compute_manhattan_path` + `desired_heading`/`turn_to`/`drive_path` functions,
    with the class as the extension; L9's main program has a functions version
    that skips the `manhattan.position = navigator.position` sync step. **Site
    ported 2026-10-14:** `lesson-05-manhattan-function.mdx`,
    `lesson-08-driving-the-path.mdx` (with the house-address `self` figure,
    `static/img/lesson-m4-08/house-address.svg`), L0/L6/L7/L9 updated.
  - **M5:** BFS is the required planner; `compute_bfs_path`, `add_blocked`, the
    property harness, function-passing swap; L7–L9 drive with M4's toolkit.
    **Site ported 2026-10-14** (all nine pages under `module-05-pathfinding/`).
  - **✅ DECIDED 2026-10-14 — read `<IntroToPython>/teacher-guide/course-design-decisions.md`
    before touching M2 L8+, M4 or M5 on the site.** The deferral above is over.
    Brad settled the shape in a design review: functions-first with class
    extensions gated *per student* on working code (not a course-wide track);
    extensions are `LineSensor`, `LineTrack`, `Navigator` and the planners;
    planners are stateless (`compute_path(start, destination)`, path excludes
    the start, `add_blocked(intersection)`, graph rebuilt from the blocked list
    each call, no XRPLib imports); the Navigator is the sole owner of position
    and heading, so the 4-9 sync step is gone; paper testing is structural
    (print-then-button-then-drive, property checks); **Module 5 teaches BFS as
    the required planner and Dijkstra as a duplicate-and-edit extension** on a
    weighted edge whose physical form is still open; `global` IS taught in 2-8
    (supersedes the "keep `global` out" line in this file).
    **Later the same day: Dijkstra became its own optional Module 6.** In the
    source, `module-05-dijkstra/` is now `module-05-pathfinding/` ("Pathfinding
    Around Obstacles", BFS, the capstone) and `module-06-dijkstra/` is a new
    optional module (five lessons: time the slow segment, weights, BFS -> Dijkstra
    in two changes, drive it, the class extension). The site still has
    `docs/module-05-dijkstra/` — **renamed to `docs/module-05-pathfinding/` and
    Module 6 (overview page only) added to `sidebars.js` on 2026-10-14**; the
    lesson content ports follow, one lesson at a time, as each source lesson is
    rewritten (source first, then its site page).
    **Sequencing: source first, then ONE port to the site.** The source repo's
    code is being rewritten first (phase 2), then its lessons (phase 3), and only
    then does the site get M2 L8–10, M4 and M5 ported (phase 4), together with an
    Optional Extension collapsible whose first screen is a side-by-side
    (functions left, class right, names aligned) and a build-time name-parity
    check modeled on `check_code_ascii.js`. Until phase 4, the site's M2 L8+/M4/M5
    pages stay as they are — do not partially port.
  - Also per that guide, still stale in the SOURCE (not the site): M2 L8–L9 slide
    outlines + `.pptx`, the root `generate_pptx_lesson*.py` scripts, and the
    `.html`/`.pdf` worksheet renders for M4–M5.
- **✅ `compute_path` return shape — SETTLED 2026-09-19: both planners EXCLUDE the
  start.** `compute_path` returns only the intersections the robot drives *to*, so
  `steps = len(path)` in both modules and "already there" is `[]`. Brad's call;
  it makes the Manhattan→Dijkstra swap real, which the philosophy page (§18) now
  promises publicly.
  - Previously M4 excluded the start and M5 **included** it (the source curriculum
    disagreed with itself), so a Dijkstra path fed to `Navigator.drive_path` would
    have driven to the robot's own position on every first step.
  - What changed on the site: M5 L5's reconstruction now ends `return path[1:]`
    with the reasoning spelled out; step counts moved from `len(path) - 1` to
    `len(path)` in L5 and L6; L6's interface note explains that the agreement has
    to be exact down to the first element; L9's capstone loop iterates
    `for next_stop in path` instead of `range(len(path) - 1)` / `path[i + 1]`;
    L3 (hand-tracing) still reconstructs the whole route — correct for tracing —
    but now says the code drops the first entry.
  - **The source repo still has the old M5 shape.** If lessons are ever re-converted
    from `IntroToPython`, this correction must be re-applied.
- **Module 5 source constructor drift (already normalized on the site).** M5 source
  lessons 4/5/9 use `Dijkstra(start, blocked)` + `compute_path(destination)` (matches
  the real Manhattan/Navigator interface); source lessons 6/7/8 drift to
  `Dijkstra(rows, cols, blocked)` + `compute_path(start, dest)`. The site standardizes
  ALL M5 lessons on the 4/5/9 signature (`Dijkstra(start, blocked)` /
  `compute_path(destination)`), incl. the reactive-recompute pattern in L7/L8
  (`Dijkstra(current_pos, blocked_list)`). If Brad prefers the other signature, it's
  a global find/replace across M5.
- **Module 4 uses a 10-page structure** (lesson-00-overview + 1–9) because its source
  had `00-module-overview.md`. Module 5 got its overview on 2026-11-05, with
  Modules 2 and 3 (Brad's ask), so every module now opens on an X-0 page.

- **Section titles say what the section covers, not cute names** (Brad, 2026-12-07):
  "descriptive and less cute", e.g. 5-0's "The swap" became "Replacing the planner".
  The 2026-12-07 pass renamed 92 section headings and 7 lesson titles from Brad's edited
  list; the matching slide titles were patched in place in the .pptx files (not rebuilt,
  so figures with handwriting fonts stay as they were). Keep `Activity · ` / `Challenge · `
  prefixes on student-work h2s: the DO THIS badge keys on the heading id.

- **2026-12-24: SUPPORTING MATERIALS MATCH THE NANO-STYLE LESSONS (Brad: "make sure everything has
  been updated to reflect the new style. Then push everything to the main site").** All the reworked
  lessons' slides, the templates, the sample programs and the teacher guide were redone from the
  pages. 1-0 and its slides stay as they were (Brad: "Leave 1-0 alone"). What later edits need to know:
  - **Slides follow the page, question then answer.** Each leading question or prediction is a slide,
    and the next slide has the answer. What the page keeps in teacher mode is never on a slide. A page
    edit that moves an answer has to be made in the deck too.
  - **Stills of the animations come from `scripts/figures/stills/`.** `lib.js` draws the site's own
    components with a chosen state (`coderun`, `grid`, `drive`, `plain`, `order`), and one spec file per
    group of lessons (`m1a.js` ... `m6.js`) lists the pictures. Output goes to
    `scripts/figures/out/stills/`; the ones a deck uses are copied to `scripts/slides/decks/m<N>/fig/`
    as `s<lesson>-...`. If an animation changes, run its spec file and rebuild the deck.
  - `sketchdeck.py`: `check` slides ignore `code`, and `cards` slides ignore `lead` and `callout`, with
    no warning. SVGs that use `animateMotion` come out with the moving part in the corner: use a still.
  - `build_templates.py` has the new lesson numbers and deletes template files that no lesson makes any
    more. Changing a skeleton, a Reveal or a teacher copy still means running it again (section 15c).
  - A full deck build takes about 40 seconds. cairosvg and the three handwriting fonts have to be
    installed first.
  - Small page fixes made on the way: 1-3's copy-paste figure moved below the prediction it answered,
    `earth-moon-mission-3.svg` (no turn labels), `number-vs-list-2.svg` (the animation's names), 5-3's
    early stop code has the right indent, and 5-6's example list is one that Run 1 really prints.

## 9b. Module 5a, a draft (docs/module-05a-bfs, 2026-12-12)

Brad wants to try a new way of presenting BFS, starting from scratch: "empty extra
module 5a for now". It sits in the main sidebar right after Module 5, labeled
"Module 5a · Draft", and holds one placeholder page (`lesson-00-overview.mdx`).
Lesson numbers are "5a-N". It is in the checks and TODO extractors' module lists but
left out of the pacing guide (`DRAFT_MODULES` in `extract_pacing.js`), so it adds no
class time. `build_templates.py` and the slide decks don't know about it yet; add a
`decks/m5a/` folder when it gets its first deck. New figures go in
`static/img/lesson-m5a-NN/` so the live Module 5 doesn't change with it.
**5a-0 is now a discussion page (Brad, 2026-12-12: "Start the module with a discussion
about the problem that's being solved with breadth first search"; web pages only, no
slides or teacher notes yet).** Seven questions, each with a Reveal: Manhattan drives into
a box; find a way around; "try up-first" fails with two boxes; how sure is 9 around a wall
the shortest; try every path (corner-to-corner counts 12, 184, 8,512, 1,262,816, computed);
no path at all; hand the driver the same list as Manhattan. Ends with the three-line
problem statement and names BFS. Figures from `scripts/figures/g5a00.py`.

## 10. Where the evaluation pass has reached

What Brad has corrected so far, lesson by lesson — useful both as history and as a
signal of what he cares about when you touch an unreviewed lesson.

| Lesson | What changed |
|---|---|
| **M1 L0** | Written from *WhatIsARobot.pdf*; all media wired; scaffolding stripped twice (see §9); table → per-picture `<Decide>` boxes |
| **M1 L1** | Real `xrp-parts.png` diagram; **Bluetooth** added beside USB; square challenge de-spoiled (hands off to L2); trailing `stop_motors` removed; Sleep dropped from the block list and from Part 5 |
| **M1 L2** | Rebuilt as the discovery model (straight → turn → 8-block square → find Repeat; triangle fails before `360 ÷ sides`); real Repeat screenshot |
| **M1 L3** | Function renamed `square`; Sleep-between-calls suggestion removed |
| **M1 L4** | Parameter renamed `side_length` to match the screenshot; function renamed `square` |
| **M1 L5** | Rebuilt from Brad's screenshot: `polygon (sides, side_length)`, no effort parameter |
| **M1 L6** | Built from Brad's Keynote motor deck (stills + clips); "effort ≠ speed" section added; re-framed to finishing vs. non-finishing blocks, timed driving demoted; **figure-eight activity added** (2026-09-18); **circles activity added before it** (2026-09-24, Brad) — vary Turn and watch the circle change, find one 12–18 in across, time a half circle; the figure-eight then **reframed as Earth – Moon – Earth** (2026-09-24, Brad's own earlier exercise) and uses those numbers |
| **M1 L10** | **New "A loop inside a loop" section + nest-of-squares activity** (2026-09-18) — nested `for` loops, outer counter sets the size; objectives and wrap-up updated |
| **All 46 lessons** | Part numbers dropped; student-work sections relabeled `Activity · …` with a DO THIS badge — M1 then M2–M5 (2026-09-18). This was a *labelling* pass on M2–M5, not a content review: their prose still hasn't had Brad's eye. |
| **M1 L10–11** | Python aligned to the Blockly names/params (`square`, `polygon(sides, side_length)`) — naming only; these lessons have NOT had a full review (their examples still skip `board.wait_for_button()`) |
| **M2 L2/L7/L10** | Trailing `drivetrain.stop()` removed from end-of-program examples |
| **Not yet reviewed** | **M1 L7–L11** (L10–11 got the rename only) **and all of Modules 2–5** (beyond the stop() sweep) |
| **M2/M4/M5 site pages** | ⚠️ Now BEHIND the source — the `separate-classes` merge (2026-09-18) made classes optional in the source only. See §9. |

## 10b. TODO notes in the lessons (added 2026-09-22, reworked 2026-09-23)

Known-broken or unfinished things are flagged **in the lesson itself**, as a
`<Todo>` component that renders a colored box on the page:

```mdx
<Todo kind="bug">
loop_count is defined nowhere in this module, so a student who pastes this in
gets a NameError. [REVIEW §1.7]
</Todo>
```

**They ship with the site, behind a switch** — the same arrangement teacher notes
already use. A **"Show TODOs"** toggle sits above Teacher mode with a count for the
page; it appears only where there is something to show, defaults **on** under
`npm start` and **off** on a built site, and remembers whichever way it was last
set. So the notes are readable on the deployed site by flipping the switch, and a
reader who never touches it sees nothing.

This was **dev-server-only until 2026-09-23** and that was the wrong call — Brad
could not see them where he actually reads the course. The honest tradeoff of the
current arrangement: the note text is in the deployed page source, exactly as
teacher notes and the public answer-key pages already are (§15). If that ever
matters, one build strips them completely:

```bash
SHOW_TODOS=0 npm run build     # markup and text both gone, verified
```

`plugins/remark-strip-todos.js` does that by deleting the nodes before MDX
compiles them. Deleting at the *remark* stage is the only thing that works: a
component returning null still leaves its children compiled into the JS bundle,
so the words shipped anyway — which is how this was first written, and was wrong.

Categories, most urgent first: **bug** (wrong, and a student can hit it),
**blocked** (needs Brad's decision or a robot), **answers** (an answer is visible
where it shouldn't be), **convention** (drifts from a rule kept elsewhere),
**media** (placeholder or stand-in art). As of 2026-09-24: 2 bug, 3 blocked,
7 answers, 6 convention, 2 media — 20 total. As of 2026-10-28: none (the last two,
the Module 2 steering sign, were fixed after Brad's robot test). `npm run todos` lists them from the
terminal; `REVIEW-2026-09-21.md` carries the reasoning each cites.

### The /todos index (added 2026-09-24)

Every note on one page, grouped by category, each card linking straight to the
note in its lesson — and an **index** link in the corner of every note box for the
way back. That loop is the point: pick one, click it, fix the lesson, delete the
note, return. Generated like the checks and the pacing guide, so a fixed note
leaves the page by itself:

```
docs/**/lesson-*.mdx  --scripts/extract_todos.js-->  src/data/todos.json
                      --src/components/TodoIndex.js-->  /todos
```

**The navbar tab is gated on the switch** — `.navbar__item--todos` is
`display:none` unless `html[data-todos='on']`. A tab advertising everything wrong
with the course is not for students. Consequence worth knowing: the tab only
appears once TODOs are switched on, which under `npm start` is the default, and on
the built site happens the moment Brad flips the switch on any lesson that has
notes. The page itself stays reachable at its URL either way, like the answer keys.

**Three things that had to be got right, and will break quietly if changed:**

- **The anchors are numbered by a remark plugin, not by hand.**
  `plugins/remark-number-todos.js` stamps `index` on each `<Todo>` in document
  order and the component renders `id="todo-N"`; `extract_todos.js` counts the same
  way over the same source. **Change how either one counts and every link lands one
  note off.** Numbering runs in every build, before the strip plugin.
- **`<Todo>` calls `useBrokenLinks().collectAnchor(id)`**, the same API headings
  use. Docusaurus only knows about anchors a component registers, so without it
  every card on /todos is reported as a broken anchor — 29 false warnings per
  build, which is exactly how a real one gets missed.
- **Landing on a hidden note needed two fixes.** Root.js watches for a `#todo-N`
  hash and switches TODOs on before scrolling (a hidden element has no position, so
  the browser has nothing to scroll to and the link looks broken), and `.todo` has
  `scroll-margin-top: 5rem` so the note clears the sticky navbar.

`SHOW_TODOS=0` empties the index too — otherwise the one page listing every
unfinished thing in the course would survive a strip that removed the notes.

Four rules when writing one, each learned the hard way:
- **Never inside a code fence.** A `<Todo>` between fence markers is literal text
  in the code block, visible to students. Seven were placed that way and had to be
  moved out (2026-09-23). Put it *above* the fence.
- **No braces or backticks in the body** — a bare brace in MDX is a JSX expression
  and breaks the build; angle brackets break it too.
- **Never inside a JSX element's attribute list** — put it on the line above.
- **Delete the note in the same commit that fixes the thing.**

## 11. Good next steps

**Deferred feature work lives in `BACKLOG.md`** — site search and PDF export are
both written up there with the research already done (which plugin, which config
options, and the trap in each). Brad asked for both on 2026-09-23 but wants them
after the course is closer to finished. `BACKLOG.md` also indexes the parked
decisions so none of them are only in a chat log.

- **Push.** Claude pushes to `main` itself from the cloud clone (§13); Brad's Mac
  then needs a `git pull`. Say what was pushed.
- **Continue the evaluation pass** with M1 L7–L11, then Modules 2–5 — applying §9's
  rules (experiential first, no trailing stop, sensor-based stopping, naming)
  rather than waiting for Brad to catch each one.
- **Decide the M4/M5 `compute_path` return-shape mismatch** (§9) — the one known
  correctness bug in the converted material.
- **Source-repo sync (open question).** The site is now ahead of
  `../module-01-driving/` on naming (`square(side_length)` vs the source's
  `draw_square(size)`), on Lesson 0 (no source lesson plan exists), and on the
  stop-motors and Bluetooth guidance. Ask Brad whether to bring the source
  markdown/slides/solutions in line.
- **Media still wanted:** real block screenshots for the lessons still on composed
  art — **L1, L3, L6, L7, L8, L9** (§6; L2 is half-done); an official `logo.svg` if there is one. The link-preview card is
  `static/img/social-card.png` (2026-12-08), drawn by `scripts/make_social_card.py`
  and set as `themeConfig.image`; re-run the script if the title or tagline changes.
- Deploy: GitHub Pages, automatic on push to `main` (§8). Live at
  https://learningpython.bradhouse.com/.

**Per-module pattern reminder:** each module is a `docs/module-XX-name/` folder of
`lesson-NN-slug.mdx` files, added to its category in `sidebars.js`. Modules 2+ are all
Python. **MDX gotcha:** a bare `{...}` in prose (e.g. a dict literal like
`{(0,0): None}`) is parsed as a JSX expression and breaks the build — wrap it in
backticks (inline code) or put it in a fenced code block.

**To continue in a new session, a prompt like this is enough:**
"Continue the XRP curriculum site in the `LearningPython` repo. Read CLAUDE.md." —
all five modules are built; work is now evaluation/refinement, not new conversion.

## 12. Videos & images (adding real media)

Media lives under `static/` and is referenced from the site root (drop the word
`static`, keep the leading slash): `static/img/lesson-06/x.jpg` → `/img/lesson-06/x.jpg`;
`static/videos/x.mp4` → `/videos/x.mp4`. Images are foldered **by lesson**
(`img/lesson-01/`, `img/lesson-06/`), not by module. Swap a placeholder by replacing
`placeholderLabel` with `src` (+ `alt` for images; `mp4` flag for local video):

```mdx
<Figure src="/img/lesson-01/MarsRover.jpg" alt="..." caption="..." />
<Video src="/videos/gort.mp4" mp4 caption="..." />
<Video src="https://www.youtube.com/embed/VIDEO_ID" caption="..." />   {/* embed URL, not watch URL */}
```

**Local video must be transcoded first.** Raw screen recordings (.mov, 60 fps,
10+ Mbps) are 100+ MB — GitHub rejects files over 100 MB, and every megabyte is
re-fetched by each Pages build. Recipe (ffmpeg is on Brad's Mac; ~10 MB per 90 s):

```bash
ffmpeg -i Input.mov -vf "scale=960:-2,fps=30" -c:v libx264 -preset fast -crf 26 \
  -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 96k output.mp4
```

`.gitignore` excludes `static/videos/*.mov` so originals never get committed.
Long or many videos → YouTube (unlisted) instead of local files. First real
video: `static/videos/gort.mp4` in Module 1 Lesson 0, Part 1.

**Keynote decks → lesson media.** Brad's Keynote "Publish to HTML" exports (an
`index.html` + `assets/<UUID>/` per slide) hide their content: each slide is a
multi-page PDF of *layers* (arrows and labels are vector overlays, NOT baked into
the photos — `pdfimages` returns the bare photo), and embedded clips are HEVC
`.mov`, which Chrome/Firefox won't play. What works:
- `assets/header.json` → `slideList` gives the true slide order.
- Flat slide images: serve the export (`npx serve`) and drive the player with
  Playwright (ArrowRight advances one *build*, not one slide; dedupe screenshots
  by hash). `deviceScaleFactor: 3` gives crisp vector text.
- Photo-only crops: `pdftoppm -r 150` the question slide, then crop the photo box.
- Videos: `ffmpeg -i in.mov -an -vf scale=960:-2 -c:v libx264 -crf 27 -movflags
  +faststart out.mp4` (HEVC→H.264; ~0.2–0.8 MB for 4–10 s).
**The SVG generators live in `scripts/figures/` (committed 2026-10-25).** Nearly every
diagram and SMIL animation added since 2026-10-19 was drawn by a Python script there,
not by hand — read `scripts/figures/README.md` for which script makes which file. To
change a figure, edit its script, run it (output goes to `scripts/figures/out/`, which
is gitignored), preview frames with `frames.py`, then copy the file into
`static/img/...` — renaming it if it is already deployed (cache rule below).

**SUGGEST FIGURES PROACTIVELY (Brad, 2026-10-25).** Brad likes the drawn and animated
style used across the course and wants more of it over time. Whenever you are in a
lesson and see a place a drawing, animation or other visual would help a student,
suggest it to him (briefly, with what it would show) rather than waiting to be asked.
Placeholders (`placeholderLabel`) and lessons with no figure at all are the obvious
first candidates.

**Hand-drawn SVG diagrams.** Two exist so far: `lesson-08/library-shelf.svg`
(XRPLib as a shelf of books) and `lesson-m2-01/reflectance-sensor.svg` (LED +
phototransistor over white vs. black, with the ≈0.2 / ≈0.8 readings that match the
lesson's convention — higher means darker). Note the folder naming: Module 1
lessons use `lesson-NN/`, so anything outside Module 1 needs a module-qualified
name like `lesson-m2-01/`.

**⚠️ CHANGING A `static/` FILE IN PLACE LEAVES VIEWERS ON THE OLD ONE (2026-09-25).**
Docusaurus serves anything a component's `src` points at from `static/` at a stable,
**unhashed** URL, so a browser that has already fetched `/img/x.svg` keeps showing its
cached copy no matter how many times the bytes change. This bit hard on L1-6's flight-path
figure: the drawing was replaced twice under one filename, and Brad was shown the *first*
version next to the *third* version's caption — HTML fresh, image stale — which reads as
"the picture doesn't match the words" rather than as a caching problem. Fixed by renaming
to `earth-moon-path.svg`; a new URL cannot be served from an old cache.
**So: when you materially redraw a `static/` asset that is already deployed, rename it.**
A hard refresh fixes it for the person standing in front of you and nobody else. (Assets
referenced from *markdown links* rather than a component `src` are different — Docusaurus
copies those to `/assets/files/<name>-<hash>.<ext>` and they bust their own cache. That is
why the printable cutout sheet never had this problem.)

**L2-9's turn animation plays LEFT robot first, then RIGHT — do not change it (Brad,
2026-10-21, asked twice).** The file is `static/img/lesson-m2-09/park-turn-left-then-right.svg`
(used in L2-9 and L4-8): one 12 s SMIL cycle, the left robot (turning in place on the
cross, the wrong way) moving first, then the right one (drive past, then turn). It was
renamed from `park-on-cross-turns.svg` because Brad kept seeing the old
both-at-once version: the file had been fixed in place, and the browser kept serving
its cached copy of the unhashed URL (see the cache warning above). If you ever redraw
it, keep the order and rename it again.

**Hand-drawn SVG diagrams.** Where a photo doesn't exist and a stock image would
only be decorative, draw it: `static/img/lesson-08/library-shelf.svg` (XRPLib as a
shelf of books, with DifferentialDrive taken down) is the worked example. Inline
the styles, use the brand palette from §4, and give it `<title>`/`<desc>` for
screen readers. **Size it for the content column, which is only ~570 px wide** —
the first version had a 900-wide viewBox, so its 15px labels rendered at 9px and
were unreadable. A viewBox around 680×300 scales to roughly 0.83 and stays legible;
check by screenshotting the figure as rendered, not the file on its own.

**Stills pulled from a screencast.** Lesson 4's three step images were cut from
Brad's own XRP Code recording rather than shot separately: find a sharp frame
(CleanShot's zoom-ins are upscales of a 894×500 capture, so they're soft — the
*un*-zoomed frames are the sharp ones; rank candidates by variance-of-Laplacian),
crop tight around the blocks in native coordinates, then upscale 1.5–2× with
Lanczos and save JPEG q88 into `static/img/lesson-NN/`. That keeps a 365 px-wide
crop legible in a ~720 px content column. `scripts/` has no helper for this; it was
a one-off ffmpeg + Pillow pass.

First use: the motion deck → Module 1 Lesson 6 Part 1 (`static/img/lesson-06/`,
`static/videos/motors-*.mp4`).

**Replaced 2026-10-25:** the Lesson 6 motor photos and clips showed a VEX-style
build, not an XRP, and are gone. Each case is now ONE animated SVG,
`motors-<case>-drive.svg`, shown with `<PlayFigure>` (Media.js): it sits paused on
its first frame (the robot with arrows on its wheels, the prediction prompt) until
the reader presses "Drive it", then plays once and holds the final pose
(`data-hold` on the SVG root). The turning center and the paths stay hidden until
it moves. `<PlayFigure>` embeds with `<object>` because an `<img>` SVG can't be
paused.
`motor-effort-analogy.jpg` stays (not a robot photo). The effort-vs-speed hill picture became
`effort-vs-speed-on-a-hill.svg`, a `<PlayFigure>` with TWO buttons (Effort control, Speed control):
the SVG root's `data-modes` lists each button's label and its start/stop on the timeline.
The Get-a-feel-for-circles Reveal has a four-button one, `arcade-circles.svg` (Turn 0.15/0.3/0.5/0.8).
**Arcade's sign, checked against XRPLib source 2026-10-25:** `left = (straight - turn) * scale`,
`right = (straight + turn) * scale`, so **positive Turn bends LEFT**. L6's block note had said "curving
right"; fixed. A PlayFigure's parked frame is t = 0, so anything meant to show before a button is
pressed must be visible AT t = 0 (an opacity animate whose first keyTime is 0 with value 1).

**L5-3's BFS step-through (Brad, 2026-11-15: "something showing how it finds the shortest path so a young student can understand it", one step at a time with an explanation).** `static/img/lesson-m5-03/bfs-steps-xy.svg`, a `<StepFigure>` from `scripts/figures/g53steps.py`: the lesson's own 3×3 trace in 14 steps, each with a headline and one to three plain sentences, the to-visit list as it stands, the walk back along the arrows, and a last step on why the first number D gets is the fewest steps. It replaced the looping `bfs-ripple-xy.svg` in the lesson; the 5-3 deck still uses the looping one. Walk-back highlights are drawn under the circles and the number badges over the rings, or the labels get covered.

**`<TurnToSim>` (src/components/TurnSims.js), 4-5 Step 1, live 2026-12-19 on Brad's yes (asked for on a voice call):** a clickable grid where the robot drives Leg 1 one intersection at a time. A compass shows current_heading (red) and desired_heading (green dashed); the robot turns clockwise a quarter at a time while the matching skeleton comment lights up. "Turn it by hand" changes only the red needle. React + SVG, no figure script. The deck shows a still, `lesson-m4-05/turn-to-sim-still.svg`, exported from the component with its CSS inlined. `turn-to-steps.svg` is no longer used.

**`<TreeFigure>` (Media.js), added 2026-11-11 for L4-6's decomposition tree (Brad's ask):** a tree
that starts with only its top box and opens one level per click (a + on boxes that break down; click
again folds). The SVG marks structure with `data-parent` / `data-node` + `data-expand` (see
`scripts/figures/fdecomp.py`) and is drawn fully open, so it reads in full without scripts. The deck
shows the same tree as one slide per level, on a fixed canvas so boxes don't move.

**Line-following animations from the Nano course (2026-12-18, live 2026-12-19 on
Brad's yes).** Brad asked to lift what applies from his
XRP Nano course. `src/components/LineFollowSims.js` (+ the model in `lineFollowCore.js`)
gives `<LineErrorSim sensors={1|2} />` (drag an XRP across the tape; readings, error and
steer direction update) and `<LineFollowSim sensors={1|2} />` (the lesson's loop on a
taped circle with a KP slider and BASE_EFFORT slider). 2-5 uses both (they replace the
error table, `error-sign.svg` and `kp-tuning-v2.svg`); 2-6 uses `LineErrorSim` in place
of its table and `two-sensor-error.svg`. A pptx can't hold an animation, so since
2026-12-20 (Brad: "Yes, update slides") the 2-5 and 2-6 decks show stills of the
animations, drawn from the same components and model by `scripts/figures/lfstills.js`
(`node scripts/figures/lfstills.js`, output in `scripts/figures/out/`):
`lesson-m2-05/line-error-sim-still.svg`, `lesson-m2-05/kp-sim-still.svg` (runs the loop
at KP 0.2, 0.5, 1.0) and `lesson-m2-06/line-error-sim-two-still.svg`. Their slide notes
say the live version is on the page. 2-6's deck also gained the page's "zero error
doesn't always mean centered" slide. Model tuned so one-sensor KP 0.2 loses the line, 0.5 is
smooth and 1.0 weaves at BASE_EFFORT 0.3, matching the lesson; it is an estimate.

**More Nano-course animations (2026-12-20, Brad: "bring in the controllable animations
... where the wordy explanations can be reduced").** `LineFollowSims.js` also exports
`<LineReadingSim />` (2-1: drag the robot across the tape, both readings and a trace;
it replaced the range bullets and the which-side paragraph), and
`src/components/SensorSims.js` gives `<RandomBounceSim />` (2-4: the lesson's bounce
program on a taped circle with turn(180) and the three randint ranges, floor-covered %,
bounces, a shell log and the running line lit; students run the Step 2 table in it
before the robot, and the "why the middle band" answer is a Reveal) and
`<RangefinderSim />` (5-5: drag a box, the reading wobbles, the `OBSTACLE_CM` check and
its print; no box reads 65535). Stills for the 2-1, 2-4 and 5-5 decks come from
`scripts/figures/sensorstills.js` (seeded runs): `lesson-m2-01/line-reading-sim-still.svg`,
`lesson-m2-04/random-bounce-step1-still.svg`, `random-bounce-ranges-still.svg`,
`lesson-m5-07/rangefinder-sim-still.svg`. The 2-4 deck's "Why 90 to 270" slide is gone (it
gave the answer before the activity). **Finding:** in the model, `randint(90, 270)`
leaves the circle in about half of 200 two-minute runs (a turn near 90 after a shallow
hit); 120-240 about 5%, 135-225 (the Nano course's range) never. The 2-4 Reveal says so;
whether to narrow the range is Brad's call. None of these were clicked in a browser
(the sandbox had no Chromium); they were checked by running the model in Node.

**Module 1's Nano animations (2026-12-20, Brad: "All three", on a draft branch).**
`src/components/ShapeSims.js` gives `<ShapeSim />`: a robot drives repeat/side/turn on a
grid with a running degree total. 1-2 has a free version in "Make other shapes" and two
presets (Turn 90, Turn 60) in the stuck Reveal; 1-4 has `variant="square"` (press
square (20), (35), (60)); 1-5 has `variant="polygon" sidesMax={20}` in "Check your
predictions" (the polygon-calls SVG stays for the deck, and the "circle" answer left the
student text). `src/components/GyroSims.js` gives `<GyroHeadingSim />` (1-1, IMU
calibration: turn, watch the heading add up, Show drift). `src/components/EncoderSims.js`
gives `<EncoderSim />`, `<WheelRollSim />` and `<StraightSim />` (1-6, new "How Straight
knows when it's done" with XRP numbers: 6.0 cm wheel, about 19 cm per turn, 585 counts
per wheel turn). The drawing shows a slotted disk and light with 12 slots so the
counting is visible; **the real XRP encoder is on the motor shaft and magnetic** (my
understanding, not checked on hardware), and the sim's note says so. The Nano's
SpeedSim was not ported. Deck stills come from `scripts/figures/m1stills.js`, which
renders the components themselves with injected state (`renderWith` overrides
useState/useRef by call order; `--order` prints it) and inlines the site's `sim` CSS:
`lesson-01/gyro-heading-sim-still.svg`, `lesson-04/square-sim-still.svg`,
`lesson-06/encoder-sim-still.svg`, `lesson-06/straight-sim-still.svg`.

**Nano-style rework of Module 1 (drafted 2026-12-23, live 2026-12-24 on Brad's "Publish the
draft module 1").** Brad likes the Nano
course better because student-controlled animations replace long text. On his "go ahead and
draft the rest of Module 1", every lesson from 1-1 to 1-12 follows predict, try it, read only
what the animation can't show, then the robot. Checkable answers sit in Reveals; wrap-up
answers sit in a teacher note. **Lesson pages only:** he put slides, teacher guide, sample
programs, templates and solutions on hold until the lessons settle, so those still describe
the old lessons.
- **Renumbered:** old 1-4 and 1-5 are now 1-4 (`lesson-04-parameters-and-polygons`). Old 1-6 is
  now 1-5 (`lesson-05-motors-and-effort`) and 1-6 (`lesson-06-curves-and-circles`). 1-7 to
  1-12 keep their numbers. `src/data/slides.json` still has the three old ids, so 1-4, 1-5 and
  1-6 show no slides link. Entries elsewhere in this file use the old numbers.
- **`<CodeRunSim program="..." />`** (`CodeRunSims.js` + `codeRunCore.js`) runs a short program
  line by line. Programs: `first` (1-1), `callblock` (1-3), `pairs`, `syntax` (1-8), `store`,
  `count`, `order` (1-9), `loop`, `indent`, `counter`, `grow`, `nested` (1-10), `call`, `answer`,
  `local`, `default` (1-11). Some show blocks, some show memory boxes. Add a program there
  instead of writing a new component. Every version was run in real MicroPython (the npm
  package `@micropython/micropython-webassembly-pyscript`) with a stand-in robot, and the
  moves, variables, printed text and error messages match.
- `<DriveSim arcade? />` and `<CircleSim />` (`DriveSims.js`, `driveCore.js`) are in 1-5 and 1-6.
- **Giveaways removed:** the angle rule in 1-2's objectives (students find it in a table),
  finished functions in 1-3, 1-4 and 1-11 (now in Reveals), the halfway formula in 1-9 (only in
  a teacher note, and 2-1 teaches it), and the finished `polygon()` in 1-12's starting file.
- **MicroPython doesn't keep docstrings,** so `help(polygon)` on the robot doesn't print them.
  The old 1-12 said it did.
- 1-10 no longer uses `from XRPLib.defaults import *`; it uses 1-8's setup lines.

**Nano-style rework of Module 2 (2026-12-24, live the same day on Brad's "make draft modules
1-3 live now").** Same pattern and the same hold on supporting materials.
- **Renumbered:** old 2-7 and 2-8 are now 2-7 (`lesson-07-detecting-intersections`), old 2-9 is
  2-8 (`lesson-08-line-tracking-functions`) and old 2-10 is 2-9 (`lesson-09-final-project`).
  `slides.json`, `build_templates.py`, the templates, sample programs and teacher guide still
  use the old numbers.
- **Cut:** `set_threshold()` (nothing after 2-7 used it) and `test_sweep()`. `global` is now
  taught in 5-3, the first place that needs it.
- **New `CodeRunSim` programs:** `spiral`, `compare`, `edge` (2-2), `branch`, `either`, `bounce`
  (2-3), `every` (2-5), `track` (2-7), `spin` (2-8). A program can now draw tape (`tape`), show
  the sensor readings, and keep its last note on screen (`keepNote`).
- `<LineErrorSim ask />` hides the steering until the student presses "Show the steering".
- 2-7's cross strip is 10 cm, so a 90 degree turn can't put the sensors (8.75 cm out) on it.
  Students check that turn by hand over a ruler instead.

**Nano-style rework of Module 3 (2026-12-24, live with Module 2).** Same pattern and the same hold on supporting materials.
- **Renumbered:** old 3-1 and 3-2 are now 3-1 (`lesson-01-driving-on-the-grid`), old 3-3 is 3-2
  (`lesson-02-turning-on-the-grid`) and old 3-4 is 3-3 (`lesson-03-final-project`). Image folders
  keep their old names. `slides.json`, `build_templates.py`, the templates, sample programs,
  teacher guide and `pacing.mdx` ("four lessons") still describe the old module.
- **New `CodeRunSim` programs on a drawn grid:** `arrive`, `several` (3-1), `route`, `around`
  (3-2), `square` (3-3, with the function's code hidden because students write it).
- **The square's loop appears only in teacher notes.** 3-0 uses `square-path.svg`, a copy of
  `square-run.svg` without the panel that prints the loop. No lists before Module 4, so the
  rectangle option is a loop that repeats twice.
- "Segment" (the tape between two intersections) is defined in 3-1. Module 6 relies on it.
- **Not taught anywhere in Modules 1 to 3:** `global` (now 5-3), `set_threshold()` and `elif`.
  5-3 now explains `elif`, and 6-3 no longer claims that students found the biggest number in a
  list in Module 1.

**Nano-style rework of Module 4 (2026-12-24, live the same day on Brad's "make everything thru
Module 4 live").** Same
pattern and the same hold on supporting materials. The seven lessons keep their numbers and file
names, the order stays top-down, and every function name and printed line is unchanged, so Modules
5 and 6 need no edits.
- **New grid animations** (`GridSims.js`, arithmetic in `gridCore.js`): `<PlanSim />` (4-0),
  `<PlannerSim loops={2|4} />` (4-2, 4-3), `<HeadingSim />` (4-4), `<DeliverySim [stub] />` (4-4 to
  4-6: the printed lines beside the robot, with **My own stops**). `<TurnToSim />` stays in 4-5.
- **New `CodeRunSim` programs:** `keep`, `stops` (4-1), `append`, `samelist` (4-2), `check` (4-3),
  `pick` (4-4), `wrap` (4-5).
- **Gone:** the "break it on purpose" steps, the full printouts, `move()`/`extend()` in 4-2, and
  most of the discussion drawings (the files stay, because the slides use some). 4-2's
  `appends-to-loops.svg` is out because it shows the north loop that students write.
- The five deliveries take 26 quarter turns always clockwise, 10 the shorter way, and 10 always
  clockwise in the best order: (1, 0), (2, 2), (2, 3), (3, 1), (0, 0).

**Nano-style rework of Modules 5 and 6 (2026-12-24, live the same day on Brad's "Let's push all of it").**
Lesson pages only: the slides, teacher guide, templates and sample programs follow separately. Lesson numbers, file names and function names are unchanged. Students
read about 40% less. Older entries in this file that quote 5-x or 6-x page text describe the old pages.
- **New animations.** `WaveSims.js` (arithmetic in `waveCore.js`): `<WalkSim />`, `<NumberSim />`, `<WaveSim />`,
  `<StepSim />` (5-1), `<StepSim choose="end" />` (5-3), `<StepSim choose="cost" />` (6-3), `<NeighborsSim [blocks] />`
  (5-2), `<PathCheckSim />` (5-4). `ObstacleSims.js`: `<DetectSim mode="once|until|stops" />` (5-5, 5-6, 5-7), whose
  printed lines match the lessons' programs. `CostSims.js`: `<RaceSim [slider] [planners] />` (6-0, 6-1, 6-4),
  `<CostSim />` (6-2). New `CodeRunSim` programs: `lookup`, `queue`, `setlist`, `handover`, `addlist`, `biggest`, `shape`.
- **Code that changed:** 5-6's "No path" check is `len(path) == 0 and current_position != destination`; its test
  prints `Now at:` (was `Arrived at:`); 5-7 prints `  Now at`, position. The BFS class comment no longer says "Rule 1".
- **A false claim is gone:** 5-6 said Run 2 can find an obstacle that Run 1 missed. For one trip on the 4 by 4
  grid it never can (every placement was checked). With 5-7's four stops it happens rarely.
- `code-pencil-downhill.svg` is out of 5-3 because it shows every line of `bfs_distances()` that students write.
- The worksheets are unchanged, and 5-1's steps still match them word for word.

**HEIF/HEIC from Brad's Mac won't render in a browser** — convert to JPG first.
On his machine ImageMagick handles it (`magick in.heif -background white -flatten
out.jpg`); in this sandbox install the decoder first:

```bash
pip install pillow-heif --break-system-packages
python3 -c "
import pillow_heif; pillow_heif.register_heif_opener()
from PIL import Image
im = Image.open('XRPParts.heif').convert('RGBA')
bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[3])
bg.save('static/img/lesson-01/xrp-parts.jpg', quality=90)"
```

That is where the FIRST version of Lesson 1's labeled kit diagram came from.

**Superseded 2026-09-21.** Brad supplied a new kit diagram and it is now
`static/img/lesson-01/xrp-parts.png` — PNG, not JPEG, because the labels are
black text on white and JPEG rings around them. Processing: trimmed the uneven
white margin to a uniform 24px (the component caps a figure at 520px tall, so
margin is wasted height), then quantized to a 256-color palette — 218KB instead
of 530KB, with no visible loss at render size. The labels are Wheels and tires,
Batteries, Drive Motor, Controller, Rangefinder, Reflectance and Castor wheel;
lesson prose must match those, and the old image's *Line Follower* wording has
been removed. Note the image spells it "Castor"; the prose uses "caster".

## 13. Getting changes onto GitHub (and Brad's Mac)

**Since 2026-10-24 Claude pushes directly.** The Claude GitHub App has push access
to `bradamiller/LearningPython`, so a cloud session clones the repo, edits, builds,
commits and pushes to `main` itself; the Pages workflow (§8) then deploys. Brad's
Mac does not need to be linked, which is what lets him work from a phone or tablet.
The loop:

1. Clone (or reuse) the repo in the cloud workspace, e.g. `/home/claude/learningpython`
   (`git remote set-url origin https://github.com/bradamiller/LearningPython.git`;
   a "repository moved" notice on push is harmless). `npm ci` once.
2. Edit, then `npm run build` — it must be clean.
3. Eyeball it: serve `build/` (`npx serve -l <port> build`) and screenshot with the
   bundled Playwright — `require('<site>/node_modules/playwright-core')`,
   `executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'`. Serve
   and shoot in ONE bash call, and use a fresh port rather than `pkill -f` on the
   old server (that pattern matches the shell's own command line and kills it).
   That Chromium can't decode H.264, so local MP4s show `readyState 0` — expected.
4. Commit as Brad's identity with the session's attribution lines:
   `git -c user.name=bradamiller -c user.email=brad@bradhouse.com commit …`
5. `git push origin HEAD:main`. Tell Brad what was pushed.

**Always push to `main` after every change, without being asked (Brad, 2026-11-14).** He
reviews the work on the live site, not in the repo or on a branch, so a change that is
only committed, or only on a branch, is one he can't see. After any edit: build, commit,
push to `main`, wait for the Pages deploy to succeed, and say it's live. Don't park work
on a branch and wait for a go-ahead to merge.

**Brad's desktop Mac is always on and is the only local copy he uses (Brad,
2026-10-25)** — he has stopped editing the repo on his MacBook. So after every push,
pull on that Mac through the device bridge so it never falls behind. **Brad's Mac then needs a `git pull`** (`/Users/bradmiller/GitHub/LearningPython`).
If the Mac is linked to the session, do it there through the device bridge
(`git pull --ff-only origin main`); otherwise remind him. Uncommitted edits on the
Mac are the one way this goes wrong, so pull before he edits locally.

**If git on the Mac complains about `index.lock`:** the mount sometimes leaves
stale locks and `rm` is blocked until file deletion is granted for the session —
call `device_request_delete_permission` on `/Users/bradmiller/GitHub/LearningPython`,
then `rm -f .git/index.lock .git/HEAD.lock`. The grant lapses between sessions.

*History:* before 2026-10-24 the sandbox had no credentials, so changes went to the
Mac as a tarball (`device_commit_files`, then `tar --overwrite -xzf`) and Brad
pushed. Don't go back to that unless a push is refused.

## 14. Printable knowledge checks

Added 2026-09-18 at Brad's request: teachers can print the questions and students
fill them in by hand, **without losing the interactive versions** on the lesson
pages (he chose to keep both).

**Where the questions live:** in the lesson `.mdx`, as `<KnowledgeCheck>` — exactly
as before. That is the single source of truth. Nothing is duplicated.

**The pipeline** (`npm run checks`, run automatically by `prestart`/`prebuild`):

```
docs/**/lesson-*.mdx  --scripts/extract_checks.js-->  src/data/checks.json
                      --scripts/generate_quiz_pages.js-->  src/pages/checks/**.mdx
```

- `extract_checks.js` parses every `<KnowledgeCheck>` (174 of them across the 45
  lessons) into JSON, with the lesson title, module title and doc path. It fails
  loudly if a question can't be parsed or doesn't have exactly one `correct: true`,
  so a malformed check can't silently vanish from a sheet.
- `generate_quiz_pages.js` writes 91 stub pages — a student sheet and an answer key
  per lesson, plus an index at `/checks` — each three lines long, rendering
  `<QuizSheet>`/`<QuizIndex>` from the JSON. It wipes the folder first, so renamed
  or deleted lessons can't leave stale sheets behind.
- Both outputs are **gitignored**; the build regenerates them. Don't commit them,
  and don't hand-edit them — edit the lesson.

**Pages** live under `src/pages/` (not `docs/`), so a sheet has no sidebar,
breadcrumb or prev/next — it's a handout, not a lesson. URLs:
`/checks/<module>/<lesson>`, `…-key` for the answer key, `/checks` for the index.

**Titles** identify the lesson, per Brad's ask: the module in small caps above,
then "Lesson N · Title — Knowledge Checks", plus a red ANSWER KEY chip on the key.
The student sheet adds Name/Date rules, lettered options, and an "Answer ___ Why?"
line under each question. The key marks the correct option and prints the
explanation that was already written for the interactive version.

**Printing** is plain browser print (Cmd/Ctrl-P): `@media print` in `custom.css`
hides the navbar, footer, sidebar, TOC and the teacher-mode toggle, forces black
on white, and keeps a question from splitting across a page break.

**On each lesson page**, `<QuizLink id="…" />` sits **immediately after the
`</Objectives>` block** — near the top, where a teacher planning the lesson will
see it. (It was first placed just before `## Resources`; Brad couldn't find it
down there, so it moved up on 2026-09-18. Keep it near the top.) Its answer-key
link is wrapped in `.teacherNote teacherNote--inline`, so students don't see it
unless teacher mode is on. The navbar also has a **Printable Checks** entry
pointing at `/checks`, so the whole set is reachable from any page.

**If you add or edit a question:** edit the `<KnowledgeCheck>` in the lesson and
rebuild — the sheet follows. **If you add a lesson:** the sheet and key are
generated automatically; just add a `<QuizLink>` after its `</Objectives>`.

**If the links don't appear while you're working:** restart `npm start`. Component
registration (`src/theme/MDXComponents.js`) is read at server start, so a dev
server that was already running when `QuizLink` was added renders nothing for it.

## 15. Where answers may and may not appear

Added 2026-09-18. Brad flagged that the Drawing Shapes lesson handed students the
answers to the very problems it had just asked them to solve, and asked for that to
be fixed throughout. The rule now has two tiers, and which tier something falls into
depends on **whether the student turns it in**:

| The thing | Where it goes | Student can open it? |
|---|---|---|
| Worked result, finished program, the rule behind a pattern — something they may check *after trying* | `<Reveal>` | Yes, by clicking |
| Anything they hand in: filled tables, challenge solutions, project code, expected test values | `<TeacherNote>` | No |

`<Reveal>` (`src/components/Reveal.js`) is closed by default, so opening it is a
deliberate act rather than something the eye catches while scrolling. Closed content
isn't printed either, which matters because these pages get printed as handouts.
`<TeacherNote>` is the existing teacher-mode box — invisible to students entirely.

Conventions that came out of the pass:

- **Never answer in the next paragraph.** If a section asks "what do you predict?",
  the paragraph after it must not say. Put the answer behind a `<Reveal>`.
- **Blank the givens.** Tables with a worked example: leave exactly one row filled as
  a model and blank the rest, then a `<Reveal>` with the completed table. Lesson 2's
  angle table and M5 L3's Dijkstra trace are the references.
- **Videos are answers too.** Where a video shows the outcome of a prediction, the
  caption says "press play once you've committed to a prediction" rather than
  describing what happens (M1 L6).
- **Don't demonstrate on the same data they just traced.** M5 L3 teaches path
  reconstruction on a throwaway 1×3 strip, then sends students back to their own
  table. Reuse of the activity's own numbers is a spoiler even when it reads like
  teaching.
- **Reference programs are teacher copies.** Every lesson's complete code is a
  `<TeacherNote title="Solution (teacher copy)">` (since 2026-10-19; before that only
  M4 L9, M4 L6's expected values and M2 L10); the student page keeps an outline.
- **Reveals get a hint.** The `hint` prop ("try it first", "fill the table in
  first") prints next to the closed title and is the thing that actually stops a
  student opening it reflexively.

**Lessons touched by this pass:** M1 L2, L3, L5, L6, L7, L9; M2 L4, L6, L10; M3 L4;
M4 L1, L4, L6, L8, L9; M5 L1, L3, L8. If you write a new lesson, apply the table
above as you go — it's much cheaper than another audit.

**M4 L1's "Map it" (fixed 2026-10-28):** its three questions now have a `<Reveal>`
with the answers, and the knowledge check under it asks a different kind of question
(which way to go between two spots in the same column), so neither can be read off
the other.

**Overview pages are exempt from the section conventions (2026-10-28).** A module's
`lesson-00-overview` (M2, M3, M4, M5, M6) has no Activity and no Real-world connections section,
on purpose: it's a map of the module, not a lesson. Every other non-capstone lesson
keeps both.

**The overview pattern (2026-11-05, when 2-0, 3-0 and 5-0 were added).** Each is a
15–20 minute (3-0: 10–15) advance organizer: where the module ends up (2-0 and 3-0
reuse their capstone's animation; 5-0 has `lesson-m5-00/blocked-route-xy.svg` from
`scripts/figures/g50.py`), the big idea, a roadmap table, a wrap-up, and a slide deck
like every lesson. Sidebar label `X-0 · Overview`. They describe each lesson by what
the robot learns to do and never name or explain a construct a later lesson makes
students need (no `while`/`if`/gain in 2-0, no ripples in 5-0, and 5-0's figure is on
a different grid from 5-1's detour activity). The X-1 lessons' opening paragraphs still
introduce their module; that overlap is fine.

**Problem decomposition in 4-0 (Brad, 2026-11-05).** Brad: Module 4 never explained the
method behind the planner/driver split. 4-0 now has a section "Breaking a big problem
into parts" (20–25 min, was 15–20): four steps (state the whole problem; name the parts
and what each takes in and hands back; build and test each alone; connect them), a table
mapping them to Module 4, the tree figure (now `lesson-m4-00/decomposition-one-destination.svg`) from
`scripts/figures/fdecomp.py`, and a knowledge check. "Top-down design" survives only as
the other name for it. Short `Callout`s carry the thread: 4-4 (step 3, planner alone),
4-7 (step 3, the driver splits again), 4-8 "Plan, print, button, drive" (step 4,
connect). 4-9's wrap-up and 5-0's "The swap" point back to it. Decks follow.

**4-0 opens with the whole problem and a pair activity (Brad, 2026-11-08).** Brad: 4-0
should start with the full problem (drive the robot from its start to one destination),
say it's somewhat complex, that one way to tackle that is to break it into simpler
sub-problems, and have pairs suggest the sub-problems. Then: plan first, because a
planning function can be tested without driving a robot; once the plan is right, a second
function takes the plan and drives; a list of tuples carries the path between them. Order
now: the problem (figure `drive-to-destination.svg` from `scripts/figures/fproblem.py`,
no route drawn so it gives no sub-problem away), "Harder than it sounds" (decomposition
named here), "Discuss · How would you split it?" (three teacher-led questions that lead
to plan-then-drive; answers and steering in the teacher note. It replaced a pair activity
on Nov 8 because Brad wanted the questions to lead students to the planning/driving split,
so overviews still have no Activity section), "Plan first, then drive" (list of
tuples, shown in `plan-then-drive.svg` from `scripts/figures/fplan.py`; knowledge check), How the planner computes the route, From one
destination to several (the seven lines), The method behind the split (four steps,
step 1 is now one destination), roadmap, wrap-up. 25–30 min. The tree figure's top box
and the planner-to-driver label changed ("list of (x, y) tuples"), so it was renamed.
The 4-4, 4-7, 4-8 callouts (steps 3 and 4) and 5-0 still match unchanged. **Later on Nov 8 Brad cut 4-0 further:** the "method behind the split" section (four
steps, table, tree figure, its knowledge check and teacher note) is gone, as are the "Those
seven lines" paragraph, the two-halves figure on this page, and the lesson-by-lesson roadmap
(now two sentences under "What's next"). 20–25 min. The 4-4, 4-7, 4-8 callouts no longer
cite step numbers: "Plan first: the planner on its own", "Then drive: the driver splits
again", "Plan, then drive: connect the parts". `decomposition-one-destination.svg` is no
longer used. "Two halves, two jobs" was then folded into "Plan first, then drive" (function names in the Plan/Drive items, separation-of-concerns line, one knowledge check), and the 4-7 callout says the driver "gets split into smaller parts". **Pose (Nov 8, light version, Brad's pick):** 4-7 has a short "The robot's pose" section after "Heading as a number" with `pose.svg` (`scripts/figures/fpose.py`): position plus heading is the pose, a tuple like `((1, 1), 1)`. Code is unchanged: `(position, heading)` stays two variables, and prose/slides in 4-7, 4-8, 4-9, 5-8, 5-9, 6-4 and course-design D4 call that pair the pose. Brad turned down a single `pose` variable. Brad's style rule from the same day, for every lesson: as clear as possible in as few
words as possible; a figure that shows the technique beats paragraphs describing what the
robot does. Verbose explanations lose students.

### 15b. Skeletons, not answers, for the functions students write (2026-10-15)

Brad: the lesson text gave the code for the exercises — "at the bottom of 2-9, all
the code for the LineTrack class is given" — so students could copy instead of
write. Asked for outlines ("list all the methods, but not the code that goes in
the methods"), for the one-at-a-time functions to be *tested* one at a time before
the big program, and for teachers to keep the complete code. **M2 L9 was the model
(2-7/2-8 followed the same day); the sweep across the rest of the course landed
2026-10-19 — see §15c**
(M4 L4–L8, M5 L2–L6, M6 L2/L3, M1 L11 — the ones with full `def`/`class` bodies in
required text). The pattern as built in 2-9:

- **Outline in required text.** `def` line, then the algorithm as numbered `#`
  comments, then `pass`. The prose explains what ends the function and why; it does
  not quote the implementation line. Comment lines stay short enough not to overflow
  the code block at ~1100px (two short comments beat one long one).
- **`pass` is taught once, up front**, as "nothing here yet" — so the file runs with
  every body a placeholder, and so the `pass` inside the sensor-wait loop is the same
  word with the same meaning rather than a new idea. **2026-11-29 (Brad, forum feedback):**
  2-1 now also states the rule (every indented block needs at least one line, or Python
  stops with a syntax error), and only 2-1's two skeleton `pass` lines carry the comment
  `# placeholder: delete when you write the body` (it rides along in every template that
  keeps `get_left()`/`get_right()`). Later skeletons keep a bare `pass`: one reminder
  where `pass` is new, not one per function.
- **The activity builds one function per step and tests it on the robot before the
  next** (track alone on the circle; add drive-past and check the axle is on the
  tape; one turn, with the two symptoms and which way to adjust the blind angle; the
  mirror turn; then the four-line program). The build-and-test-in-order sequence
  moved out of the teacher note into these steps — it's for the student, not the
  teacher. Teacher note keeps the classroom consequence (pairs spread out; fine).
- **Bodies behind one `<Reveal title="Check your …" hint="write and test … first">`**
  after the activity, with a line saying a different-but-working version is fine.
  Reveal = tier 1 of §15 (student may check after trying; closed, not printed).
- **Complete file in `<TeacherNote title="Solution (teacher copy)">`** at the end
  of the activity, named as the file in the source repo's `code/solutions/`. Tier 2.
  Teachers see it in teacher mode; this is the "teacher's guide" for now — a
  separate generated solutions page is still an option if Brad wants one.
- **Class extension: `__init__` given, methods outlined.** The constructor is the new
  idea (composition), so it stays; the methods are `pass` with one comment saying
  "your function, with `self.` in front of the sensor, drivetrain and settings". A
  second `<Reveal>` holds the translated methods. The SideBySide and the "From here
  on, use your class" paragraph are unchanged.
- **Teaching code is not an answer.** The settings block, the whole-file shape and the
  four-line program stay as full code — they show structure, not a body the student
  was asked to write.
- **Setup given, loop theirs (2-2, Brad 2026-10-15).** "They should write the program,
  or at least the loop part, as an exercise — give them the code up to the
  `wait_for_button` call." So for a first-of-its-kind program the imports, objects,
  settings and `wait_for_button()` are given and the rest is a comment outline. In
  2-2 `set_effort()` moved *above* the activity (it was explained after the given
  program), and the infinite-loop section now sits *after* the activity, written to
  be read once a student's robot has driven forever — the trap is the lesson.
  2-3 (same day) follows the same shape: the pseudocode block *is* the commented
  outline, the full bounce program is teacher-only, and the `or` upgrade is stated
  as a condition in prose rather than an `if/else` block with the drive calls.
  2-4 likewise: the change from 2-3 is given as a commented outline of the `if`
  branch, the branch is behind a Reveal, the program is teacher-only, and the
  random-speed challenge is a description (the `/ 100` trick is the exercise).
  2-5 likewise: the loop body is a five-comment outline under the given setup (the
  formulas are taught above it, so the outline is the assembly, not the answer); the
  tuning outcomes moved into a Reveal after a three-value experiment (closing the old
  §3 Todo); the counter-printing loop is three described additions with the code in
  the Reveal; the standalone `%` demo stays as teaching code (no robot, not an answer).
  2-6 likewise: outline under the given setup with the negated correction named in
  the outline (the sign is the concept, taught above it); the hand-slide explorer
  program the teacher note used to run *for* students is now student step 1, written
  from a description.

### 15c. The one growing file: `robot.py`, pasted skeletons, test functions (Brad, 2026-10-18)

Brad's design, agreed 2026-10-18, now the model in M2 L7–L9 (he is reviewing before it
goes further):

- **One file for the course, `robot.py`, born in 2-1** (moved from 2-7 on
  2026-10-18 — Brad: "let them write functions as they go almost from the start …
  testing all the functions as they go and updating them until they are final").
  The start block (imports, the three objects, a `# ===== RUN =====` block with
  `board.wait_for_button()` and one test call) is a code block in 2-1 that students
  copy once. Module 1 stays standalone. **The sensor toolkit accrues one function per
  lesson, each tested in the lesson that needs it:** `get_left()`/`get_right()` +
  `test_sensors()` in 2-1; `THRESHOLD` and `test_drive_to_line()` in 2-2;
  `is_either_on_line()` + `test_bounce()` in 2-3 (the function IS the `or` being
  taught); `test_random_bounce()` in 2-4; `SETPOINT` + one-sensor `get_error()` and the
  `# ===== LINE TRACKING =====` section (`BASE_EFFORT`, `KP`, `test_follow()`) in 2-5;
  `get_error()` **rewritten** two-sensor and `SETPOINT` deleted in 2-6 (the showcase:
  the loop barely changes, only the function did); `is_at_cross()`, `global`, the
  whole-toolkit test and the LineSensor class in 2-7, now titled "Finishing the Sensor
  Toolkit" (file name unchanged). 2-8 and 2-9 add to the end of LINE TRACKING with
  `# --- Lesson 2-x: … ---` sub-banners. Module 2's scratch tests (`test_bounce()` etc.)
  stay in the file: "by the end of the module your file is a record of everything the
  robot has learned to do."
- **Each lesson gives a skeleton to paste above `RUN`.** One copyable code block
  (Docusaurus gives it a copy button) containing: a banner `# ===== SECTION (Lesson
  x-y) =====`; **a 3–5 line comment under the banner saying what the section does and
  how it leans on the sections before it** (Brad: "describes what the functions/classes
  in that section do and how it relates to past sections" — by Module 5 these are the
  file's table of contents); the section's settings in capitals; the function outlines;
  and that lesson's `test_…()` functions. Sections accrue in course order, so they are
  grouped by functionality without pre-drawn empty sections.
- **Two file rules, said in 2-7 and never again:** new code goes above `RUN` (Python
  runs top to bottom; the run block must be last) and the run block calls **one** test
  at a time. Activity steps say "set the run call to `test_turn()`".
- **Hint level fades by module.** Signatures never fade (they are the 1:1 naming
  contract). Level 1, Module 2: outline = numbered `#` comments for every step, tests
  given in full. Level 2, end of Module 2 through Module 3: a docstring saying what the
  function does and what ends it, no steps; **tests become outlines too** — the
  `def test_…():` line and a comment saying what the test should do, body theirs
  (Brad: "giving comments for the test functions and they can write them on their
  own … test-driven-development-light"). Level 3, Modules 4–5: signature plus
  one-line docstring (the algorithm was done on paper in the lesson text); the lesson
  says "write a test that …" and the student names and writes it. The capstone's skeleton is a list of names.
  **The module level is a default, not a rule per function** (Brad, 2026-10-18: "the
  early functions, or the especially complex ones, can have more or less pseudocode as
  comments"). Pick the level by how hard the function is for *that* student at *that*
  point: a one-line helper in Module 3 gets a bare signature; the navigation functions
  — `turn_toward()`, `drive_to()`, `drive_path()` in Modules 3–4, BFS's queue loop and
  path reconstruction in Module 5 — keep a fuller comment outline even late, because
  that is where students need the hand-holding. A composition of pieces they have
  already written and tested gets less; something genuinely new (first class, first
  queue) gets more.
  **4-4 is the worked case (Brad, 2026-11-05, "a little complicated for the students"):**
  its skeleton gives `compute_path()`'s unpacking and the east loop finished, with
  one-line comments for west/north/south ("copy east, flip …"), and both tests
  (`test_paper_paths`, `test_edge_cases`) in full. A "From the trace table to a loop"
  section maps trace rows to loop lines. Loops use plain `path.append((x, y))` (Brad,
  2026-11-08: no `next_spot` variable). Before any coding, "Make your answer key" has
  students hand-write the six expected paths from both tests (worksheet
  static/printables/lesson-4-4-answer-key-worksheet.pdf) plus what is different about
  path 3; the coding steps check every run against that key. The first planner test
  students write themselves is 4-5's `test_from_everywhere()`.
- **Class track: same file, class skeletons.** The class version of a section is pasted
  *in place of* the function section, settings become attributes, the object is created
  right under its class (`sensor = LineSensor()`, `tracker = LineTrack()`), and the test
  functions get the object prefix. 2-7's extension carries the LineSensor skeleton;
  2-9's carries LineTrack (which replaces both the 2-8 and 2-9 function sections).
- **Teacher copy = the section as it stands at the end of the lesson**, plus the run
  block, with a sentence saying earlier sections are unchanged — not the whole file
  every time. Student Reveal holds only the bodies.
- **Settings are capitals from the first paste** (`THRESHOLD` in 2-2, `SETPOINT`/`KP`/
  `BASE_EFFORT` in 2-5, `TURN_EFFORT` in 2-9). 2-5's `Kp` callout now ends: in the
  file it's `KP` because settings are capitals; in prose it stays `Kp`. 2-9 raises
  `BASE_EFFORT` to 0.4 as an edit to the LINE TRACKING settings.
- **Carried through the whole course on 2026-10-19** (2-10, Modules 3–6), one agent per
  module working from this section, then verified by assembling `robot.py` from every
  lesson's teacher copy in course order (1,115 lines, 24 banners, 48 `test_` functions,
  no duplicate `def`s) and running it against stub XRPLib modules: Manhattan 4/7,
  BFS 6/7, Dijkstra 7/7 on the Module 5/6 harness. The file's sections, in order:
  LINE SENSOR · LINE TRACKING (2-8, 2-9, 2-10 sub-banners) · GRID DRIVING (3-2, 3-3,
  3-4) · MANHATTAN PLANNER (4-6) · NAVIGATOR (4-8, 4-9) · GRID GRAPH (5-4) · BFS
  PLANNER (5-6) · OBSTACLES (5-8, 5-9) · WEIGHTED GRAPH · DIJKSTRA PLANNER (6-4).
  Decisions made in that pass that later edits must respect:
  - **Driving tests press the button twice.** `RUN` waits for the button and starts
    the test; a test that plans first prints the plan and then calls
    `board.wait_for_button()` itself before driving (the "plan, print, button, drive"
    habit from 4-8). Paper tests need only the `RUN` press.
  - **Two harnesses, two names.** M4's `run_test(test_name, start, destination,
    expected)` is exact-match (right for Manhattan) and stays; M5 L6's property
    harness is `run_path_test(test_name, planner, start, destination,
    expected_steps)` + `run_no_path_test(...)`, wrapped by `run_all_tests(name,
    planner)` — the polymorphism demo. Module 6 adds `clear_slow_edges()` and a
    seventh "slow row" case inside `run_all_tests()` (Manhattan 4/7, BFS 6/7,
    Dijkstra 7/7). Class track: `HARNESS_BLOCKED` (see the 2026-12-10 static-list entry
    in §9; the `block`/`clear`/`slow` helpers and the slow-edge no-op methods are gone).
  - **In-place rewrites are taught as such** (like `get_error()` in 2-6): 4-5 renames
    `compute_path` → `compute_manhattan_path` and has students watch the old tests fail
    with NameError; 5-4 rewrites `build_grid_graph` → `build_graph(rows, cols,
    blocked)` (since the 2026-11 rewrite there is no `remove_blocked()`); `Manhattan`
    gets a never-read `self.blocked` in 5-3 rather than a second class; on the class track
    `planner = BFS()` replaces `planner = Manhattan()` in 5-5.
  - **Names introduced by the pass** (not renames): `drive_intersections(count)` and
    `SIDE` (M3); `HEADING_NAMES`, `DESTINATIONS` (4-9) vs `CAPSTONE_DESTINATIONS`
    (5-9); `ROWS`/`COLS`, `BLOCKED`, `bfs_distances()`, `print_grid(rows, cols, blocked,
    numbers)`; `OBSTACLE_CM`, `SIMULATED_OBSTACLES`;
    `dijkstra_distances()`, `compare()`, `SLOW_SEGMENT`,
    `PLANNER_NAME`. Rangefinder import/object join the start block in 5-7.
  - Python-concept lessons (4-2 tuples, 4-3 lists, 5-2 dictionaries) keep their
    snippets as scratch demos and say so; nothing from them is pasted into `robot.py`
    except the functions that persist (5-2's graph builder).
  - **Templates and samples are generated** (2026-10-19, Brad: "at the end of each
    module supply the template file … don't add the actual answers", and the same for
    the object-oriented track). `scripts/build_templates.py` reads the lessons and
    writes `static/templates/{function,class}/robot-after-<L>.py` for every lesson that
    changes the file plus `robot-end-of-module-<N>.py`, and `docs/templates.mdx` (sidebar
    entry after how-this-course-works). The recipe in the script is the STRUCTURE
    (what each lesson adds/edits); outlines and bodies come from the lesson fences, so
    **after changing any skeleton, Reveal, teacher copy or extension, re-run
    `python3 scripts/build_templates.py --samples <dir> --verify --xrplib
    <stubs> --scratch <dir>` and commit the regenerated templates** (stub XRPLib
    modules live in the session scratchpad; recreate them from the script's docstring if
    needed). The script also writes the COMPLETE end-of-module files (answers), both
    tracks, into `docs/teacher-guide/sample-programs/_module-<N>-files.mdx`, every line
    inside a `<TeacherNote>` (see §19; changed 2026-11-03, they used to be kept out of
    the site). `--samples <dir>` writes the same files as plain `.py` for running:
    point it at a scratch dir, never commit them, never put them in `static/`. Stub
    XRPLib: one class per module (`board`, `differential_drive`, `reflectance`,
    `rangefinder`, plus `defaults` for Module 1) with `get_default_*()` classmethods and
    no-op motion; the reflectance stub must cycle through white / left / both / right
    readings so the "until the line" and "until the cross" loops end. The generator fails loudly when a recipe name is missing from the
    lessons — that is the signal that a rename needs a recipe edit.
  - Source-repo solution files to (re)name when porting: `lesson-NN-<slug>.py` per
    lesson as cited in each teacher copy; the M3 names are new.

## 16. The 2026-09-18 repo split (how this repo came to exist)

The site started as `curriculum-site/` inside `IntroToPython`, alongside the source
curriculum. Brad split it out once it was clearly its own project.

**What was done, in case it ever needs repeating or explaining:**

```bash
# in IntroToPython — extract the 35 commits that touched curriculum-site,
# rewritten so its files sit at the repo root
git subtree split --prefix=curriculum-site -b curriculum-site-only

# in the new, empty LearningPython repo (which had one stub "first commit")
git fetch <path-to-IntroToPython> curriculum-site-only:imported
git rebase --onto main --root imported -X theirs   # -X theirs: site README wins
git checkout main && git merge --ff-only imported && git branch -d imported
```

Result: linear history, Brad's `first commit` at the root, then all 35 site
commits on top, and a push that fast-forwards (no force-push needed). The
resulting tree hash matched `IntroToPython`'s `HEAD:curriculum-site` exactly, so
nothing was lost or altered in the move.

**What deliberately did NOT come along** (it stays in `IntroToPython`): the source
markdown (`module-01-driving/` … `module-05-dijkstra/` with lesson plans,
worksheets, starter/solution code and slides), the `generate_pptx_*.py` deck
scripts, `course-outline.md`, `Module 1 Content Roadmap.md`, the
`student-guide/`, `teacher-guide/`, `templates/` and `tools/` folders, and
`XRPLib_API_Reference.md`. §2 of this file says where to find them; several are
worth reading when a lesson's source intent is in question.

**Still standing open after the split:**

- `curriculum-site/` is still present in `IntroToPython` (Brad chose to leave it
  until the new repo is proven). Once he's happy, it should be deleted there in
  its own commit with a pointer to this repo, so the two copies can't drift.
- The `curriculum-site-only` branch is still in `IntroToPython` too; it's disposable
  (`git branch -D curriculum-site-only`).
- ~~Netlify was never connected~~ — settled 2026-09-18: publishing goes through
  GitHub Pages instead, `netlify.toml` deleted, and the site is live at its own
  subdomain (§8).
- `IntroToPython` commits with a local identity of `Brad Miller <brad@example.com>`,
  which doesn't link to Brad's GitHub account. This repo is set to
  `bradamiller <brad@bradhouse.com>` to match his own first commit. The imported
  commits keep their original author (`brad@example.com`); only the committer is
  the new identity.

## 17. The pacing guide (/pacing)

Added 2026-09-19. A teacher-facing planning page, generated from the lessons the
same way the printable checks are — nothing is authored twice, so it can't drift.

```
docs/**/lesson-*.mdx  --scripts/extract_pacing.js-->  src/data/pacing.json
                      --src/components/Pacing.js-->   /pacing
```

**What it reads out of each lesson:** the chips in `<LessonHeader meta={[...]}/>`
(the duration and the phase), the `## Activity ·` and `## Challenge N ·`
headings, whether there's a `<QuizLink>`, and the `<KnowledgeCheck>` count. The
page is `src/pages/pacing.mdx` — a hand-written intro (materials, robot ratios,
where the natural pauses are) around a `<PacingGuide />`. `pacing.json` is
gitignored; `npm run pacing` regenerates it and `prestart`/`prebuild` run it.

**Numbers as of 2026-09-27** (L5-8 lost its file-I/O activity): 46 lessons,
2300–2535 minutes of estimated class time (38–42 hours), 61 hand-in activities,
196 knowledge checks.
At 50-minute periods that's 50–54 periods including the two multi-day capstones
at an assumed 2 periods each — about 17–18 weeks at three periods a week, which
is where the home page's "18 weeks" comes from. These are regenerated on every
build; don't hand-edit them, re-read `extract_pacing`'s output.

**Conventions the extractor depends on** (break these and the guide goes wrong,
loudly — it exits non-zero and names the file):

- Every lesson has a duration chip in its header meta: `'50–60 min'`, `'90 min'`,
  or `'Multi-day'` for a capstone. A range becomes lo–hi; `Multi-day` is counted
  separately rather than given invented minutes.
- Hand-in work is an `h2` of the form `## Activity · Name` or
  `## Challenge 1 · Name`. That's the same convention the DO THIS badge keys on
  (§9), so one rule serves both.

**It doubles as a coverage report.** Lessons with no hand-in activity show a dash
in the table, which is how M2 L8 (introduction-to-classes) and M1 L7 stand out —
L7 turned out to have challenges rather than activities, and the extractor was
fixed to count those. M4's overview page legitimately has none.

**If you add a module,** add it to `MODULE_ORDER` and `MODULE_TITLES` at the top
of `scripts/extract_pacing.js` (the same pair exists in `extract_checks.js`).

## 18. The "How this course works" page

Added 2026-09-19 (Brad's philosophy + materials). `docs/how-this-course-works.mdx`
sits at the TOP of the sidebar, above Module 1 — student-visible on purpose:
Brad's call was that none of it is harmful to share, and the experiential
principle in particular works better as a contract with students than as a
technique applied to them.

**The big ideas it states, in Brad's words (2026-09-19) — these are course
design intent, not decoration, so don't contradict them in a lesson:**

1. **Reuse is the spine.** Each module's code is reused by the next: Module 1's
   driving → Module 2's line tracking → Module 3's intersection-to-intersection
   driving → Module 4's navigator → Module 5's planner swap. The end state is a
   complex program nobody wrote in one go. Writing reusable code is presented as
   a real programming skill, and the practical payoff is that every step stays
   small.
2. **Each reusable part is an object** — and that's as far as the OOP goes. This
   is NOT an OOP course; the aim is a feel for how a program can be structured.
3. **The swap is the payoff.** Manhattan and the BFS planner answer the same
   request, so the navigator doesn't care which it holds: get Manhattan working,
   then hand it BFS with almost no other change — and Module 6 does it a third time
   with Dijkstra. All three use `compute_path(self, start, destination)` and
   exclude the start from the path they return (§9); verified 2026-10-15.
4. **Planners are testable without a robot** — they're arithmetic that returns a
   list of intersections. M4 L6 is the worked example.

**Three stated cut points** (also in §9 terms): skip classes and write the same
components as functions (loses the planner swap, keeps everything else); stop
after Manhattan; or teach Dijkstra without the drive-time blocked-intersection
discovery. Note the site currently teaches the class route only — the
functions-first material exists in the source repo and is the deferred rework in
§9, so the page describes the choice as design intent rather than promising
parallel pages.

**Materials list contents** are Brad's (2026-09-19): robots and ratios, browsers,
data USB cables and the first USB pass, floor space, **whiteboard panels** from a
hardware store (a driving surface that works on the floor or across tables, and
the surface the robot draws on with a marker — **Brad is supplying specific panel
recommendations, still TBD**), **dry-erase markers** that fit the robot's marker
holder, tape for floor line courses, and **rechargeable AAs with a charger bank
and two boxes** (charged / needs charging) so a flat robot is a swap, not a lost
period.

**Shared materials list.** `docs/_partials/materials.mdx` is imported by BOTH
this page and `src/pages/pacing.mdx` — one file, two renderings, so they can't
drift. Docusaurus ignores `docs/_partials/`, and an `@site/docs/_partials/…`
import works from `src/pages` as well as from a docs page (verified). Both
extractors now skip `_`-prefixed files and folders; before that, `extract_pacing`
counted the partial as a 46th lesson and failed the build.

## 19. The teacher guide (/teacher-guide)

Added 2026-11-03 at Brad's ask: the old `IntroToPython/teacher-guide/` (six markdown
files) rebuilt as site pages, updated to the lessons as they stand, so nothing is
lost when the source repo is archived. Pages live in `docs/teacher-guide/`, with
their own sidebar (`teacherGuideSidebar` in `sidebars.js`) and a **Teacher Guide**
navbar item, so they stay out of the students' lesson list.

| Page | Built from | Notes |
|---|---|---|
| `index.mdx` (`/teacher-guide`) | new | Teacher mode, the parts of a lesson, where else to look |
| `setting-up.mdx` | `xrp-setup-guide.md` | Rewritten: the old file described VS Code, `pip install xrp` and 0–1000 sensor values, none of which this course uses. Imports the shared materials partial. One `<Todo kind="blocked">`: grid spacing and panel recommendations from Brad |
| `planning.mdx` | `pacing-guide.md` | Module weeks and milestones; the numbers defer to `/pacing` (generated), at its defaults (50 min, 3 a week, multi-day = 2 periods) |
| `python-skills.mdx` | new, 2026-11-30 | Brad: one list of every Python skill, with the lesson that first teaches it, for teachers comparing curricula. Built from each lesson's Objectives and code. Grouped by category, plus "Seen, not taught" and "Not in this course". If a lesson adds, moves or drops a Python feature, update this page too |
| `assessment.mdx` | `assessment-strategy.md` | Rubrics match each project lesson's own teacher note or student-facing rubric table (M4 L9, M5 L9). If you change a lesson's rubric, change it here too |
| `differentiation.mdx` | `differentiation.md` | Trimmed to what fits this course (no IDE or simulator advice) and tied to its features: skeletons, Reveals, extensions, templates |
| `course-design.mdx` | `course-design-decisions.md` + `classes-optional.md` | D1–D10 keep their numbers (code comments cite them), updated to the site: extensions at 2-7/2-9/4-5/4-8/5-5/5-6/6-5, `global` in 2-7, `turn_to()` as the clockwise loop. Later decisions (experiential order, no timed driving, one file, fading hints, where answers go, (x, y), hand-carried obstacles) follow, unnumbered. The source's work plan/status table is dropped: it's done |
| `sample-programs/` | new, filled 2026-11-03 | `index.mdx` (hub) and `module-1.mdx` … `module-6.mdx`, a sidebar category. See "Sample programs" below |

**Public vs. teacher-only:** the pages are public, like `/pacing` and How this
course works; anything that is an answer or complete code goes in a `<TeacherNote>`
(§15). `course-design.mdx` describes algorithms in prose and gives signatures only,
never function bodies.

`scripts/extract_pacing.js` now reads only `module-*` folders (it used to read every
folder under `docs/` that didn't start with `_`, so the teacher guide would have
counted as a module with no duration chips and failed the build).

**Still to do once `rename-introtopython` merges:** two code comments cite the old
decisions doc by path, `src/components/OptionalExtension.js` (D1) and
`scripts/check_name_parity.js` (D8). Point them at `docs/teacher-guide/course-design.mdx`.
They were left alone here because that branch edits the same lines.

### Sample programs (`docs/teacher-guide/sample-programs/`, 2026-11-03)

Brad: "add the program solutions, and update them so they match up with the new
lesson materials." The old `IntroToPython/module-*/code/solutions/` files (49, written
for the old lessons: `draw_square(size)`, (row, col) grids, old lesson numbers) are
**replaced, not ported**: every program here comes from the lessons as they stand.

- **Modules 2–6: generated.** `module-<N>.mdx` is hand-written (a "checking a robot
  against this file" note: which tests are paper-only, what they should print, which
  need a robot, which settings to tune) and imports `_module-<N>-files.mdx`, which
  `scripts/build_templates.py` writes: per track, a lesson-by-lesson table (adds /
  changes or removes / tests) and the complete `robot.py` at the end of the module.
  Never edit the partials; re-run the script.
- **Module 1, 4-2 and 5-3: hand-written** in their module pages, one fenced file per
  activity, each run against the stubs before it went in. Module 1: 1-8 Try it,
  1-9 every answer, 1-10 steps 2 and 3 (both ways), 1-11 the shape library, 1-12
  Option A and B samples. 4-2: the Try it. 5-3: the demonstration program the lesson
  promises (step-by-step trace that matches the lesson's table, then `print_grid`).
  If you change those lessons, change these by hand.
- **Everything answer-like is inside a `<TeacherNote>`.** The pages' public text says
  only what the page is for. The hub says plainly that teacher mode hides content with
  CSS, so it is in the page source.
- **Lesson teacher copies point here.** Each "Solution (teacher copy)" used to name a
  per-lesson file "in the Module N solutions"; they now link the module's sample page.
  The same sentence in student-visible text (extensions, one reveal, 5-3) and the
  Module 6 Resources bullets that listed source-repo solution files were removed.

