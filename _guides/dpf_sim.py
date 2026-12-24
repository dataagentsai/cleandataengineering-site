"""Executive simulation at /data-platform-factory/simulation/: a week in the life of a simulated clothing retailer's data platform.

    python3 _guides/dpf_sim.py        (dpf.py imports this and writes the page)

The four scheduled incidents (days 3 to 6) are the four planted in the shop-orders slice of the catalog (duplicate delivery, deleted orders,
an old status change after a newer one, a renamed column). The extras (late file, replayed stream) come from the tyre world. The model is
ILLUSTRATIVE: numbers are made up, the concern-to-incident mapping is simplified, and the page says so. Concern levels come from dpf.LEVELS.
"""
import json

PLAIN = {
    "X1": ("One list says what to load and how", "Reads today's plan from one place"), "X2": ("Runs things in the right order", "Starts the run once the files have landed"),
    "X3": ("Checks each feed matches its promise", "Checks every file's columns against its contract"), "X4": ("Sets bad rows aside", "Tests rows against the rules; quarantines the bad ones"),
    "X5": ("Notices when data looks different", "Compares today's shape with the usual"), "X6": ("Counts and totals agree end to end", "Source total equals warehouse total"),
    "X7": ("Where each number came from", "Records the path of every table"), "X8": ("One run can be followed end to end", "Stamps one run id on everything"),
    "X9": ("Is the data as new as promised?", "Checks every file arrived on time"), "X10": ("Who spent what", "Tags every job with its owner"),
    "X11": ("Who may see what", "Applies the access rules"), "X12": ("Personal data protected", "Masks customer details when files land"),
    "X13": ("One definition per metric", "Serves 'sales' from its single definition"), "X14": ("A record of every run", "Writes what ran, when, with which settings"),
    "X15": ("A rerun never doubles a number", "Gives each delivery a batch key"), "X16": ("Changes tested before release", "Releases only what passed the checks"),
    "X17": ("Every rule has a test", "Runs the checks that guard each rule"), "X18": ("Retries and recovery", "Retries a failed step safely"),
    "X19": ("Right size, fast enough", "Keeps files tidy and compute sized"), "X20": ("Proposes a fix when something breaks", "Would draft a fix for a person to approve"),
    "X21": ("An assistant drafts the descriptions", "Would draft manifests and rules for the gate to judge"), "X22": ("Rehearses the failures before go-live", "This whole week is the rehearsal"),
}
GROUPS = [("Run it", ["X1", "X2", "X15", "X16", "X17", "X18"]), ("Trust it", ["X3", "X4", "X5", "X6"]), ("See it", ["X7", "X8", "X9", "X10", "X19"]),
          ("Guard it", ["X11", "X12", "X13", "X14"]), ("Let it help itself", ["X20", "X21", "X22"])]
CHIP = {"DB": "Proven on Databricks", "Laptop": "Built, tested locally", "Offline": "Tested offline only", "Partial": "Partly built", "None": "Not built: designed only"}


def data(levels, deck=None):
    """68 deck concerns; each inherits behaviour from the cross-cutting concerns (X ids) it serves."""
    import pathlib
    deck = deck or json.load(open(pathlib.Path(__file__).parent / "dpf_deck68.json"))
    lv = {c: (n, l) for c, n, l in levels}
    rank = {"None": 0, "Partial": 1, "Offline": 1, "Laptop": 2, "DB": 3}
    LEAD = {"X": "The platform provides it", "Y": "Our reusable library", "Z": "Every project still does it"}
    out = []
    for c in deck:
        xs = c["concerns"]
        worst = min((lv[x][1] for x in xs), key=lambda l: rank[l])
        out.append({"id": c["deck"], "name": c["name"], "group": c["group"], "xs": xs, "lead": c["lead"], "line": LEAD[c["lead"]],
                    "normal": PLAIN[xs[0]][1], "level": worst, "chip": CHIP[worst]})
    return json.dumps(out)


