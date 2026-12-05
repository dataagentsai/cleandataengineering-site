# Wave 1 brief (5 Dec 2026): on top of WRITER-BRIEF.md

Read `_writing/WRITER-BRIEF.md` first; every rule there still applies (3 to 5 drawings, 10-minute read at most, plain
full sentences, no arrow chains, Indian examples, never name the organisations listed in rule 6, draft: true, do not
edit build.py, planned.py, other posts or other drawing files, do not commit or publish). This brief adds:

## Front matter for this wave

- `title:` exactly as in `_writing/planned.py` (the "Wave 1" block at the top), character for character.
- `date: 2026-12-05`
- `subject:` the stream given for the title in planned.py. `audience:` and `kind:` as in planned.py.
- `deeper:` and `deeper_label:` as given in your task.

## Article shape (from the reach plan)

1. **Hook**: 2 or 3 short paragraphs with a person, a problem and a number. Example: "Priya's Spark job ran for 40
   minutes. It should have taken 4." Invented people and story numbers are fine when they are clearly a story;
   **measured numbers are never invented** (see below).
2. **The hero**: one big drawing, or for posts marked Sim, an interactive simulation (below). It must make sense on its own,
   because it is also the LinkedIn picture.
3. **Two or three sections**, each built around one picture.
4. **The proof**: a table copied from a real run (Bench posts), or a comparison table ending in a verdict ("pick this when").
5. **What goes wrong**: 3 to 5 common mistakes.
6. **"N questions to check your own ..."**
7. A closing line.

## Numbers: the benchmark rule

- Measured numbers come ONLY from the JSON files named in your task (`_writing/bench/*.json`), produced by real runs on a
  laptop (8 GB RAM, Apple M2, PySpark 3.5.1, delta-spark 3.2.0, local mode). Say so in the post in one plain sentence,
  e.g. "We ran this on a laptop with local Spark; the numbers are from one run." Laptop numbers are small; explain what
  changes on a cluster where it matters (the JSON files carry notes).
- Read the JSON yourself and copy numbers exactly (round sensibly). If a result surprises you, report it honestly rather
  than smoothing it over; a surprise explained is the best part of a post.
- Posts without a JSON file may build their own tiny measured example with **Python's built-in sqlite3 only**
  (no Spark, no pip installs). Save the script as `_writing/bench/<slug>.py` writing `_writing/bench/<slug>.json`, and
  run it with `python3`. Otherwise use clearly framed example numbers ("say, ₹40,000").
- **Never run Spark, Java or pip.** The machine has 8 GB of RAM and other work is running on it.

## Simulations (posts marked Sim)

A drawing function may return any HTML, not only `figure(...)`. For a simulation, return one self-contained block:

```python
def drawing_xx_sim():
    return '''<figure class="drawing sim" id="xx-sim"> ... buttons, an <svg> using the kit classes ... 
    <figcaption>Simulation, not a measurement: ...</figcaption></figure>
    <script>(function(){ ... vanilla JS, no libraries, no network ... })();</script>'''
```

Rules: vanilla JavaScript only; no external scripts, fonts or fetches; scope everything inside an IIFE and an id prefix
unique to your post; light colours only (white background, the kit's ink and pastel classes, or CSS variables such as
`var(--ink)`, `var(--butter-wash)`, `var(--peri-wash)`); at most about 150 lines of JS; works at 1100 px and on a phone
(SVG with a viewBox, buttons that wrap). Buttons: Play, Step, Reset at most. Caption every simulation "Simulation, not a
measurement", and if real numbers exist, put them in a table right after it. The simulation still counts as one of the
3 to 5 drawings; the others are normal kit drawings.

## Checking your work

Follow "Check your work" in WRITER-BRIEF.md. Take **one screenshot at a time** (the machine is short of memory). For a
simulation, also take a screenshot after it has run: add `--virtual-time-budget=8000`. Make sure the page has no
JavaScript errors: open the preview with
`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --enable-logging=stderr --v=0 --dump-dom "file://..." 2>&1 | grep -i "uncaught\|error" | head`
and fix anything reported.

## Reply

As WRITER-BRIEF.md says, per post: slug, word count, drawing names with one line each, the JSON files and numbers used,
and anything you were unsure about.
