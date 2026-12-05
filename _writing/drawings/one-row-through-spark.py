"""Drawings for 'Why did my Spark job take 40 minutes? Follow one row through the cluster'.
kit, figure, E and ROOT are injected by build.py."""
import json as _json

# boxes of the simulation: name -> (x, y, w, h); shared by the static SVG and the moving parts
_B = {"driver": (390, 15, 220, 90),
      "read": (40, 190, 130, 70), "filter": (185, 190, 130, 70), "write": (330, 190, 125, 70),
      "disk": (340, 312, 100, 70),
      "fetch": (545, 190, 130, 70), "sort": (690, 190, 130, 70), "out": (835, 190, 130, 70),
      "src": (40, 425, 230, 70), "dst": (730, 425, 250, 70)}

# the steps: job clock in seconds (a made-up 40-minute job), where the row card sits, which box glows, what is said
_STEPS = [
    (0, (155, 530), "driver", "0:00. Priya clicks Run. The driver reads her code and makes a plan with two stages, cut where rows must change tasks. Our row, order 1042 for ₹780 from Pune, is still sitting in input file 7."),
    (150, (105, 290), "read", "2:30. A map task for file 7 finally gets a free core on executor 1 and reads the file. Our row is one of about a million in it. Most of those two and a half minutes were spent waiting for a core."),
    (300, (250, 290), "filter", "5:00. Filter: is the city Pune? Yes, so the row is kept. This is a narrow step: the row does not leave its task, and the check takes far less than a millisecond."),
    (720, (390, 347), "write", "12:00. Shuffle write. Spark hashes the customer number to pick one of 200 piles (pile 17) and writes the row into that pile on executor 1's local disk."),
    (1260, (390, 347), "disk", "21:00. Waiting. Stage 2 cannot start until every map task in stage 1 has finished, including the slowest one. Our row sits on disk the whole time and does nothing."),
    (1560, (610, 290), "fetch", "26:00. Fetch. Reduce task 17 on executor 2 pulls pile 17 from every map task, across the network. Our row travels with its pile."),
    (2280, (755, 290), "sort", "38:00. Sort. Task 17 sorts its rows by customer. It also got one very big customer's orders, so it is the last task still running while 199 others are done."),
    (2400, (855, 530), "dst", "40:00. Write. The row lands in a Parquet file in the output table, and the driver marks the job done. Real work on our row: well under a second. Waiting: almost all of the 40 minutes."),
]

_JS = r"""(function(){
var B=__B__,S=__S__;
function $(id){return document.getElementById(id);}
var row=$("otr-row"),spot=$("otr-spot"),clock=$("otr-clock"),say=$("otr-say"),bar=$("otr-bar");
var cur=0,anim=null,play=null;
function fmt(s){s=Math.round(s);var m=Math.floor(s/60),r=s%60;return m+":"+(r<10?"0":"")+r;}
function put(x,y,t){row.setAttribute("transform","translate("+x+","+y+")");clock.textContent=fmt(t);
  bar.setAttribute("width",Math.max(0,560*t/2400));}
function glow(i){var b=B[S[i][2]];spot.setAttribute("x",b[0]-9);spot.setAttribute("y",b[1]-9);
  spot.setAttribute("width",b[2]+18);spot.setAttribute("height",b[3]+18);
  say.textContent="Step "+(i+1)+" of "+S.length+". "+S[i][3];}
function go(i){ // move the row card from step cur to step i
  if(i>=S.length)return false;
  var a=S[cur],b=S[i],k=0,n=25;clearInterval(anim);glow(i);
  anim=setInterval(function(){k++;var f=k/n,e=f<.5?2*f*f:1-Math.pow(-2*f+2,2)/2;
    put(a[1][0]+(b[1][0]-a[1][0])*e,a[1][1]+(b[1][1]-a[1][1])*e,a[0]+(b[0]-a[0])*f);
    if(k>=n){clearInterval(anim);anim=null;}},40);
  cur=i;return true;}
function stop(){clearInterval(play);play=null;$("otr-play").textContent="Play";}
function start(){if(cur>=S.length-1)reset();if(play)return;$("otr-play").textContent="Pause";
  play=setInterval(function(){if(!go(cur+1)||cur>=S.length-1)stop();},1900);go(cur+1);}
function reset(){stop();clearInterval(anim);cur=0;put(S[0][1][0],S[0][1][1],0);glow(0);}
$("otr-play").onclick=function(){play?stop():start();};
$("otr-step").onclick=function(){stop();if(cur>=S.length-1)reset();else go(cur+1);};
$("otr-reset").onclick=reset;
reset();
if("IntersectionObserver" in window){var io=new IntersectionObserver(function(es){
  if(es[0].isIntersecting){io.disconnect();start();}});io.observe($("otr-sim"));}else start();
})();"""


