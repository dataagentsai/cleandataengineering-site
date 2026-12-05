"""Drawings for 'Batch vs micro-batch vs streaming: the same orders, three clocks'.
kit, figure, E and ROOT are injected by build.py."""

# strip geometry shared by the Python (static) and JavaScript (moving) parts of the simulation
_SX, _SW = 215, 540          # strip from x=215 to x=755 covers 24 hours
_LANES = [("Nightly batch", ["once a day,", "at 1 a.m."], 95),
          ("Micro-batch", ["every 15 minutes"], 215),
          ("Streaming", ["always on"], 335)]


def drawing_bms_sim():
    b, t = kit.box, kit.text
    d = t(20, 34, "time of day", "sm") + '<text id="bms-clock" class="tt" style="font-size:30px" x="20" y="66">00:00</text>'
    for h in range(0, 25, 3):
        x = _SX + _SW * h / 24
        d += f'<line class="ln" x1="{x}" y1="74" x2="{x}" y2="82"/>' + t(x, 68, f"{h:02d}:00", "sm", "middle")
    d += t(870, 62, "the dashboard", "lbl", "middle")
    for name, sub, y in _LANES:
        d += b(10, y, 190, 100, name, sub, "bx")
        d += f'<rect class="hz" x="{_SX}" y="{y}" width="{_SW}" height="100" rx="8"/>'
        d += f'<line class="lnd" x1="{_SX}" y1="{y + 78}" x2="{_SX + _SW}" y2="{y + 78}"/>'
        d += f'<rect class="hz" x="775" y="{y}" width="215" height="100" rx="12"/>'
        d += t(790, y + 24, "newest data is", "sm") + f'<text class="bd" id="bms-age{y}" x="790" y="{y + 47}">-</text>'
        d += t(790, y + 72, "compute so far", "sm") + f'<text class="bd" id="bms-cost{y}" x="790" y="{y + 93}">-</text>'
    d += '<g id="bms-runs"></g><g id="bms-dots"></g>'
    d += '<line id="bms-now" class="lnc" x1="215" y1="86" x2="215" y2="440"/>'
    # legend
    d += '<circle class="hz" cx="225" cy="470" r="5"/>' + t(237, 476, "order waiting", "sm")
    d += '<circle class="hk" cx="375" cy="470" r="5"/>' + t(387, 476, "order on the dashboard", "sm")
    d += '<rect class="pf pf-bxs" x="580" y="463" width="26" height="14"/><rect class="ln" x="580" y="463" width="26" height="14"/>' + t(614, 476, "compute running", "sm")
    btn = ('style="font:14px var(--sans);border:1.5px solid var(--ink);background:#fff;color:var(--ink);'
           'padding:4px 16px;border-radius:var(--wob);cursor:pointer;margin:0 8px 8px 0"')
    return f'''<figure class="drawing sim" id="bms-sim">{kit.DEFS}
<div style="display:flex;flex-wrap:wrap;align-items:center"><button id="bms-play" {btn}>Pause</button><button id="bms-step" {btn}>Step 15 minutes</button><button id="bms-reset" {btn}>Reset</button></div>
<svg viewBox="0 0 1000 490" role="img" aria-label="Three lanes over one day of orders: a nightly batch at 1 a.m., a micro-batch every 15 minutes, and an always-on stream. Each lane shows orders waiting or on the dashboard, when compute runs, how old the newest data on the dashboard is, and compute minutes used so far.">{d}</svg>
<figcaption>Simulation, not a measurement: one made-up day of orders, with illustrative run times (the nightly job takes 20 minutes, each micro-batch 4 minutes including start-up, the stream never stops). Watch the two counters on the right move in opposite directions.</figcaption></figure>
<script>(function(){{
var SX={_SX},SW={_SW},LY=[95,215,335],NS="http://www.w3.org/2000/svg";
function $(id){{return document.getElementById(id);}}
function el(tag,a){{var e=document.createElementNS(NS,tag);for(var k in a)e.setAttribute(k,a[k]);return e;}}
function px(m){{return SX+SW*Math.max(0,Math.min(1440,m))/1440;}}
// one made-up day of orders: quiet at night, busy at lunch and in the evening
var seed=7;function rnd(){{seed=(seed*16807)%2147483647;return seed/2147483647;}}
var busy=[1,0,0,0,0,1,2,3,4,5,6,8,9,8,6,5,5,6,8,9,9,7,4,2],orders=[];
for(var m=0;m<1440;m++){{if(rnd()<busy[Math.floor(m/60)]/60)orders.push({{t:m,j:rnd()}});}}
// each lane: list of runs [start, end, data cut-off] in minutes of the day
var lanes=[{{runs:[[60,80,0]],before:-1440}},{{runs:[],before:-15}},{{runs:[[0,1440,null]],before:0}}];
for(var k=0;k<96;k++)lanes[1].runs.push([k*15,k*15+4,k*15]);
var runG=$("bms-runs"),dotG=$("bms-dots");
lanes.forEach(function(L,i){{var y=LY[i];L.rects=L.runs.map(function(r){{
  var e=el("rect",{{"class":"pf pf-bxs",x:px(r[0]),y:y+82,width:0,height:14}});runG.appendChild(e);return e;}});
  L.dots=orders.map(function(o){{var e=el("circle",{{cx:px(o.t),cy:y+10+o.j*60,r:4.5,"class":"hz",display:"none"}});dotG.appendChild(e);return e;}});
}});
function fmtAge(a){{if(a<1)return"seconds old";var h=Math.floor(a/60),m=Math.round(a%60);
  return(h?h+" h ":"")+m+" min old";}}
var now=0,timer=null;
function draw(){{
  var hh=Math.floor(now/60),mm=Math.floor(now%60);
  $("bms-clock").textContent=(hh<10?"0":"")+hh+":"+(mm<10?"0":"")+mm;
  $("bms-now").setAttribute("x1",px(now));$("bms-now").setAttribute("x2",px(now));
  lanes.forEach(function(L,i){{
    var used=0,cut=L.before;
    L.runs.forEach(function(r,j){{var on=Math.max(0,Math.min(now,r[1])-r[0]);used+=on;
      L.rects[j].setAttribute("width",SW*on/1440);
      if(r[2]!==null&&now>=r[1])cut=r[2];}});
    if(i===2)cut=now-0.2;
    L.dots.forEach(function(e,j){{var o=orders[j];e.setAttribute("display",o.t<=now?"inline":"none");
      e.setAttribute("class",o.t<=cut?"hk":"hz");}});
    $("bms-age"+LY[i]).textContent=fmtAge(now-cut);
    $("bms-cost"+LY[i]).textContent=Math.round(used)+" min";
  }});
}}
function tick(){{now=Math.min(1440,now+6);draw();if(now>=1440)stop();}}
function play(){{if(now>=1440)now=0;if(!timer)timer=setInterval(tick,100);$("bms-play").textContent="Pause";}}
function stop(){{clearInterval(timer);timer=null;$("bms-play").textContent="Play";}}
$("bms-play").onclick=function(){{timer?stop():play();}};
$("bms-step").onclick=function(){{stop();now=Math.min(1440,now+15);draw();}};
$("bms-reset").onclick=function(){{stop();now=0;draw();}};
draw();
var fig=$("bms-sim");
if("IntersectionObserver" in window){{var io=new IntersectionObserver(function(es){{
  if(es[0].isIntersecting){{io.disconnect();play();}}}});io.observe(fig);}}else play();
}})();</script>'''


