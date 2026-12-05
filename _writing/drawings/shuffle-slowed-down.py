"""Drawings for 'The shuffle, slowed down: watch 1 GB cross the network'.
kit, figure, E and ROOT are injected by build.py."""

_FILLS = ["pf pf-bx", "pf pf-bxs", "pf pf-solid", "zg"]   # one colour per reducer
_MY = [70, 165, 260, 355]                                  # top of each map row / reducer row

_JS = r"""(function(){
var NS="http://www.w3.org/2000/svg",MY=[70,165,260,355],FILL=["pf pf-bx","pf pf-bxs","pf pf-solid","zg"];
var END=[38,44,40,54],GO=58,DUR=14,GAP=8,TOT=1.02,T=0,timer=null;
var SIZE=[[.9,1,.85,.95],[1,.9,.95,.85],[.95,.85,1,.9],[.85,.95,.9,1]];
function $(id){return document.getElementById(id);}
function el(t,a){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);return e;}
var blk=[],tok=[],g=$("shf-moving");
for(var i=0;i<4;i++){blk.push([]);tok.push([]);for(var j=0;j<4;j++){
  blk[i].push($("shf-b"+i+j));
  var r=el("rect",{"class":FILL[j],width:26,height:18,rx:3,display:"none"});var o=el("rect",{"class":"ln",width:26,height:18,rx:3,display:"none"});
  g.appendChild(r);g.appendChild(o);tok[i].push([r,o]);}}
function ease(f){return f<.5?2*f*f:1-Math.pow(-2*f+2,2)/2;}
function draw(){
  var wrote=0,all=0,got=[0,0,0,0],moved=0;
  for(var i=0;i<4;i++){var f=Math.min(1,T/END[i]);
    $("shf-st"+i).textContent=f<1?"writing blocks...":"done";
    for(var j=0;j<4;j++){var h=48*SIZE[i][j]*f;blk[i][j].setAttribute("y",MY[i]+64-h);blk[i][j].setAttribute("height",h);
      wrote+=SIZE[i][j]*f;all+=SIZE[i][j];
      var s=GO+i*GAP,p=Math.max(0,Math.min(1,(T-s)/DUR)),x0=239+j*52,y0=MY[i]+30,x1=812,y1=MY[j]+30+i*0;
      var e=ease(p),x=x0+(x1-x0)*e,y=y0+(y1-y0)*e;
      tok[i][j].forEach(function(r){r.setAttribute("x",x-13);r.setAttribute("y",y-9);r.setAttribute("display",p>0&&p<1?"inline":"none");});
      if(p>=1)got[j]++;moved+=SIZE[i][j]*p;}}
  for(var j=0;j<4;j++)$("shf-got"+j).textContent="fetched "+got[j]+" of 4 blocks";
  $("shf-wbar").setAttribute("width",520*wrote/all);$("shf-rbar").setAttribute("width",520*moved/all);
  $("shf-wnum").textContent=(TOT*wrote/all).toFixed(2)+" GB";$("shf-rnum").textContent=(TOT*moved/all).toFixed(2)+" GB";
  var say=T<END[3]?(T<END[0]?"Map stage. Each map task reads its slice of the rows and puts every row into one block per reducer, chosen by a hash of the customer number. The blocks go to the map task's own local disk.":"Map stage. Three map tasks are done, but map task 4 had more to do. Nothing can be fetched yet.")
    :T<GO?"Stage boundary. The reduce stage starts only when the last map task has finished. Every block is now on disk.":
    T<GO+3*GAP+DUR?"Reduce stage. Each reducer fetches its own block from every map task: 4 maps times 4 reducers is 16 fetches. In our real run it was 16 times 200, which is 3,200.":
    "Done. Every byte was written to disk once, then read once by the reducer that owns it.";
  $("shf-say").textContent=say;}
function tick(){T=Math.min(100,T+0.5);draw();if(T>=100)stop();}
function play(){if(T>=100)T=0;if(!timer)timer=setInterval(tick,60);$("shf-play").textContent="Pause";}
function stop(){clearInterval(timer);timer=null;$("shf-play").textContent="Play";}
$("shf-play").onclick=function(){timer?stop():play();};
$("shf-step").onclick=function(){stop();var marks=[0,20,38,44,54,58,66,74,82,100];
  for(var k=0;k<marks.length;k++)if(marks[k]>T){T=marks[k];break;}if(T>=100&&marks[marks.length-1]<=T)T=100;draw();};
$("shf-reset").onclick=function(){stop();T=0;draw();};
draw();
if("IntersectionObserver" in window){var io=new IntersectionObserver(function(es){
  if(es[0].isIntersecting){io.disconnect();play();}});io.observe($("shf-sim"));}else play();
})();"""