def drawing_otr_sim():
    b, t = kit.box, kit.text
    d = ('<rect class="bxm" x="20" y="150" width="455" height="250" rx="14"/>' + t(38, 177, "EXECUTOR 1: A MAP TASK", "lbl")
         + '<rect class="bxm" x="525" y="150" width="455" height="250" rx="14"/>' + t(543, 177, "EXECUTOR 2: REDUCE TASK 17", "lbl"))
    d += '<rect id="otr-spot" class="pf pf-bxs" x="0" y="0" width="0" height="0" rx="16"/>'
    d += t(20, 34, "job clock", "lbl") + '<text id="otr-clock" class="tt" style="font-size:34px" x="20" y="76">0:00</text>'
    d += b(*_B["driver"], "Driver", ["makes the plan,", "hands out tasks"], "bxs")
    d += '<line class="lnd" x1="430" y1="108" x2="250" y2="150"/><line class="lnd" x1="570" y1="108" x2="750" y2="150"/>'
    # executor 1: the map side
    d += b(*_B["read"], "Read", "from the file", "bx") + b(*_B["filter"], "Filter", "city = Pune?", "bx")
    d += b(*_B["write"], "Write pile", "pile 17 of 200", "bx")
    d += ('<path class="hz" d="M345,322 L345,372 Q390,388 435,372 L435,322"/>'
          '<ellipse class="hz" cx="390" cy="322" rx="45" ry="11"/>') + t(250, 352, "local disk", "sm", "middle")
    # executor 2: the reduce side
    d += b(*_B["fetch"], "Fetch", "pile 17, all maps", "bx") + b(*_B["sort"], "Sort", "by customer", "bx")
    d += b(*_B["out"], "Write", "a Parquet file", "bx")
    d += '<path class="lnd" d="M440,350 Q500,350 548,302" marker-end="url(#ar)"/>' + t(500, 380, "network", "sm", "middle")
    # storage at the bottom
    d += b(*_B["src"], "Input files", "orders, 16 files", "bxm") + b(*_B["dst"], "Output table", "Parquet files", "bxm")
    d += '<line class="lnd" x1="105" y1="425" x2="105" y2="308"/><line class="lnd" x1="900" y1="262" x2="900" y2="425"/>'
    d += t(20, 102, "made-up times", "sm")
    # the row card, drawn last so it sits on top
    d += ('<g id="otr-row" transform="translate(155,530)"><rect class="bxs" x="-55" y="-15" width="110" height="30" rx="7"/>'
          '<text class="tx" x="0" y="6" text-anchor="middle">order 1042</text></g>')
    btn = ('style="font:14px var(--sans);border:1.5px solid var(--ink);background:#fff;color:var(--ink);'
           'padding:4px 16px;border-radius:var(--wob);cursor:pointer;margin:0 8px 8px 0"')
    js = _JS.replace("__B__", _json.dumps(_B)).replace("__S__", _json.dumps([[s[0], list(s[1]), s[2], s[3]] for s in _STEPS]))
    return f'''<figure class="drawing sim" id="otr-sim">{kit.DEFS}
<div style="display:flex;flex-wrap:wrap;align-items:center"><button id="otr-play" {btn}>Play</button><button id="otr-step" {btn}>Step</button><button id="otr-reset" {btn}>Reset</button>
<svg viewBox="0 0 600 14" style="flex:1;min-width:180px;height:14px;margin:0 0 8px 6px" aria-hidden="true"><rect class="hz" x="2" y="2" width="560" height="10" rx="5"/><rect id="otr-bar" class="pf pf-bxs" x="2" y="2" width="0" height="10" rx="5"/></svg></div>
<svg viewBox="0 0 1000 560" role="img" aria-label="One row, order 1042, travels through a Spark job: the driver plans, a map task on executor 1 reads, filters and writes the row into shuffle pile 17 on local disk, the row waits for all map tasks, reduce task 17 on executor 2 fetches the pile over the network, sorts it, and writes a Parquet file. A job clock runs from 0 to 40 minutes.">{d}</svg>
<p id="otr-say" style="font:15px/1.5 var(--sans);color:var(--ink);min-height:4.6em;margin:8px 0 0"></p>
<figcaption>Simulation, not a measurement: one made-up 40-minute job, with illustrative times on the clock. Watch how little of the clock is the row being worked on, and how much is the row waiting.</figcaption></figure>
<script>{js}</script>'''


