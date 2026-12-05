"""Drawings for 'A day in the life of one sales order'. kit, figure, E and ROOT are injected by build.py.
The simulation's times are an invented but plausible example, labelled as such on the page; nothing here is measured."""
import json

# (clock, day, station, what happens, what can go wrong)
STEPS = [
    ("9:14:05 p.m.", "Tue", "Checkout", "Priya, in Pune, taps Pay on a ₹2,499 pair of running shoes.",
     "She taps twice on a slow network, and two orders are created for one pair of shoes."),
    ("9:14:06 p.m.", "Tue", "Order database", "The shop's own database saves the order as 'waiting for payment'.",
     "When the status later changes, the old value is overwritten. Without a record of changes, the history is gone."),
    ("9:14:11 p.m.", "Tue", "Payment gateway", "The payment company takes ₹2,499 by UPI and tells the shop. The order becomes 'paid'.",
     "The money is taken but the message back to the shop is lost. The order stays 'waiting', and the sale is missed."),
    ("9:14:13 p.m.", "Tue", "Change capture", "A small service notices the change to the order and copies it out as an event.",
     "This service stops quietly. The shop keeps selling; the data team receives nothing, and every run still looks green."),
    ("9:15:00 p.m.", "Tue", "Landing", "The event is written to cloud storage as a file, with a batch of others from the last minute.",
     "The app team renames a field. The file arrives, but the next step cannot read it."),
    ("9:20:00 p.m.", "Tue", "Bronze", "The file is loaded exactly as it came, with a note of when it arrived.",
     "Someone 'tidies' data here. Later, when a rule turns out to be wrong, there is nothing left to rebuild from."),
    ("9:35:00 p.m.", "Tue", "Silver", "Duplicates are removed, dates and amounts are cleaned, and the order is matched to Priya's customer record.",
     "The double-tap order from checkout is not removed, so the shoes are sold twice on paper."),
    ("2:00:00 a.m.", "Wed", "Gold", "The nightly job builds the daily sales table. The order joins yesterday's total for Pune.",
     "The nightly job fails at 2 a.m. Nobody is paged, and the morning numbers are a day old."),
    ("2:40:00 a.m.", "Wed", "Semantic layer", "One agreed definition of 'net revenue' is applied: tax out, refunds and cancellations subtracted.",
     "Finance and sales each have their own definition, so two dashboards show two different revenues."),
    ("8:30:00 a.m.", "Wed", "CFO's dashboard", "The CFO opens the dashboard. Priya's ₹2,499 is inside yesterday's revenue for Pune.",
     "The page has no 'data as of' time, so nobody can tell that a number is stale or incomplete."),
]

# station positions: a snake, row 1 left to right, row 2 right to left
POS = [(90, 95), (290, 95), (490, 95), (690, 95), (890, 95), (890, 280), (690, 280), (490, 280), (290, 280), (90, 280)]
SHORT = [["Checkout"], ["Order", "database"], ["Payment", "gateway"], ["Change", "capture"], ["Landing"],
         ["Bronze"], ["Silver"], ["Gold"], ["Semantic", "layer"], ["CFO's", "dashboard"]]