def drawing_bms_vehicles():
    b, t = kit.box, kit.text
    d = t(500, 22, "three ways to carry the same parcels from the shop to the warehouse", "sm", "middle")
    # a lorry: one big trip a night
    d += ('<rect class="hz" x="60" y="70" width="150" height="80" rx="6"/><path class="hz" d="M210,95 L255,95 L275,120 L275,150 L210,150 Z"/>'
          '<circle class="hz" cx="95" cy="155" r="14"/><circle class="hz" cx="240" cy="155" r="14"/>'
          + "".join(f'<rect class="bxs" x="{72 + j * 34}" y="84" width="26" height="22" rx="2"/>' for j in range(4))
          + "".join(f'<rect class="bxs" x="{72 + j * 34}" y="112" width="26" height="22" rx="2"/>' for j in range(4)))
    d += b(40, 190, 260, 80, "Nightly batch", ["one big trip, once a day", "cheap, but a day late"], "bx")
    # a bus: small trips on a timetable
    d += ('<rect class="hz" x="390" y="78" width="210" height="72" rx="14"/>'
          + "".join(f'<rect class="pf pf-bx" x="{402 + j * 48}" y="90" width="36" height="26" rx="3"/><rect class="ln" x="{402 + j * 48}" y="90" width="36" height="26" rx="3"/>' for j in range(4))
          + '<circle class="hz" cx="430" cy="155" r="13"/><circle class="hz" cx="560" cy="155" r="13"/>'
          + '<circle class="hz" cx="640" cy="80" r="18"/><line class="ln" x1="640" y1="80" x2="640" y2="68"/><line class="ln" x1="640" y1="80" x2="650" y2="84"/>')
    d += b(370, 190, 260, 80, "Micro-batch", ["a bus every 15 minutes", "fresh enough, still a timetable"], "bxs")
    # a conveyor belt: always moving
    d += ('<rect class="hz" x="720" y="125" width="240" height="26" rx="13"/><circle class="hz" cx="733" cy="138" r="9"/><circle class="hz" cx="947" cy="138" r="9"/>'
          + "".join(f'<rect class="bxs" x="{752 + j * 50}" y="101" width="24" height="22" rx="2"/>' for j in range(4))
          + '<path class="ln" d="M770,170 L930,170" marker-end="url(#ar)"/>')
    d += b(700, 190, 280, 80, "Streaming", ["a belt that never stops", "seconds fresh, always paid for"], "solid")
    return figure(1000, 285, d, "Three ways to move parcels: a lorry that makes one big trip a night (batch), a bus every 15 minutes (micro-batch), and a conveyor belt that never stops (streaming).",
                  "The same parcels, three ways to carry them. The parcels don't change; only the clock does.")