def drawing_shf_sim():
    b, t = kit.box, kit.text
    d = t(115, 40, "MAP TASKS", "lbl", "middle") + t(335, 40, "ONE BLOCK PER REDUCER, ON DISK", "lbl", "middle")
    d += t(890, 40, "REDUCE TASKS", "lbl", "middle")
    for i, y in enumerate(_MY):
        d += (f'<rect class="pf pf-bx" x="34" y="{y + 4}" width="168" height="73" rx="12"/><rect class="bx" x="30" y="{y}" width="170" height="75" rx="12"/>'
              + t(115, y + 31, f"Map task {i + 1}", "tt", "middle") + f'<text id="shf-st{i}" class="sm" x="115" y="{y + 55}" text-anchor="middle"></text>')
        d += f'<rect class="hz" x="215" y="{y + 6}" width="225" height="66" rx="8"/>'
        for j in range(4):
            d += f'<rect id="shf-b{i}{j}" class="{_FILLS[j]}" x="{219 + j * 52}" y="{y + 64}" width="40" height="0"/>'
        d += f'<line class="ln" x1="219" y1="{y + 64}" x2="427" y2="{y + 64}"/>'
    for j, y in enumerate(_MY):
        d += (f'<rect class="{_FILLS[j]}" x="804" y="{y + 4}" width="178" height="73" rx="12"/><rect class="hz" x="800" y="{y}" width="180" height="75" rx="12" style="fill:none"/>'
              + t(890, y + 31, f"Reduce task {j + 1}", "tt", "middle") + f'<text id="shf-got{j}" class="sm" x="890" y="{y + 55}" text-anchor="middle"></text>')
    d += '<line class="lnd" x1="620" y1="60" x2="620" y2="440"/>' + t(620, 458, "stage boundary", "sm", "middle")
    d += '<g id="shf-moving"></g>'
    # the two byte counters, scaled to the measured run
    for k, (lab, bid, nid, y) in enumerate([("written to local disk", "shf-wbar", "shf-wnum", 478), ("fetched by reducers", "shf-rbar", "shf-rnum", 512)]):
        d += t(20, y + 15, lab, "sm") + f'<rect class="hz" x="200" y="{y}" width="520" height="20" rx="8"/>'
        d += f'<rect id="{bid}" class="pf pf-bxs" x="200" y="{y}" width="0" height="20" rx="8"/>'
        d += f'<text id="{nid}" class="bd" x="735" y="{y + 16}">0.00 GB</text>'
    btn = ('style="font:14px var(--sans);border:1.5px solid var(--ink);background:#fff;color:var(--ink);'
           'padding:4px 16px;border-radius:var(--wob);cursor:pointer;margin:0 8px 8px 0"')
    return f'''<figure class="drawing sim" id="shf-sim">{kit.DEFS}
<div style="display:flex;flex-wrap:wrap;align-items:center"><button id="shf-play" {btn}>Play</button><button id="shf-step" {btn}>Step</button><button id="shf-reset" {btn}>Reset</button></div>
<svg viewBox="0 0 1000 545" role="img" aria-label="A slow-motion shuffle. Four map tasks each write four coloured blocks to their own disk, one block per reducer. After the slowest map task finishes, each of four reduce tasks fetches its colour of block from every map task. Two bars count gigabytes written to local disk and fetched by reducers, up to 1.02 GB.">{d}</svg>
<p id="shf-say" style="font:15px/1.5 var(--sans);color:var(--ink);min-height:4.6em;margin:8px 0 0"></p>
<figcaption>Simulation, not a measurement: 4 map tasks and 4 reducers stand in for the 16 and 200 of our real run, and the two byte counters are scaled to the 1.02 GB that run actually shuffled.</figcaption></figure>
<script>{_JS}</script>'''