def drawing_order_sim():
    t = kit.text
    s = ""
    # zones, each labelled just above its top edge
    s += '<rect class="pf pf-bx" x="20" y="28" width="560" height="142" rx="14" style="opacity:.45"/>'
    s += '<rect class="pf pf-bxs" x="620" y="28" width="360" height="142" rx="14" style="opacity:.45"/>'
    s += '<rect class="pf pf-bxs" x="420" y="213" width="560" height="142" rx="14" style="opacity:.45"/>'
    s += '<rect class="pf pf-solid" x="20" y="213" width="380" height="142" rx="14" style="opacity:.45"/>'
    s += t(28, 20, "THE SHOP'S OWN SYSTEMS", "sm") + t(972, 20, "THE DATA PIPES", "sm", "end")
    s += t(28, 205, "THE ANSWER", "sm")
    # route
    pts = " ".join(f"{x},{y}" for x, y in POS[:5]) + " 940,95 940,280 " + " ".join(f"{x},{y}" for x, y in POS[5:])
    s += f'<polyline class="lnd" fill="none" points="{pts}"/>'
    for i, (x, y) in enumerate(POS):
        s += f'<circle class="hz os-st" id="os-st{i}" cx="{x}" cy="{y}" r="22"/>'
        s += f'<text class="bd" x="{x}" y="{y + 6}" text-anchor="middle">{i + 1}</text>'
        s += t(x, y + 44, SHORT[i], "sm", "middle")
    # the parcel that travels
    s += ('<g id="os-box" transform="translate(90,95)">'
          '<rect class="hz" x="-34" y="-60" width="68" height="28" rx="4" style="fill:#FFE59A;filter:none"/>'
          '<text class="sm" x="0" y="-40" text-anchor="middle" style="fill:#222">₹2,499</text></g>')
    data = json.dumps(STEPS, ensure_ascii=False)
    pos = json.dumps(POS)
    return ('''<figure class="drawing sim" id="os-sim">
<style>
#os-sim .os-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:4px 0 10px}
#os-sim button{font:14px var(--sans);border:1.5px solid var(--ink);background:#fff;color:var(--ink);padding:4px 14px;border-radius:var(--wob);cursor:pointer}
#os-sim button:hover{background:var(--butter-wash)}
#os-sim .os-clock{font:600 22px var(--sans);color:var(--ink);margin-left:auto}
#os-sim .os-clock small{font-weight:400;font-size:13px;color:var(--muted)}
#os-sim .os-panel{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:10px;font:15px/1.45 var(--sans);color:var(--ink)}
#os-sim .os-card{border:1.5px solid var(--ink);border-radius:var(--wob);padding:10px 14px;background:#fff}
#os-sim .os-card.os-bad{background:var(--rose-wash)}
#os-sim .os-card b{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-bottom:4px}
#os-sim .os-on{fill:#FFE59A}
@media (max-width:640px){#os-sim .os-panel{grid-template-columns:1fr}#os-sim .os-clock{margin-left:0;width:100%}}
</style>
<div class="os-bar"><button type="button" id="os-play">Play</button><button type="button" id="os-step">Step</button>
<button type="button" id="os-reset">Reset</button>
<div class="os-clock" aria-live="polite"><span id="os-time">9:14:05 p.m.</span> <small id="os-day">Tue · step 1 of 10</small></div></div>
<svg viewBox="0 0 1000 365" role="img" aria-label="Ten stops in two rows: checkout, order database, payment gateway, change capture, landing, bronze, silver, gold, semantic layer and the CFO's dashboard. A parcel marked ₹2,499 moves from stop to stop.">'''
            + s + '''</svg>
<div class="os-panel"><div class="os-card"><b id="os-name">Checkout</b><span id="os-what"></span></div>
<div class="os-card os-bad"><b>What can go wrong here</b><span id="os-wrong"></span></div></div>
<figcaption>Simulation, not a measurement: the times are an invented but typical example for a shop that refreshes its finance numbers once a night.</figcaption>
</figure>
<script>(function(){
var S=''' + data + ''',P=''' + pos + ''',i=0,timer=null,started=false;
function $(id){return document.getElementById(id);}
function show(){
  var s=S[i];
  $("os-time").textContent=s[0];
  $("os-day").textContent=s[1]+" \\u00b7 step "+(i+1)+" of "+S.length;
  $("os-name").textContent=(i+1)+". "+s[2];
  $("os-what").textContent=s[3];
  $("os-wrong").textContent=s[4];
  $("os-box").setAttribute("transform","translate("+P[i][0]+","+P[i][1]+")");
  for(var k=0;k<S.length;k++){var c=$("os-st"+k);if(c){c.classList.toggle("os-on",k<=i);}}
}
function stop(){if(timer){clearInterval(timer);timer=null;}$("os-play").textContent="Play";}
function step(){if(i<S.length-1){i++;show();}else{stop();}}
function play(){
  if(timer){stop();return;}
  if(i>=S.length-1){i=0;show();}
  $("os-play").textContent="Pause";
  timer=setInterval(step,1600);
}
$("os-play").addEventListener("click",play);
$("os-step").addEventListener("click",function(){stop();step();});
$("os-reset").addEventListener("click",function(){stop();i=0;show();});
show();
var fig=$("os-sim");
if("IntersectionObserver" in window){
  var io=new IntersectionObserver(function(e){if(e[0].isIntersecting&&!started){started=true;play();io.disconnect();}},{threshold:0.5});
  io.observe(fig);
}
})();</script>''')