def drawing_bms_same_logic():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(180, 20, 165, 66, "Once a day", "a scheduled job", "bxm")
    d += b(418, 20, 165, 66, "Every 15 min", "a shorter schedule", "bxm")
    d += b(656, 20, 165, 66, "Always on", "a running stream", "bxs")
    for x1, x2 in ((262, 380), (500, 420), (738, 470)):
        d += f'<line class="lnd" x1="{x1}" y1="88" x2="{x2}" y2="168"/>'
    d += b(20, 195, 180, 90, "Orders", ["landing as they", "happen"], "bxm")
    d += a(202, 240, 288, 240)
    d += b(290, 170, 260, 140, "Your transformation", ["clean, dedupe, join,", "add up revenue"], "solid")
    d += a(552, 240, 638, 240)
    d += b(640, 195, 170, 90, "Gold table", "the dashboard reads", "bx")
    d += t(500, 345, "the clock is a setting on the job; the logic in the middle stays the same", "sm", "middle")
    return figure(1000, 360, d, "Three clocks at the top, once a day, every 15 minutes and always on, all point at the same transformation. Orders flow through that one transformation into a gold table.",
                  "Write the transformation once. Choosing the clock is a separate, later decision.")


def drawing_bms_stream_extras():
    b, t = kit.box, kit.text
    d = t(500, 22, "what a stream adds on top of the logic you already have", "sm", "middle")
    items = [("A bookmark", ["a checkpoint: what", "has been read"], "bx"),
             ("Late orders", ["how long to wait", "for stragglers"], "bxs"),
             ("Running totals", ["kept in memory", "between events"], "bx"),
             ("Someone on call", ["it breaks at night", "too"], "bxs")]
    for i, (n, s, k) in enumerate(items):
        x = 15 + i * 245
        d += b(x, 45, 225, 100, n, s, k)
    # a small pager next to the last box
    d += '<rect class="hz" x="905" y="160" width="46" height="62" rx="8"/><rect class="pf pf-bx" x="912" y="168" width="32" height="20" rx="3"/><line class="ln" x1="915" y1="200" x2="941" y2="200"/><line class="ln" x1="915" y1="210" x2="935" y2="210"/>'
    d += t(890, 200, "beep, 3 a.m.", "sm", "end")
    d += t(400, 200, "batch gets each of these almost for free: it reads a closed day, once", "sm", "middle")
    return figure(1000, 235, d, "Four boxes: a bookmark (checkpoint), late orders, running totals kept in memory, and someone on call. A small pager beeps at 3 a.m.",
                  "Streaming is not only a faster clock. It brings four new jobs with it.")


DRAWINGS = {"bms-sim": drawing_bms_sim, "bms-vehicles": drawing_bms_vehicles,
            "bms-same-logic": drawing_bms_same_logic, "bms-stream-extras": drawing_bms_stream_extras}
