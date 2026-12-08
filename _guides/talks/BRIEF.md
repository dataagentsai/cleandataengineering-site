# Brief for writing a team talk content file

One file per talk: `_guides/talks/talk_NN.py` with `TALK` (dict) and `BOOKS` (dict). Copy the shape of
`talk_06.py` exactly. All strings are PLAIN TEXT (the generator escapes them; no HTML, no markdown).
Drawings are functions returning SVG, built with `_guides/team_talks_kit.py` (svg, box, text, arrow,
person, shape and the five colours). viewBox width is always 1000; pass the height and an aria-label.

## Reader
Members of a software and data team in South Asia and beyond. Plain, short, full sentences. Define any
term. Calm tone, no hype. Not every reader is a native English speaker.

## TALK keys
n, slug, title, description (about 150 characters), lede, sections (2 or 3 messages; each may have
draw+cap, paras, bullets, table=(headers, rows)), steps_title, steps, steps_draw (function, caption),
example (made up, 4 or 5 (step, what happens) pairs), traps (3 or 4 of (name, drawing function, caption,
way out)), action, plan (minutes and what to do; the total is the talk length), free (label, url).

## Traps are PICTURES
Each trap drawing is a small cartoon scene that tells the trap without reading the caption: stick people,
objects, a few words in speech boxes. Not a row of labelled boxes. See d_bridge in talk_06.py.
Render your drawings and LOOK at them; fix overlapping or clipped text.

## BOOKS entries: a 10 minute summary
slug -> title, author, one, why (list of paragraphs), ideas (list of (name, [paragraphs])), stories (list
of (title, [paragraphs])), swaps (optional pairs; set swaps_head and swaps_title if the pairs are not
questions), limits, week, links (label, url).
- Target 1,800 to 2,100 words of text per book, which the page shows as about 10 minutes.
- Research each book properly first: author's essays and talks, interviews, publisher material,
  several detailed reviews and critiques. Never use pirated copies.
- Write in our own words. No copied passages. Explain and discuss the ideas; do not retell the book
  chapter by chapter. Add how each idea applies in a software and data team, and mark that as ours
  ("In a data team, ..." is fine).
- Never invent a story, number, quotation or criticism. If good material is thin, write less and say so
  in your report. Shorter and true is better than padded.
- Anything called an example of ours must say it is made up.

## Rules
No names of the owner's team members or employers. Do not name DataAgents, Octave or JKH. Do not make AI
the subject (the Lion Mindset aside, which you are not writing). Do not edit any file except your own
talk_NN.py files and your notes. Do not run git. Do not run team_talks.py's main (it writes the site);
check with: `cd _guides && python3 test_team_talks.py`, and render a talk with
`python3 -c "import team_talks as T; open('<scratch>/p.html','w').write(T.talk(N))"`.
To look at drawings, write each SVG into a plain HTML file in your scratch folder and screenshot it with
headless Chrome ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --screenshot=...).

## Working beside other writers
Other writers are editing other talk files at the same time. Always set TALKS_ONLY to your own numbers,
for example `TALKS_ONLY=7,8 python3 test_team_talks.py`.
