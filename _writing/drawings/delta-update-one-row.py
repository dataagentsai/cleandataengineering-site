"""Drawings for 'What actually happens when you UPDATE one row in a Delta table'.
kit, figure, E and ROOT are injected by build.py."""

# lane geometry shared by the static SVG (Python) and the moving parts (JavaScript)
_FX, _FS, _FW, _FH = 20, 58, 48, 66      # file i sits at x = _FX + i * _FS
_LANES = [("off", 70, "DELETION VECTORS OFF"), ("on", 330, "DELETION VECTORS ON")]


def _lane(key, y, title):
    t = kit.text
    d = t(20, y - 14, title, "lbl")
    for i in range(10):
        x = _FX + i * _FS
        d += (f'<rect id="du-{key}-f{i}" class="pf pf-bx" x="{x}" y="{y}" width="{_FW}" height="{_FH}" rx="4"/>'
              f'<rect id="du-{key}-o{i}" class="ln" x="{x}" y="{y}" width="{_FW}" height="{_FH}" rx="4"/>')
        for j in range(4):
            d += f'<line class="ln" x1="{x + 8}" y1="{y + 14 + j * 11}" x2="{x + _FW - 8}" y2="{y + 14 + j * 11}" style="opacity:.35"/>'
        d += t(x + _FW / 2, y + _FH + 16, f"f{i + 1}", "sm", "middle")
    d += f'<circle id="du-{key}-dot" class="zr" cx="{_FX + 4 * _FS + 24}" cy="{y + 36}" r="8"/><circle class="ln" cx="{_FX + 4 * _FS + 24}" cy="{y + 36}" r="8"/>'
    d += f'<circle class="zr" cx="{470}" cy="{y - 19}" r="6"/><circle class="ln" cx="470" cy="{y - 19}" r="6"/>' + t(482, y - 14, "row 424242: Pune", "sm")
    d += f'<circle class="zg" cx="610" cy="{y - 19}" r="6"/><circle class="ln" cx="610" cy="{y - 19}" r="6"/>' + t(622, y - 14, "Sydney", "sm")
    # the new file
    if key == "off":
        d += (f'<g id="du-{key}-new" style="display:none"><rect class="pf pf-bxs" x="610" y="{y}" width="{_FW}" height="{_FH}" rx="4"/>'
              f'<rect id="du-off-bar" class="pf pf-solid" x="610" y="{y + _FH}" width="{_FW}" height="0" rx="4"/>'
              f'<rect class="ln" x="610" y="{y}" width="{_FW}" height="{_FH}" rx="4"/>'
              f'<circle class="zg" cx="634" cy="{y + 36}" r="7"/><circle class="ln" cx="634" cy="{y + 36}" r="7"/>'
              + t(634, y + _FH + 16, "f11, 7 MB", "sm", "middle") + '</g>')
    else:
        d += (f'<g id="du-{key}-new" style="display:none"><rect class="pf pf-bxs" x="622" y="{y + 40}" width="24" height="26" rx="3"/>'
              f'<rect class="ln" x="622" y="{y + 40}" width="24" height="26" rx="3"/>'
              f'<circle class="zg" cx="634" cy="{y + 53}" r="6"/><circle class="ln" cx="634" cy="{y + 53}" r="6"/>'
              + t(634, y + _FH + 16, "f11, 1.4 KB", "sm", "middle") + '</g>')
        dx = _FX + 4 * _FS + 30
        d += (f'<g id="du-on-dv" style="display:none"><rect class="zy" x="{dx}" y="{y - 10}" width="30" height="18" rx="3"/>'
              f'<rect class="ln" x="{dx}" y="{y - 10}" width="30" height="18" rx="3"/>' + t(dx + 15, y + 3, "DV", "sm", "middle") + '</g>')
    d += f'<rect id="du-{key}-scan" class="lnc" x="{_FX - 5}" y="{y - 5}" width="{_FW + 10}" height="{_FH + 10}" rx="6" style="fill:none;display:none"/>'
    d += f'<text id="du-{key}-say" class="tx" x="20" y="{y + 118}"> </text><text id="du-{key}-say2" class="tx" x="20" y="{y + 140}"> </text>'
    d += t(20, y + 176, "rows copied", "sm") + f'<text id="du-{key}-rows" class="bd" x="110" y="{y + 176}">0</text>'
    d += t(230, y + 176, "new bytes written", "sm") + f'<text id="du-{key}-bytes" class="bd" x="358" y="{y + 176}">0</text>'
    # the log
    d += f'<rect class="hz" x="700" y="{y - 22}" width="290" height="200" rx="10"/>' + t(715, y + 2, "_delta_log", "bd")
    d += t(715, y + 32, "00000.json  WRITE: add f1 to f10", "tx")
    d += t(715, y + 56, "00001.json  set deletion vectors " + key, "tx")
    d += f'<g id="du-{key}-log" style="display:none"><rect class="pf pf-bxs" x="708" y="{y + 66}" width="274" height="66" rx="6"/>'
    d += t(715, y + 86, "00002.json  UPDATE:", "tx")
    if key == "off":
        d += t(730, y + 106, "remove f5", "tx") + t(730, y + 124, "add f11 (7 MB)", "tx")
    else:
        d += t(730, y + 106, "remove f5, add f5 + vector", "tx") + t(730, y + 124, "add f11 (1.4 KB)", "tx")
    d += '</g>'
    return d


