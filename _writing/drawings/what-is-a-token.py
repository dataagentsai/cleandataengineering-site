"""Drawings for 'What is a token? Type a sentence and watch it break apart'.
The simulation embeds the real tokenizer pieces from _writing/bench/tokens.json (tiktoken, cl100k_base and o200k_base).
The free-text box is a rough estimate only (characters divided by 4); no tokenizer runs in the page.
kit, figure, E and ROOT arrive as globals from build.py."""
import json


def _token_data():
    src = json.loads((ROOT / "_writing" / "bench" / "tokens.json").read_text())
    enc = src["encodings"]
    rows = []
    for a, b in zip(enc["cl100k_base"]["sentences"], enc["o200k_base"]["sentences"]):
        rows.append({"label": a["label"], "text": a["text"], "chars": a["chars"], "words": a["words"],
                     "cl": a["pieces"], "o2": b["pieces"]})
    return rows, src["library"]


def drawing_tok_sim():
    rows, lib = _token_data()
    data = json.dumps(rows, ensure_ascii=True).replace("</", "<\\/")
    opts = "".join(f'<option value="{i}">{E(r["label"])}</option>' for i, r in enumerate(rows))
    return ('''<figure class="drawing sim" id="tok-sim">
<style>
#tok-sim .tok-bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:2px 0 12px;font:15px var(--sans);color:var(--ink)}
#tok-sim select,#tok-sim textarea{font:15px var(--sans);border:1.5px solid var(--ink);background:#fff;color:var(--ink);padding:4px 10px;border-radius:8px}
#tok-sim .tok-sw{display:inline-flex;border:1.5px solid var(--ink);border-radius:var(--wob);overflow:hidden}
#tok-sim .tok-sw button{font:14px var(--sans);border:0;background:#fff;color:var(--ink);padding:5px 12px;cursor:pointer}
#tok-sim .tok-sw button.on{background:var(--ink);color:var(--paper)}
#tok-sim .tok-text{font:17px/1.5 var(--sans);color:var(--ink-soft);margin:4px 0 10px}
#tok-sim .tok-chips{display:flex;flex-wrap:wrap;gap:6px;min-height:46px;margin:0 0 10px}
#tok-sim .tok-chip{font:16px var(--mono);color:var(--ink);border:1.5px solid var(--ink);border-radius:7px;padding:3px 7px;white-space:pre;opacity:0;transition:opacity .25s}
#tok-sim .tok-chip.in{opacity:1}
#tok-sim .tok-c0{background:var(--butter-wash)}#tok-sim .tok-c1{background:var(--peri-wash)}
#tok-sim .tok-c2{background:var(--mint-wash)}#tok-sim .tok-c3{background:var(--rose-wash)}
#tok-sim .tok-sp{color:var(--faint)}
#tok-sim .tok-b{font:11px var(--sans);border:1px dashed var(--ink);border-radius:4px;padding:0 3px;margin:0 1px;color:var(--muted)}
#tok-sim .tok-count{font:600 20px var(--sans);color:var(--ink)}
#tok-sim .tok-count small{font-weight:400;font-size:14px;color:var(--muted)}
#tok-sim .tok-est{border-top:1px solid var(--rule);margin-top:14px;padding-top:12px;font:15px var(--sans);color:var(--ink)}
#tok-sim textarea{width:100%;box-sizing:border-box;min-height:64px;margin:6px 0}
#tok-sim .tok-warn{color:var(--muted);font-size:14px}
</style>
<div class="tok-bar"><label for="tok-pick">Sentence:</label><select id="tok-pick">''' + opts + '''</select>
<span class="tok-sw" role="group" aria-label="Tokenizer"><button type="button" id="tok-cl" class="on">cl100k_base (GPT-4 era)</button><button type="button" id="tok-o2">o200k_base (GPT-4o era)</button></span></div>
<div class="tok-text" id="tok-text"></div>
<div class="tok-chips" id="tok-chips" aria-live="polite"></div>
<div class="tok-count"><span id="tok-n"></span> <small id="tok-meta"></small></div>
<div class="tok-est"><label for="tok-free"><b>Your own sentence: a rough estimate only.</b> No real tokenizer runs in this page; this is characters divided by 4, the usual rule of thumb for English.</label>
<textarea id="tok-free" placeholder="Type or paste anything here"></textarea>
<div><span id="tok-guess">Type something to see an estimate.</span> <span class="tok-warn" id="tok-warn"></span></div></div>
<figcaption>Simulation, not a measurement, for the box you type in. The nine example sentences show real pieces from OpenAI's open-source tiktoken library (''' + E(lib) + '''). A grey dot is a space that belongs to the token. A dashed "byte" tag is part of one character: the tokenizer had no piece for the whole letter, so it split the letter's bytes.</figcaption>
</figure>
<script>(function(){
var D=''' + data + ''',enc="cl",timers=[];
function $(id){return document.getElementById(id);}
function esc(s){return s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");}
function chipHtml(p){
  var h=esc(p).replace(/ /g,'<span class="tok-sp">\\u00b7</span>');
  return h.replace(/\\ufffd/g,'<span class="tok-b">byte</span>');
}
function show(){
  timers.forEach(clearTimeout);timers=[];
  var r=D[+$("tok-pick").value],ps=r[enc],box=$("tok-chips");
  $("tok-text").textContent="\\u201c"+r.text+"\\u201d";
  box.innerHTML="";
  ps.forEach(function(p,i){
    var c=document.createElement("span");c.className="tok-chip tok-c"+(i%4);c.innerHTML=chipHtml(p);box.appendChild(c);
    timers.push(setTimeout(function(){c.className+=" in";},40+i*45));
  });
  $("tok-n").textContent=ps.length+(ps.length===1?" token":" tokens");
  var other=enc==="cl"?r.o2.length:r.cl.length;
  $("tok-meta").textContent="from "+r.chars+" characters and "+r.words+" words; the other tokenizer makes "+other;
  $("tok-cl").className=enc==="cl"?"on":"";$("tok-o2").className=enc==="o2"?"on":"";
}
$("tok-pick").onchange=show;
$("tok-cl").onclick=function(){enc="cl";show();};
$("tok-o2").onclick=function(){enc="o2";show();};
$("tok-free").oninput=function(){
  var s=this.value,n=Array.from(s).length;
  if(!n){$("tok-guess").textContent="Type something to see an estimate.";$("tok-warn").textContent="";return;}
  $("tok-guess").textContent="About "+Math.max(1,Math.round(n/4))+" tokens (rough estimate: "+n+" characters divided by 4).";
  $("tok-warn").textContent=/[\\u0900-\\u097F]/.test(s)?"This has Hindi letters, so the rule of thumb is far too low for older tokenizers: our Hindi example is 44 characters and 43 tokens in cl100k_base.":"";
};
show();
})();</script>''')