def drawing_otr_plan():
    b, a, t = kit.box, kit.arrow, kit.text
    d = '<rect class="hz" x="20" y="40" width="270" height="230" rx="10"/>' + t(40, 72, "PRIYA'S CODE", "lbl")
    d += '<rect class="zy" x="32" y="168" width="246" height="34" rx="6"/>'
    for i, line in enumerate(["read orders", "keep city = Pune", "group by customer", "write the totals"]):
        d += t(48, 118 + i * 42, f"{i + 1}.  {line}", "tx")
    d += b(345, 40, 270, 230, "Stage 1: map", ["read and filter,", "then write 200 piles", "to local disk"], "bx")
    d += '<line class="lnd" x1="650" y1="30" x2="650" y2="285"/>' + t(650, 22, "the shuffle", "bd", "middle")
    d += a(617, 155, 683, 155)
    d += b(685, 40, 295, 230, "Stage 2: reduce", ["each task fetches its pile", "from every map task,", "adds up, writes"], "solid")
    d += t(500, 312, "line 3 is the only line that makes rows change tasks, so the plan is cut there", "sm", "middle")
    return figure(1000, 325, d, "Priya's four lines of code: read orders, keep city Pune, group by customer, write the totals. Line 3 is highlighted. Stage 1 (map) reads, filters and writes 200 piles to local disk; a dashed line marked 'the shuffle'; Stage 2 (reduce) fetches each pile from every map task, adds up and writes.",
                  "Narrow steps stay in stage 1. The group-by needs every order of a customer in one place, so the driver cuts the plan into two stages at the shuffle.")


def drawing_otr_four_places():
    b, t = kit.box, kit.text
    d = t(500, 22, "four places the minutes hide", "sm", "middle")
    # 1. shuffle: two machines and parcels crossing between them
    d += ('<rect class="hz" x="30" y="55" width="62" height="70" rx="6"/><rect class="hz" x="160" y="55" width="62" height="70" rx="6"/>'
          '<path class="lnd" d="M95,90 L156,90" marker-end="url(#ar)"/>'
          + "".join(f'<rect class="bxs" x="{104 + j * 16}" y="68" width="11" height="11" rx="2"/>' for j in range(3)))
    d += b(15, 150, 220, 100, "The shuffle", ["rows written, sent,", "read back"], "bx")
    # 2. skew: task bars, one very long
    for j, w in enumerate([40, 52, 35, 200, 46]):
        d += f'<rect class="{"bxs" if w > 100 else "hz"}" x="265" y="{52 + j * 15}" width="{w}" height="10" rx="3"/>'
    d += b(255, 150, 220, 100, "Skew", ["one task gets far", "more rows than the rest"], "bxs")
    # 3. small files: a pile of tiny pages
    for j in range(14):
        x, y = 520 + (j % 7) * 24, 62 + (j // 7) * 30 + (j % 3) * 4
        d += f'<rect class="hz" x="{x}" y="{y}" width="17" height="21" rx="2"/>'
    d += b(495, 150, 220, 100, "Small files", ["thousands of tiny", "files to open and list"], "bx")
    # 4. driver work: a stick person holding a big stack, idle executors behind
    d += ('<circle class="hz" cx="800" cy="62" r="11"/><line class="lnc" x1="800" y1="73" x2="800" y2="106"/>'
          '<line class="lnc" x1="800" y1="106" x2="790" y2="128"/><line class="lnc" x1="800" y1="106" x2="812" y2="128"/>'
          '<line class="lnc" x1="800" y1="85" x2="822" y2="80"/><line class="lnc" x1="800" y1="85" x2="778" y2="80"/>'
          + "".join(f'<rect class="bxs" x="770" y="{76 - j * 9}" width="60" height="8" rx="2"/>' for j in range(1, 3))
          + "".join(f'<rect class="hz" x="{860 + j * 28}" y="98" width="20" height="26" rx="3"/>' for j in range(3)))
    d += t(902, 90, "idle", "sm", "middle")
    d += b(745, 150, 235, 100, "Work on the driver", ["one machine does it,", "the rest wait"], "bx")
    return figure(1000, 265, d, "Four small pictures. Two machines passing parcels: the shuffle. Five task bars with one very long: skew. A pile of tiny pages: small files. A stick person carrying a stack while three executors sit idle: work on the driver.",
                  "When a Spark job is slow, the time is almost always in one of these four places, and adding machines fixes none of them well.")


DRAWINGS = {"otr-sim": drawing_otr_sim, "otr-plan": drawing_otr_plan, "otr-four-places": drawing_otr_four_places}