HTML = r'''
<style>
.sim{margin:14px 0}.sim *{box-sizing:border-box}
.sim .bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;border:var(--line);border-radius:var(--wob);padding:10px 14px;background:#fff}
.sim button,.sim select{font:inherit;border:1.5px solid var(--ink);background:#fff;border-radius:999px;padding:4px 14px;cursor:pointer}
.sim button.pri{background:var(--butter-wash);font-weight:700}.sim button:disabled{opacity:.4;cursor:default}
.sim .sw{display:inline-flex;border:1.5px solid var(--ink);border-radius:999px;overflow:hidden}.sim .sw button{border:0;border-radius:0}.sim .sw button.on{background:var(--mint-wash);font-weight:700}.sim .sw button.on.off{background:#F8E1EC}
.sim .days{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px;margin:12px 0}.sim .day select{width:100%;max-width:100%;font-size:12px;padding:3px 6px;margin-top:4px}
.sim .day{border:1.5px solid var(--ink);border-radius:12px;padding:8px;background:#fff;font-size:13px;min-height:84px}.sim .day.cur{background:var(--butter-wash);outline:2px solid var(--ink)}.sim .day.done{background:var(--peri-wash)}
.sim .day b{display:block;font-family:'Patrick Hand',cursive;font-size:19px;font-weight:400}.sim .day .inc{color:#8a3b5c;font-weight:700}
.sim .cols{display:grid;grid-template-columns:1.25fr 1fr;gap:14px}@media(max-width:900px){.sim .cols{grid-template-columns:1fr}}
.sim .card{border:var(--line);border-radius:var(--wob);padding:12px 16px;background:#fff}.sim .card h3{font-family:'Patrick Hand',cursive;font-weight:400;font-size:22px;margin:0 0 6px}
.sim .pipe{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin:6px 0}.sim .st{border:1.5px solid var(--ink);border-radius:10px;text-align:center;font-size:12px;padding:6px 2px;background:#F4F4F2;position:relative}
.sim .st.hit{background:#F8E1EC}.sim .st.ok{background:var(--mint-wash)}.sim .st.stop{background:#F3C9C9}.sim .st i{display:block;font-style:normal;font-size:16px;min-height:20px}
.sim .kpi{display:grid;grid-template-columns:1fr 1fr;gap:10px}.sim .kpi div{border:1.5px solid var(--ink);border-radius:12px;padding:8px 12px}.sim .kpi b{font-family:'Patrick Hand',cursive;font-weight:400;font-size:30px;display:block;line-height:1.1}
.sim .good{background:var(--mint-wash)}.sim .bad{background:#F8E1EC}.sim .warn{background:var(--butter-wash)}
.sim .log{max-height:230px;overflow:auto;font-size:13.5px}.sim .log p{margin:0 0 7px;padding-left:8px;border-left:4px solid #ccc}.sim .log p.a{border-color:#4aa36c}.sim .log p.s{border-color:#c0577f}.sim .log p.n{border-color:#aaa;color:#555}
.sim .story{border:1.5px dashed var(--ink);border-radius:12px;padding:10px 14px;background:var(--butter-wash);margin:12px 0;min-height:68px}
.sim .grp{font-weight:700;margin:14px 0 4px;font-size:14px;letter-spacing:.04em}
.sim .cg{display:grid;grid-template-columns:repeat(auto-fill,minmax(235px,1fr));gap:9px}
.sim .c{border:1.5px solid var(--ink);border-radius:12px;padding:8px 11px;background:#fff;font-size:13px;transition:background .25s}.sim .c b{font-size:14px}.sim .c .chip{display:inline-block;font-size:11px;border:1px solid var(--ink);border-radius:999px;padding:0 7px;margin-top:3px;background:#fff}
.sim .c.on{background:var(--mint-wash);outline:2px solid #2f7d4f}.sim .c.sup{background:var(--sky-wash)}.sim .c.nb{border-style:dashed;background:#fafafa;color:#555}.sim .c.nbhint{background:var(--butter-wash);color:#333}
.sim .c .today{display:block;margin-top:4px;font-weight:600}
.sim .sum{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px;margin:12px 0}.sim .sum div{border:var(--line);border-radius:var(--wob);padding:8px 12px;background:var(--mint-wash)}.sim .sum b{font-family:'Patrick Hand',cursive;font-weight:400;font-size:28px;display:block}
.sim .sum div.bad{background:#F8E1EC}.sim svg text{font-family:'DM Sans',sans-serif}
</style>
<div class="sim" id="sim">
<div class="bar"><span><b>Protection</b></span>
<span class="sw"><button id="pOff" class="off">Off: hand-built platform</button><button id="pOn" class="on">On: built in the factory</button></span>
<button id="step" class="pri">Next day ▶</button><button id="play">Play the week</button><button id="reset">Reset</button>
<span class="small" id="hint"></span></div>
<div class="days" id="days"></div>
<div class="story" id="story"></div>
<div class="cols">
<div><div class="card"><h3>The data's journey</h3><div class="pipe" id="pipe"></div><svg id="chart" viewBox="0 0 640 220" width="100%" role="img" aria-label="Daily sales: the true number and the number the dashboard showed"></svg>
<p class="small" id="legend">Outline = the true number. Fill = what the dashboard showed.</p></div></div>
<div><div class="card"><h3>The executive dashboard</h3><div class="kpi"><div id="k1"><span class="small">Sales today</span><b>-</b><span class="small"></span></div><div id="k2"><span class="small">Open orders</span><b>-</b><span class="small"></span></div></div>
<h3 style="margin-top:12px">What anyone was told</h3><div class="log" id="log"></div></div></div></div>
<div class="sum" id="sum"></div>
<h2 style="margin-top:26px">The 68 concerns, working</h2>
<p class="small">Green = doing the main work today. Blue = supporting. Dashed = designed, not built: shown so you can see where it would help. Each of the 68 takes its behaviour and its proof level from the cross-cutting concerns it serves, and shows the weakest. The line under each name says who leads it: the platform, our reusable library, or every project.</p>
<div id="grid"></div>
<p class="small" style="margin-top:16px"><b>This is an illustrative model, not the real platform running.</b> The company, the numbers and the pipeline are made up. The four incidents on days 3 to 6 are the ones planted in the shop-orders slice of the real simulated world; the late file and replayed stream come from the tyre world. Which concern catches which incident is simplified here. The real behaviour is proved by running the platform against an answer key: see <a href="/data-platform-factory/testing/">testing and DataTwin</a>.</p>
</div>
<script>
(function(){
var C=__CONCERNS__;
var TRUE_S=[118,124,131,127,135,140,122],TRUE_O=[24,26,25,27,25,28,26];
var SCHED={3:'dup',4:'del',5:'ooo',6:'ren'};
var EXTRA={};
var INC={
 dup:{name:'The same sales file arrives twice',stage:3,
  off:function(d){return {s:TRUE_S[d]*2,o:TRUE_O[d],why:'Both copies were loaded. Sales are counted twice.'};},
  on:{main:['X15'],sup:['X14','X8','X6','X7'],text:{X15:'Sees the same delivery key and refuses the second copy',X14:'Logs the refusal',X8:'Raises an alert with the run id',X6:'Totals still equal the source',X7:'Marks which file fed which table'},
   alert:'Refused the second copy of the sales file (same delivery as the first). Totals unchanged.',status:'ok'}},
 del:{name:'Three cancelled orders are deleted at the source',stage:3,
  off:function(d){return {s:TRUE_S[d]+4,o:TRUE_O[d]+3,why:'The deleted orders stay in the platform, so sales and open orders are too high.'};},
  on:{main:['X4','X6'],sup:['X14','X7','X8'],text:{X4:'Marks the three orders as deleted, not current',X6:'Notices source and warehouse counts differ until they are marked',X14:'Records what was deleted and when',X7:'Shows which orders changed',X8:'Alert names the three orders'},
   alert:'Three orders were deleted at the source. Marked deleted; not counted as current.',status:'ok'}},
 ooo:{name:'An old status change arrives after a newer one',stage:3,
  off:function(d){return {s:TRUE_S[d],o:TRUE_O[d]+2,why:'The old status overwrote the new one: two cancelled orders look open again.'};},
  on:{main:['X15','X4'],sup:['X14','X7'],text:{X15:'Orders changes by sequence, not by arrival time',X4:'Keeps one current row per order',X14:'Keeps the full history',X7:'Traces the late change'},
   alert:'A late status change arrived after a newer one. Kept the newest; history preserved.',status:'ok'}},
 ren:{name:'The source renames the column amount to order_amount',stage:1,
  off:function(d){return {s:0,o:TRUE_O[d],why:'The amount column came through empty, so sales show as zero with no warning.'};},
  on:{main:['X3'],sup:['X5','X8','X14','X17'],text:{X3:'Checks the contract before loading and stops the load',X5:'Would also notice amounts all empty',X8:'Alert names the missing column',X14:'Records the held load',X17:'A planted-fault test covers exactly this'},
   alert:'Held the load: the column amount is missing (source now sends order_amount). Nothing was published for today.',status:'held'}},
 late:{name:'A store file is late',stage:1,
  off:function(d){return {s:TRUE_S[d]-18,o:TRUE_O[d],why:'One store is missing, so sales look 18 lower than they are.'};},
  on:{main:['X9'],sup:['X14','X8','X6'],text:{X9:'Notices the file has not arrived and flags the day incomplete',X14:'Records the breach',X8:'Alert names the store',X6:'Shows the gap between source and warehouse'},
   alert:'Store file not received on time. Today is marked incomplete, not final.',status:'incomplete',delta:-18}},
 rep:{name:'A stream is replayed',stage:2,
  off:function(d){return {s:TRUE_S[d]+40,o:TRUE_O[d],why:'The replayed messages were counted again.'};},
  on:{main:['X15','X18'],sup:['X14','X8'],text:{X15:'Each message already seen is ignored',X18:'Recovers cleanly after the replay',X14:'Logs the replay',X8:'Alert with the run id'},
   alert:'A stream was replayed. Messages already processed were ignored.',status:'ok'}}
};
var STAGES=['Sources','Landing','Bronze','Silver','Gold','Semantic','Dashboard'];
var st={day:-1,protect:true,timer:null};
function $(i){return document.getElementById(i);}
function inc(d){return SCHED[d+1]||EXTRA[d]||null;}
function outcome(d,prot){var k=inc(d);var r={k:k,s:TRUE_S[d],o:TRUE_O[d],status:'ok',wrong:false,msg:''};
 if(!k)return r;var I=INC[k];
 if(!prot){var o=I.off(d);r.s=o.s;r.o=o.o;r.wrong=(o.s!==TRUE_S[d]||o.o!==TRUE_O[d]);r.msg=o.why;r.status='silent';}
 else{r.status=I.on.status;r.msg=I.on.alert;if(I.on.status==='held'){r.s=null;r.o=TRUE_O[d];}else if(I.on.status==='incomplete'){r.s=TRUE_S[d]+I.on.delta;}}
 return r;}
function dayCards(){var h='';for(var d=0;d<7;d++){var k=inc(d);var cls='day'+(d===st.day?' cur':(d<st.day?' done':''));
 var lab=k?'<span class="inc">'+INC[k].name+'</span>':'Normal day';
 var sel='';if(!SCHED[d+1]){sel='<select data-d="'+d+'" aria-label="Add a surprise to day '+(d+1)+'"><option value="">Add a surprise</option><option value="late"'+(EXTRA[d]==='late'?' selected':'')+'>A store file is late</option><option value="rep"'+(EXTRA[d]==='rep'?' selected':'')+'>A stream is replayed</option></select>';}
 h+='<div class="'+cls+'"><b>Day '+(d+1)+'</b>'+lab+'<br>'+sel+'</div>';}
 $('days').innerHTML=h;[].forEach.call($('days').querySelectorAll('select'),function(s){s.onchange=function(){var d=+s.dataset.d;if(s.value)EXTRA[d]=s.value;else delete EXTRA[d];render();};});}
function pipe(){var d=st.day,h='';var r=d>=0?outcome(d,st.protect):null;
 for(var i=0;i<7;i++){var cls='st',ic='';
  if(r&&r.k){var I=INC[r.k];
   if(!st.protect){if(i>=I.stage){cls+=' hit';ic='⚠';}else if(i===I.stage-1||i===0){ic='';} }
   else{if(i===I.stage){cls+=r.status==='held'?' stop':' ok';ic=r.status==='held'?'■':'🛡';}else if(i>I.stage&&r.status==='held'){ic='';cls+='';}else if(i>I.stage){cls+=' ok';ic='✓';} }
  }else if(r){cls+=' ok';ic='✓';}
  h+='<div class="'+cls+'"><i>'+ic+'</i>'+STAGES[i]+'</div>';}
 $('pipe').innerHTML=h;}
function chart(){var W=640,H=220,bw=56,g=36,x0=30,mx=290,s='';
 s+='<line x1="'+x0+'" y1="190" x2="630" y2="190" stroke="#1F1F1F"/>';
 for(var d=0;d<7;d++){var x=x0+d*(bw+g)/1.0*0.9+6;var t=TRUE_S[d]/mx*160;
  s+='<rect x="'+x+'" y="'+(190-t)+'" width="'+bw+'" height="'+t+'" fill="none" stroke="#1F1F1F" stroke-width="1.5" stroke-dasharray="4 3"/>';
  if(d<=st.day){var r=outcome(d,st.protect);
   if(r.status==='held'){s+='<text x="'+(x+bw/2)+'" y="170" text-anchor="middle" font-size="12" fill="#8a3b5c">held</text>';}
   else{var h=Math.max(r.s,0)/mx*160;var fill=r.wrong?'#E9A3BF':(r.status==='incomplete'?'#FFE19A':'#BFE3CC');
    s+='<rect x="'+x+'" y="'+(190-h)+'" width="'+bw+'" height="'+h+'" fill="'+fill+'" stroke="#1F1F1F" stroke-width="1.5"/>';
    s+='<text x="'+(x+bw/2)+'" y="'+(r.s<10?182:190-h-5)+'" text-anchor="middle" font-size="12" font-weight="700">'+r.s+'</text>';
    if(r.status==='incomplete')s+='<text x="'+(x+bw/2)+'" y="'+(190-h+16)+'" text-anchor="middle" font-size="10">incomplete</text>';}}
  s+='<text x="'+(x+bw/2)+'" y="208" text-anchor="middle" font-size="12">Day '+(d+1)+'</text>';}
 $('chart').innerHTML=s;}
function dash(){var d=st.day;var k1=$('k1'),k2=$('k2');
 if(d<0){k1.className='';k2.className='';k1.querySelector('b').textContent='-';k2.querySelector('b').textContent='-';k1.lastChild.textContent='';k2.lastChild.textContent='';return;}
 var r=outcome(d,st.protect);
 k1.className=r.wrong?'bad':(r.status==='incomplete'||r.status==='held'?'warn':'good');k2.className=(r.o!==TRUE_O[d])?'bad':'good';
 k1.querySelector('b').textContent=r.status==='held'?'Held':r.s+'k';k1.lastChild.textContent=r.status==='held'?'Not published: data not trusted':(r.wrong?'Wrong, and nobody knows':(r.status==='incomplete'?'Marked incomplete':'Correct'));
 k2.querySelector('b').textContent=r.o;k2.lastChild.textContent=(r.o!==TRUE_O[d])?'Wrong, and nobody knows':'Correct';}
function log(){var h='';for(var d=Math.max(0,st.day-6);d<=st.day;d++){var r=outcome(d,st.protect);
 if(r.k&&st.protect)h='<p class="a"><b>Day '+(d+1)+'.</b> Alert: '+r.msg+' <span class="small">(run '+(d+1)+'a'+(d*7+3)+')</span></p>'+h;
 else if(r.k)h='<p class="s"><b>Day '+(d+1)+'.</b> No alert. '+r.msg+' A manager usually finds out days later.</p>'+h;
 else h='<p class="n">Day '+(d+1)+'. Normal day. '+(st.protect?'All checks passed.':'Nothing went wrong, so there was nothing to see.')+'</p>'+h;}
 $('log').innerHTML=h||'<p class="n">Nothing yet. Press Next day.</p>';}
function story(){var d=st.day;var el=$('story');
 if(d<0){el.innerHTML='<b>A simulated clothing retailer.</b> Every night its platform loads sales and orders from the shops and shows two numbers to the leadership team. Press <b>Next day</b> to run a week. Then flip <b>Protection</b> to see the same week without the factory.';return;}
 var r=outcome(d,st.protect);
 if(!r.k){el.innerHTML='<b>Day '+(d+1)+': a normal day.</b> Every concern does its quiet daily job. Nothing reaches the leadership team that is not true. '+(st.protect?'':'<i>(Without protection the same checks are simply not there, so a normal day looks the same. The difference shows when something goes wrong.)</i>');return;}
 var I=INC[r.k];
 el.innerHTML='<b>Day '+(d+1)+': '+I.name+'.</b> '+(st.protect?'With protection: '+r.msg+' '+(r.status==='held'?'The dashboard shows nothing rather than a wrong number.':'The dashboard is right.'):'Without protection: '+r.msg+' The dashboard shows the wrong number and nobody is told.');}
function pick(arr,c){for(var i=0;i<c.xs.length;i++){if(arr.indexOf(c.xs[i])>=0)return c.xs[i];}return null;}
function grid(){var d=st.day,r=d>=0?outcome(d,st.protect):null;var I=r&&r.k?INC[r.k]:null;var h='';
 C.forEach(function(c,idx){if(idx===0||C[idx-1].group!==c.group){if(idx>0)h+='</div>';h+='<div class="grp">'+c.group.toUpperCase()+'</div><div class="cg">';}
  var cls='c',today='';var nb=(c.level==='None');var m=I&&st.protect?pick(I.on.main,c):null,sp=I&&st.protect?pick(I.on.sup,c):null;
  if(nb)cls+=' nb';
  if(I&&st.protect){if(m){cls+=' on';today=I.on.text[m];}else if(sp){cls+=' sup';today=I.on.text[sp];}
   else if(nb&&c.xs.indexOf('X20')>=0&&(r.status==='held')){cls+=' nbhint';today='Would draft a fix for a person to approve. Not built.';}
   else if(nb&&c.xs.indexOf('X21')>=0&&r.status==='held'){cls+=' nbhint';today='Would suggest an updated contract. Not built.';}}
  else if(d>=0&&!nb&&st.protect){today=c.normal;}
  else if(d>=0&&!st.protect){today='On a hand-built platform: only if someone built it';}
  h+='<div class="'+cls+'"><b>'+c.id+' '+c.name+'</b><br>'+c.line+'<br><span class="chip">'+c.chip+'</span>'+(today?'<span class="today">'+today+'</span>':'')+'</div>';});
 $('grid').innerHTML=h+'</div>';}
function summary(){var wrong=0,caught=0,held=0,n=Math.max(st.day+1,0);
 for(var d=0;d<=st.day;d++){var r=outcome(d,st.protect);if(r.k){if(st.protect){caught++;if(r.status==='held')held++;}else if(r.wrong)wrong++;}}
 $('sum').innerHTML='<div><span class="small">Days run</span><b>'+n+' of 7</b></div>'+
  (st.protect?'<div><span class="small">Problems caught before the business saw them</span><b>'+caught+'</b></div><div><span class="small">Wrong numbers shown as true</span><b>0</b></div><div><span class="small">Days held rather than wrong</span><b>'+held+'</b></div>'
  :'<div class="bad"><span class="small">Wrong numbers shown as true</span><b>'+wrong+'</b></div><div class="bad"><span class="small">Problems anyone was told about</span><b>0</b></div>');}
function render(){dayCards();pipe();chart();dash();log();story();grid();summary();$('pOn').classList.toggle('on',st.protect);$('pOff').classList.toggle('on',!st.protect);$('step').disabled=st.day>=6;
 $('hint').textContent=st.protect?'Protection on: the 68 concerns are in place.':'Protection off: a platform built by hand, without the factory.';}
$('step').onclick=function(){if(st.day<6){st.day++;render();}};
$('reset').onclick=function(){clearInterval(st.timer);st.day=-1;render();};
$('play').onclick=function(){clearInterval(st.timer);st.day=-1;render();st.timer=setInterval(function(){if(st.day<6){st.day++;render();}else clearInterval(st.timer);},2600);};
$('pOn').onclick=function(){st.protect=true;render();};$('pOff').onclick=function(){st.protect=false;render();};
render();})();
</script>
'''
