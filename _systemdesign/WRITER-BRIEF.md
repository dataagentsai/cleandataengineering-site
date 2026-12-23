# Brief for writers: System design, principles and the My series

Site: ~/cleandataengineering-site (cleandataengineering.ai). You write ONE file, `_systemdesign/pages_<yourname>.py`, defining `PAGES = [...]`.
Raw material: `_systemdesign/principles-notes.md` (the owner's 44 notes). Worked example of the format: `PAGES`'s first entry, `WHY`, in `_systemdesign/principles.py`. Read both first.

## Page format

Each page is a dict: `slug`, `title`, `summary` (one plain sentence), `group` (exact string given in your assignment), `order` (int, 10, 20, ...), `blocks`.
Blocks are tuples: `("p", text)`, `("h", heading)`, `("f", fn)` where fn() returns a drawing, `("l", [bullets])`, `("t", [headers], [[row cells]...])`.
Text is plain (it is HTML-escaped; no markup, no links inside text). `kit`, `figure` and `E` are injected as module globals (do not import them).
Drawings: copy the style of d_cheap_code / d_arrows in principles.py: `kit.box(x,y,w,h,title,sub_lines,kind)` kinds bx (blue), bxs (butter), solid (lavender, the star), bxm (dashed); `kit.arrow(x1,y1,x2,y2)`; `kit.text(x,y,s,cls,anchor)` cls "tt" title, "sm" small, "tx" normal; wrap in `figure(w, h, body, aria_label, caption)`. Keep text inside boxes short (box width about 9 px per character at the default size). Use only these kit calls.

## Shape of a PRINCIPLE page (one page per group of related ideas, one picture per principle)

1. Opening paragraph: the plain reason this matters, in the AI era too (2-3 sentences).
2. For EACH principle in the page: an `h` heading (the name, plus the plain expansion if it is an acronym), one picture, 2-4 plain sentences: what it means, what it looks like when you break it, one tiny concrete example (no code unless it is 3 lines).
3. A comparison table of all principles on the page: Principle | Ask yourself | Warning sign.
4. "Check yourself": 3 questions.
5. Where two principles pull against each other, say so (trade-off). Never present one as always right.

## Shape of a WORKED DESIGN page (My series)

Follow the existing worked designs (read `topics.py` url-shortener and news-feed bodies): requirements and out of scope; the estimate with numbers; the API; the data; the simple version (picture); the hard parts (pictures); failure and what breaks first; cost; trade-offs; check yourself. 3-5 drawings. Title format: "MyYoutube: a video platform" etc. General design only. No private plans, no project names beyond the series title, no claims about any real company's internals.

## Rules (the owner's and the site's)

- Plain words. Define every term at first use. No arrow chains or symbol shorthand in prose; full sentences. Explain why before how. Teach from zero.
- Simple and pictorial: every principle gets a drawing. A reader should get the idea from the picture alone.
- No em dashes. No emoji. No marketing words. Never mention any client, employer, DataAgents, Octave, or the owner's name or email.
- Numbers you state must be defensible rough numbers; say "about". Do not invent benchmarks or quote prices.
- Do not duplicate existing pages: link to them by naming them in a sentence (e.g. "see the caching page") but do not copy. Existing: how-to-approach, estimation, scalability, load-balancing, caching, queues, rate-limiting, reliability, api-and-services, replication-sharding, consistency-cap, consistent-hashing, url-shortener, news-feed, chat-system, rate-limiter-design, key-value-store.
- Light only, white background (the kit handles it).
- Testing thinking: if you give code or test examples, prefer table-driven tests.

## Verify before you report

1. `cd ~/cleandataengineering-site && python3 _systemdesign/build.py` must run clean (it loads every pages_*.py; if another writer's file breaks the build, tell me, do not edit it).
2. Screenshot each of your pages and LOOK at the drawings: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --screenshot=/private/tmp/claude-501/s/211497500073/scratchpad/<slug>.png --window-size=1100,4000 file:///Users/ishaan/cleandataengineering-site/system-design/<slug>/index.html` then read the PNG. Fix overflowing text, overlapping boxes, arrows that miss.
3. Do not commit, do not push, do not touch any file except your own pages_<yourname>.py (and the scratchpad screenshots). The build writes system-design/<slug>/ itself.
4. Report: your slugs, and anything you could not do.