def drawing_du_sim():
    t = kit.text
    d = '<text id="du-step" class="bd" x="20" y="26">Before: 10 files of 100,000 rows. Row 424242, in f5, says Pune.</text>'
    for key, y, title in _LANES:
        d += _lane(key, y, title)
    d += '<line class="lnd" x1="10" y1="285" x2="990" y2="285"/>'
    btn = ('style="font:14px var(--sans);border:1.5px solid var(--ink);background:#fff;color:var(--ink);'
           'padding:4px 16px;border-radius:var(--wob);cursor:pointer;margin:0 8px 8px 0"')
    return f'''<figure class="drawing sim" id="du-sim">{kit.DEFS}
<div style="display:flex;flex-wrap:wrap;align-items:center"><button id="du-play" {btn}>Play</button><button id="du-step-btn" {btn}>Step</button><button id="du-reset" {btn}>Reset</button></div>
<svg viewBox="0 0 1000 530" role="img" aria-label="Two copies of a Delta table, each ten files and a log. Running UPDATE on one row: with deletion vectors off, the whole file f5 is copied into a new 7 MB file and f5 is removed; with deletion vectors on, f5 stays, gets a small deletion vector, and a tiny 1.4 KB file holds the new row. Both logs gain one new entry.">{d}</svg>
<figcaption>Simulation, not a measurement: the steps follow what the real run did, and the sizes are from it. Press Play, or Step through it.</figcaption></figure>
<script>(function(){{
var FX={_FX},FS={_FS};
function $(id){{return document.getElementById(id);}}
function show(id,on){{$(id).style.display=on?"inline":"none";}}
function say(k,a,b){{$("du-"+k+"-say").textContent=a||" ";$("du-"+k+"-say2").textContent=b||" ";}}
var STEPS=["Before: 10 files of 100,000 rows. Row 424242, in f5, says Pune.",
 "Step 1: UPDATE ... SET city = 'Sydney' WHERE id = 424242. Spark first has to find the row.",
 "Step 2: write the change. This is where the two tables part ways.",
 "Step 3: commit. One new numbered file in the log makes the change real.",
 "Step 4: a reader opens the table. Both now say Sydney."];
var step=0,timer=null,anim=null;
function reset(){{
  ["off","on"].forEach(function(k){{
    for(var i=0;i<10;i++){{$("du-"+k+"-f"+i).setAttribute("class","pf pf-bx");$("du-"+k+"-f"+i).style.opacity=1;$("du-"+k+"-o"+i).style.opacity=1;}}
    show("du-"+k+"-new",0);show("du-"+k+"-log",0);show("du-"+k+"-scan",0);
    $("du-"+k+"-dot").setAttribute("class","zr");
    $("du-"+k+"-rows").textContent="0";$("du-"+k+"-bytes").textContent="0";say(k);
  }});
  show("du-on-dv",0);$("du-off-bar").setAttribute("height",0);
}}
function scanTo(n,done){{
  var i=0;["off","on"].forEach(function(k){{show("du-"+k+"-scan",1);}});
  anim=setInterval(function(){{
    ["off","on"].forEach(function(k){{$("du-"+k+"-scan").setAttribute("x",FX-5+i*FS);}});
    if(i>=n){{clearInterval(anim);anim=null;done();}}i++;}},180);
}}
function grow(done){{
  var h=0,H={_FH};anim=setInterval(function(){{h=Math.min(H,h+3);
    $("du-off-bar").setAttribute("height",h);$("du-off-bar").setAttribute("y",{_LANES[0][1]}+H-h);
    $("du-off-rows").textContent=Math.round(99999*h/H).toLocaleString("en-IN");
    $("du-off-bytes").textContent=(7.04*h/H).toFixed(1)+" MB";
    if(h>=H){{clearInterval(anim);anim=null;done&&done();}}}},40);
}}
function go(n){{
  if(anim){{clearInterval(anim);anim=null;}}
  reset();step=n;$("du-step").textContent=STEPS[n];
  if(n>=1){{
    var found=function(){{["off","on"].forEach(function(k){{$("du-"+k+"-f4").setAttribute("class","pf pf-bxs");}});
      say("off","Found it in f5.","Spark read the files to locate the row.");say("on","Found it in f5.","Same search: the row still has to be found.");}};
    if(n===1){{scanTo(4,found);return;}}
    found();["off","on"].forEach(function(k){{$("du-"+k+"-scan").setAttribute("x",FX-5+4*FS);show("du-"+k+"-scan",1);}});
  }}
  if(n>=2){{
    show("du-off-new",1);show("du-on-new",1);show("du-on-dv",1);
    say("off","Copy all of f5 into a new file f11,","99,999 untouched rows plus the one changed row.");
    say("on","Mark the old row deleted (a 43-byte vector),","and write just the new row into a tiny file f11.");
    $("du-on-rows").textContent="0";$("du-on-bytes").textContent="1.4 KB";
    if(n===2){{grow();}}else{{$("du-off-bar").setAttribute("height",{_FH});$("du-off-bar").setAttribute("y",{_LANES[0][1]});
      $("du-off-rows").textContent="99,999";$("du-off-bytes").textContent="7.0 MB";}}
  }}
  if(n>=3){{
    show("du-off-log",1);show("du-on-log",1);show("du-off-scan",0);show("du-on-scan",0);
    $("du-off-f4").style.opacity=.3;$("du-off-o4").style.opacity=.3;$("du-off-dot").setAttribute("class","hz");
    say("off","f5 leaves the table (it stays on disk","until VACUUM). f11 takes its place.");
    say("on","f5 stays in the table, now with its","deletion vector. f11 joins it.");
  }}
  if(n>=4){{
    say("off","The reader skips f5 and reads f11:","Sydney. Simple to read, costly to write.");
    say("on","The reader reads f5, skips the marked row,","then reads f11: Sydney. Cheap to write.");
    $("du-on-dot").setAttribute("class","hz");
  }}
}}
function stop(){{clearInterval(timer);timer=null;$("du-play").textContent="Play";}}
function next(){{if(step>=4){{stop();return;}}go(step+1);}}
function play(){{if(step>=4)go(0);timer=setInterval(next,1900);next();$("du-play").textContent="Pause";}}
$("du-play").onclick=function(){{timer?stop():play();}};
$("du-step-btn").onclick=function(){{stop();if(step>=4)go(0);else next();}};
$("du-reset").onclick=function(){{stop();go(0);}};
go(0);
if("IntersectionObserver" in window){{var io=new IntersectionObserver(function(es){{
  if(es[0].isIntersecting){{io.disconnect();play();}}}});io.observe($("du-sim"));}}
}})();</script>'''