def drawing_shf_post_office():
    b, t = kit.box, kit.text
    d = t(500, 22, "every sorting office fills one bag per city; then every city's van visits every office", "sm", "middle")
    for i in range(3):
        y = 50 + i * 95
        d += b(30, y, 200, 75, f"Sorting office {i + 1}", "a map task", "bx")
        for j in range(3):
            x = 270 + j * 55
            d += (f'<path class="hz" d="M{x},{y + 70} L{x + 4},{y + 22} Q{x + 20},{y + 12} {x + 36},{y + 22} L{x + 40},{y + 70} Z"/>'
                  + t(x + 20, y + 54, ["P", "C", "J"][j], "bd", "middle"))
    for j, city in enumerate(["Pune van", "Chennai van", "Jaipur van"]):
        y = 50 + j * 95
        d += b(720, y, 250, 75, city, "a reduce task", "bxs")
    for i in range(3):
        for j in range(3):
            d += f'<line class="lnd" x1="440" y1="{50 + i * 95 + 26 + j * 12}" x2="716" y2="{50 + j * 95 + 38}"/>'
    d += t(500, 345, "3 offices times 3 vans is 9 trips; 16 map tasks times 200 reducers is 3,200", "sm", "middle")
    return figure(1000, 360, d, "Three sorting offices each fill three bags marked P, C and J. Dashed lines run from every bag to the van for its city: the Pune van, the Chennai van and the Jaipur van, so every van visits every office.",
                  "A shuffle is a postal sort. The map side bags every letter by city; the reduce side is a van per city that must collect from every office.")


def drawing_shf_laptop_cluster():
    b, a, t = kit.box, kit.arrow, kit.text
    # left: one laptop, everything on it
    d = '<rect class="bxm" x="20" y="40" width="440" height="275" rx="14"/>' + t(40, 68, "OUR RUN: ONE LAPTOP", "lbl")
    d += b(45, 90, 170, 70, "Map tasks", "4 cores", "bx") + b(265, 90, 170, 70, "Reduce tasks", "same 4 cores", "bx")
    d += ('<path class="hz" d="M180,198 L180,248 Q240,264 300,248 L300,198"/><ellipse class="hz" cx="240" cy="198" rx="60" ry="12"/>')
    d += t(240, 238, "one disk", "sm", "middle")
    d += a(130, 162, 185, 200) + a(300, 200, 350, 162)
    d += t(240, 300, "the \"network\" is local disk and memory", "sm", "middle")
    # right: a cluster, blocks cross cables
    d += '<rect class="bxm" x="540" y="40" width="440" height="275" rx="14"/>' + t(560, 68, "A CLUSTER", "lbl")
    for k, (x, y) in enumerate([(565, 90), (565, 195), (800, 90), (800, 195)]):
        d += b(x, y, 155, 75, f"Machine {k + 1}", "maps and reduces", "bx")
    for (x1, y1, x2, y2) in [(722, 127, 798, 127), (722, 232, 798, 232), (722, 150, 798, 210), (722, 210, 798, 150)]:
        d += f'<line class="lnc" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
    d += t(760, 300, "most blocks live on another machine", "sm", "middle")
    return figure(1000, 330, d, "Left: our run on one laptop, where map and reduce tasks share 4 cores and one disk, so the network is local disk and memory. Right: a cluster of four machines joined by thick cables, where most blocks a reducer needs live on another machine.",
                  "Same shuffle, two places. On a laptop nothing crosses a cable. On a cluster almost every block does.")


def drawing_shf_shrink():
    b, t = kit.box, kit.text
    d = t(500, 22, "you rarely remove a shuffle; you make it carry less", "sm", "middle")
    items = [("Filter first", ["drop rows before", "the group or join"], "bx"),
             ("Fewer columns", ["select only what", "the next step needs"], "bx"),
             ("Add up early", ["partial sums on the", "map side, then shuffle"], "bxs"),
             ("Broadcast", ["send a small table", "to every task instead"], "solid")]
    for i, (n, s, k) in enumerate(items):
        x = 15 + i * 245
        d += b(x, 45, 225, 100, n, s, k)
    # a suitcase getting lighter
    for i, w in enumerate([120, 92, 66, 40]):
        x = 15 + i * 245 + 112
        d += (f'<rect class="hz" x="{x - w / 2}" y="{200 - w * 0.35}" width="{w}" height="{w * 0.55}" rx="6"/>'
              f'<path class="ln" d="M{x - 10},{200 - w * 0.35} L{x - 10},{192 - w * 0.35} L{x + 10},{192 - w * 0.35} L{x + 10},{200 - w * 0.35}"/>')
    d += t(500, 250, "a lighter bag crosses the network faster", "sm", "middle")
    return figure(1000, 262, d, "Four ways to shrink a shuffle: filter first, fewer columns, add up early on the map side, and broadcast a small table instead. Below each, a suitcase that gets smaller.",
                  "Four ways to make the shuffle carry less. The first two cost one line of code each.")


DRAWINGS = {"shf-sim": drawing_shf_sim, "shf-post-office": drawing_shf_post_office,
            "shf-laptop-cluster": drawing_shf_laptop_cluster, "shf-shrink": drawing_shf_shrink}