def drawing_tok_cutter():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 60, 250, 80, "Your sentence", "\"The cat sat on the mat.\"", "bxm")
    d += a(272, 100, 318, 100)
    # a pair of scissors over a cutting box
    d += b(320, 50, 200, 100, "The tokenizer", ["looks up pieces in", "a fixed list"], "solid")
    d += ('<circle class="hz" cx="395" cy="185" r="12"/><circle class="hz" cx="445" cy="185" r="12"/>'
          '<line class="lnc" x1="403" y1="177" x2="438" y2="160"/><line class="lnc" x1="437" y1="177" x2="402" y2="160"/>')
    d += a(522, 100, 568, 100)
    pieces = ["The", "·cat", "·sat", "·on", "·the", "·mat", "."]
    ids = ["791", "8415", "7731", "389", "279", "5634", "13"]
    x = 570
    for k, (p, i) in enumerate(zip(pieces, ids)):
        w = 18 + len(p) * 11
        cls = "pf pf-bxs" if k % 2 == 0 else "pf pf-bx"
        d += f'<rect class="{cls}" x="{x}" y="80" width="{w}" height="38" rx="6"/><rect class="hz" x="{x}" y="80" width="{w}" height="38" rx="6" style="fill:none"/>'
        d += t(x + w / 2, 105, p, "tx", "middle") + t(x + w / 2, 145, i, "sm", "middle")
        x += w + 6
    d += t(780, 40, "7 tokens", "tt", "middle")
    d += t(780, 185, "the model only ever sees these numbers", "sm", "middle")
    d += t(145, 185, ["the list holds about 100,000", "pieces (cl100k_base) or", "200,000 (o200k_base)"], "sm", "middle")
    return figure(1000, 245, d,
                  "The sentence The cat sat on the mat goes into the tokenizer, drawn with scissors, which looks up pieces in a fixed list. Out come 7 tokens: The, space cat, space sat, space on, space the, space mat, and a full stop, each with its number, such as 8415 for space cat.",
                  "What a tokenizer does: cut text into pieces from a fixed list, and swap each piece for its number. Real pieces and ids from cl100k_base.")