def drawing_du_read():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 22, "with deletion vectors on, every reader does one small extra step", "sm", "middle")
    d += b(10, 60, 170, 90, "1. Read the log", ["which files make", "up the table now"], "bx")
    d += a(182, 105, 218, 105)
    d += b(220, 60, 190, 90, "2. Read f5", ["and its deletion", "vector, 43 bytes"], "bxs")
    d += a(412, 105, 448, 105)
    d += b(450, 60, 190, 90, "3. Skip the row", ["the vector says", "row 424242 is gone"], "solid")
    d += a(642, 105, 678, 105)
    d += b(680, 60, 170, 90, "4. Read f11", ["the new row:", "Sydney"], "bx")
    # a page with one line struck through and a sticky note
    d += '<rect class="hz" x="880" y="50" width="90" height="115" rx="4"/>'
    d += "".join(f'<line class="ln" x1="892" y1="{70 + j * 16}" x2="958" y2="{70 + j * 16}"/>' for j in range(6))
    d += '<line class="lnc" x1="888" y1="102" x2="962" y2="102"/>'
    d += '<rect class="zy" x="930" y="125" width="34" height="30" rx="2"/><rect class="ln" x="930" y="125" width="34" height="30" rx="2"/>'
    d += t(925, 190, "a sticky note, not a reprint", "sm", "middle")
    return figure(1000, 205, d,
                  "Four steps for a reader: read the log, read file f5 and its 43-byte deletion vector, skip the row the vector marks, read the small new file f11. Beside it, a page with one line struck through and a sticky note.",
                  "Deletion vectors move work from the writer to the reader. The reader's extra step is small, until the notes pile up.")


def drawing_du_later():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 22, "the bill for cheap updates arrives later, and you choose when to pay it", "sm", "middle")
    d += b(10, 55, 220, 100, "Monday", ["one update: one vector,", "one tiny file"], "bx")
    d += a(232, 105, 262, 105)
    d += b(265, 55, 220, 100, "By Saturday", ["hundreds of updates:", "vectors and tiny files"], "bxs")
    for j in range(7):
        d += f'<rect class="pf pf-bxs" x="{290 + j * 26}" y="170" width="18" height="16" rx="2"/><rect class="ln" x="{290 + j * 26}" y="170" width="18" height="16" rx="2"/>'
    d += a(487, 105, 517, 105)
    d += b(520, 55, 220, 100, "OPTIMIZE or REORG", ["rewrites files, folds in", "the vectors, once"], "solid")
    d += a(742, 105, 772, 105)
    d += b(775, 55, 215, 100, "VACUUM", ["deletes old files after", "the retention period"], "bxm")
    return figure(1000, 200, d,
                  "Monday, one update adds one vector and one tiny file. By Saturday hundreds of updates have added many vectors and tiny files. OPTIMIZE rewrites the files once and folds the vectors in. VACUUM later deletes the old files.",
                  "Deletion vectors don't remove the rewrite; they batch it. Maintenance does the copying once, on your schedule.")


DRAWINGS = {"du-sim": drawing_du_sim, "du-read": drawing_du_read, "du-later": drawing_du_later}