def drawing_order_map():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 24, "one order touches three groups of systems on its way to the CFO", "sm", "middle")
    d += b(10, 50, 300, 150, "The shop's systems", ["checkout, the order database,", "the payment gateway", "", "built to run the business"], "bx")
    d += a(312, 125, 345, 125)
    d += b(350, 50, 300, 150, "The data pipes", ["change capture, landing,", "bronze, silver, gold", "", "built to copy and clean"], "bxs")
    d += a(652, 125, 685, 125)
    d += b(690, 50, 300, 150, "The answer", ["one definition of revenue,", "one dashboard", "", "built to be trusted"], "solid")
    d += t(160, 236, "owned by the product team", "sm", "middle")
    d += t(500, 236, "owned by the data team", "sm", "middle")
    d += t(840, 236, "owned by finance and data", "sm", "middle")
    return figure(1000, 252, d,
                  "Three boxes in a row. The shop's systems: checkout, the order database and the payment gateway, built to run the business and owned by the product team. "
                  "The data pipes: change capture, landing, bronze, silver and gold, built to copy and clean, owned by the data team. "
                  "The answer: one definition of revenue and one dashboard, built to be trusted, owned by finance and data together.",
                  "Most wrong numbers start at a hand-over between two of these groups.")


def drawing_order_clock():
    t = kit.text
    # a time bar from 9:14 p.m. to 8:30 a.m. (about 11.3 hours) at 80 px per hour
    x0, ppm = 60, 80 / 60
    def X(minutes):
        return x0 + minutes * ppm
    d = t(500, 26, "example: from tap to dashboard, about 11 hours", "sm", "middle")
    d += f'<rect class="pf pf-bx" x="{X(0)}" y="60" width="{X(21) - X(0)}" height="44" rx="6"/>'
    d += f'<rect class="zy" x="{X(21)}" y="60" width="{X(286) - X(21)}" height="44" rx="6"/>'
    d += f'<rect class="pf pf-solid" x="{X(286)}" y="60" width="{X(326) - X(286)}" height="44" rx="6"/>'
    d += f'<rect class="zy" x="{X(326)}" y="60" width="{X(676) - X(326)}" height="44" rx="6"/>'
    d += f'<rect class="hz" style="fill:none" x="{X(0)}" y="60" width="{X(676) - X(0)}" height="44" rx="6"/>'
    for m, lab in ((0, "9:14 p.m."), (286, "2:00 a.m."), (676, "8:30 a.m.")):
        d += f'<line class="ln" x1="{X(m)}" y1="104" x2="{X(m)}" y2="120"/>' + t(X(m), 140, lab, "sm", "middle")
    d += t(X(10), 170, ["first 21 minutes:", "sale, payment, copy,", "bronze, silver"], "tx", "start")
    d += t(X(150), 88, "waiting for the nightly job", "bd", "middle")
    d += t(X(306), 170, ["40 minutes:", "gold and", "semantic"], "tx", "middle")
    d += t(X(500), 88, "waiting for someone to look", "bd", "middle")
    return figure(1000, 240, d,
                  "A time bar from 9:14 p.m. to 8:30 a.m. The first 21 minutes are busy: sale, payment, copy, bronze and silver. Then a long wait for the nightly job at 2 a.m., "
                  "40 minutes of gold and semantic work, and another long wait until the CFO looks at 8:30 a.m.",
                  "In this example almost all of the 11 hours is waiting, not working. Faster numbers usually mean running the waiting steps more often, not building faster ones.")


def drawing_order_checks():
    b, a, t = kit.box, kit.arrow, kit.text
    rows = [("Counted twice", "a double tap, a retry,\na join that repeats rows", "No order number\nappears twice", "bx"),
            ("Never arrives", "the copy stopped\nor a file was unreadable", "Orders in the shop =\norders in gold", "bx"),
            ("Arrives late", "the nightly job failed\nand nobody was told", "\"Data as of\" on the\ndashboard, and an alert", "bx")]
    d = t(250, 26, "how the order goes wrong", "bd", "middle") + t(760, 26, "the check that catches it", "bd", "middle")
    for i, (name, why, check, k) in enumerate(rows):
        y = 45 + i * 95
        d += b(10, y, 470, 80, name, why.split("\n"), "bxm")
        d += a(484, y + 40, 526, y + 40)
        d += b(530, y, 460, 80, check.split("\n"), "", "bxs")
    return figure(1000, 335, d,
                  "Three rows. Counted twice, by a double tap, a retry or a join that repeats rows: caught by checking that no order number appears twice. "
                  "Never arrives, because the copy stopped or a file was unreadable: caught by checking that the number of orders in the shop equals the number in gold. "
                  "Arrives late, because the nightly job failed and nobody was told: caught by a 'data as of' time on the dashboard and an alert.",
                  "Three ways an order goes wrong, and three plain checks. None of them needs new software, only someone who owns them.")


DRAWINGS = {"order-sim": drawing_order_sim, "order-map": drawing_order_map, "order-clock": drawing_order_clock,
            "order-checks": drawing_order_checks}