def drawing_tok_matter():
    b, t = kit.box, kit.text
    d = b(30, 30, 440, 90, "Price", ["you pay per token: the ones you send", "and the ones the model writes back"], "bxs")
    d += b(530, 30, 440, 90, "Room", ["the context window is a limit", "counted in tokens, not words"], "bx")
    # a taxi-style meter
    d += ('<rect class="hz" x="170" y="150" width="160" height="90" rx="10"/><rect class="pf pf-bxs" x="185" y="165" width="130" height="38" rx="5"/>'
          '<rect class="hz" x="185" y="165" width="130" height="38" rx="5" style="fill:none"/>')
    d += t(250, 191, "tokens ×  price", "tx", "middle") + '<circle class="hz" cx="215" cy="222" r="8"/><circle class="hz" cx="285" cy="222" r="8"/>'
    # a box filling up
    d += '<rect class="hz" x="650" y="145" width="200" height="100" rx="6"/>'
    for i in range(7):
        d += f'<rect class="pf pf-bx" x="{658 + i * 26}" y="200" width="22" height="38" rx="3"/>'
    d += '<line class="lnd" x1="640" y1="160" x2="860" y2="160"/>' + t(870, 165, "limit", "sm")
    d += t(500, 278, "both are counted in tokens, so the same idea in more tokens costs more and fits less", "sm", "middle")
    return figure(1000, 295, d,
                  "Two reasons tokens matter. Price: a meter reading tokens times price; you pay for tokens you send and tokens the model writes back. Room: a box with a dashed limit line, filling with token blocks; the context window is a limit counted in tokens, not words.",
                  "Two reasons to care. The same idea in more tokens costs more, and fits less into the model's window.")


def drawing_tok_hindi():
    t = kit.text
    d = t(20, 30, "the same Hindi sentence, 44 characters, cut by two tokenizers", "sm")
    # row 1: 43 small chips (cl100k_base)
    d += t(20, 75, "cl100k_base", "bd") + t(20, 97, "43 tokens", "sm")
    for i in range(43):
        col, row = i % 22, i // 22
        d += f'<rect class="{"pf pf-bxs" if i % 2 else "pf pf-bx"}" x="{170 + col * 36}" y="{55 + row * 34}" width="30" height="28" rx="4"/>'
        d += f'<rect class="hz" x="{170 + col * 36}" y="{55 + row * 34}" width="30" height="28" rx="4" style="fill:none"/>'
    # row 2: 14 chips (o200k_base) with real pieces
    d += t(20, 175, "o200k_base", "bd") + t(20, 197, "14 tokens", "sm")
    pieces = ["म", "ेरा", " नाम", " प्र", "िया", " है", " और", " मैं", " पुण", "े", " में", " रहती", " हूँ", "।"]
    x = 170
    for i, p in enumerate(pieces):
        w = 22 + len(p.strip()) * 10
        d += f'<rect class="{"pf pf-bxs" if i % 2 else "pf pf-bx"}" x="{x}" y="160" width="{w}" height="36" rx="5"/>'
        d += f'<rect class="hz" x="{x}" y="160" width="{w}" height="36" rx="5" style="fill:none"/>'
        d += t(x + w / 2, 184, p.strip(), "tx", "middle")
        x += w + 6
    d += t(20, 245, "the English \"The cat sat on the mat.\" is 7 tokens in both", "sm")
    return figure(1000, 265, d,
                  "The Hindi sentence mera naam Priya hai aur main Pune mein rehti hoon, 44 characters. In cl100k_base it becomes 43 small tokens, almost one per character. In o200k_base it becomes 14 tokens, mostly whole words or word parts such as naam and mein. The English sentence The cat sat on the mat is 7 tokens in both.",
                  "Same sentence, about a third of the tokens in the newer tokenizer. Real counts and pieces from tiktoken.")


DRAWINGS = {"tok-sim": drawing_tok_sim, "tok-cutter": drawing_tok_cutter, "tok-matter": drawing_tok_matter,
            "tok-hindi": drawing_tok_hindi}
