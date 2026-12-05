"""Drawings for 'AI got the business answer wrong: 7 real failures and 5 fixes'.
Every failure and number comes from _writing/bench/text_to_sql.json (one run, 50 questions, open model, not Genie).
kit, figure, E and ROOT arrive as globals from build.py."""


def drawing_aiw_seven():
    b, t = kit.box, kit.text
    groups = [("zr", "misread the question", [("1. The April quarter", ["read 'quarter' as financial", "and never said so"], "solid"),
                                              ("2. The filter fell off", ["₹2.69 crore, should", "have been ₹92 lakh"], "solid")]),
              ("zy", "looked in the wrong place", [("3. Store, wrong field", ["a channel put in", "segment: empty answer"], "bx"),
                                                   ("4. Capital W", ["'Web' is not 'web':", "empty answer"], "bx")]),
              ("zg", "nothing to answer with", [("5. Two numbers, no ratio", ["revenue and customers,", "not revenue per customer"], "bxs"),
                                                ("6. Refused", "orders with more than one line", "bxs"),
                                                ("7. Refused", "revenue lost to discounts", "bxs")])]
    d = ""
    for i, (zone, label, cards) in enumerate(groups):
        x = 15 + i * 330
        d += f'<rect class="{zone}" x="{x}" y="45" width="310" height="335" rx="14"/>'
        d += t(x + 155, 32, label, "lbl", "middle")
        for j, (title, sub, k) in enumerate(cards):
            d += b(x + 18, 62 + j * 105, 274, 95 if isinstance(sub, list) else 80, title, sub, k)
    d += t(170, 305, ["the number looks fine:", "the dangerous kind"], "sm", "middle")
    d += t(500, 305, ["comes back empty,", "looks like \"nothing sold\""], "sm", "middle")
    return figure(1000, 395, d,
                  "Seven wrong answers in three groups. Misread the question: 1, the April quarter, read as a financial quarter without saying so; 2, the filter fell off, 2.69 crore rupees instead of 92 lakh. Looked in the wrong place: 3, store put in the segment field, empty answer; 4, capital W, 'Web' is not 'web', empty answer. Nothing to answer with: 5, two numbers and no ratio; 6 and 7, refused.",
                  "All seven wrong answers from one 50-question run, grouped by what went wrong. Red is the kind that reaches a slide.")


def drawing_aiw_quarter():
    t = kit.text
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]
    x0, w = 50, 60
    d = t(x0, 40, "what the question meant: the calendar quarters of 2025", "bd")
    for q in range(4):
        x = x0 + q * 180
        d += f'<rect class="pf pf-bx" x="{x + 3}" y="58" width="174" height="40" rx="8"/><rect class="hz" x="{x + 3}" y="58" width="174" height="40" rx="8" style="fill:none"/>'
        d += t(x + 90, 84, f"Q{q + 1} 2025", "tx", "middle")
    d += t(860, 84, "2026", "sm", "middle")
    for i, m in enumerate(months):
        x = x0 + i * w
        d += f'<rect class="hz" x="{x + 2}" y="115" width="{w - 4}" height="40" rx="5"/>' + t(x + w / 2, 141, m, "sm", "middle")
    d += '<line class="lnd" x1="770" y1="105" x2="770" y2="165"/>'
    for q in range(4):
        x = x0 + (q + 1) * 180
        cls = "zr" if q == 3 else "pf pf-bxs"
        d += f'<rect class="{cls}" x="{x + 3}" y="172" width="174" height="40" rx="8"/><rect class="hz" x="{x + 3}" y="172" width="174" height="40" rx="8" style="fill:none"/>'
        d += t(x + 90, 198, f"its \"Q{q + 1}\"", "tx", "middle")
    d += f'<rect class="hz" x="{x0 + 3}" y="172" width="174" height="40" rx="8" style="fill:none;stroke-dasharray:6 5"/>'
    d += t(x0 + 90, 198, "left out", "sm", "middle")
    d += t(x0, 245, "what the model read: financial quarters, April 2025 to March 2026", "bd")
    d += t(860, 245, "₹2.72 crore, labelled Q4 2025", "sm", "middle")
    return figure(1000, 265, d,
                  "A strip of 15 months from January 2025 to March 2026. Above it, the four calendar quarters of 2025 that the question meant. Below it, the model's four financial quarters, starting in April 2025; its Q4 is January to March 2026, shown in red, and January to March 2025 is left out.",
                  "Story 1 on a calendar. Every quarter slid three months to the right, and the answer gave no sign of it.")


def drawing_aiw_kinds():
    b, t = kit.box, kit.text
    d = b(20, 30, 300, 80, "Misread the question", "stories 1 and 2", "solid")
    d += b(350, 30, 300, 80, "Looked in the wrong place", "stories 3 and 4", "bx")
    d += b(680, 30, 300, 80, "Nothing to answer with", "stories 5, 6 and 7", "bxs")
    # a slide with a confident number
    d += ('<rect class="hz" x="95" y="140" width="150" height="100" rx="6"/><line class="lnc" x1="170" y1="240" x2="170" y2="262"/>'
          '<line class="ln" x1="140" y1="262" x2="200" y2="262"/>')
    d += t(170, 180, "₹2.69 cr", "tt", "middle") + '<path class="lnc" d="M150,205 L163,220 L192,192"/>'
    # a blank sheet
    d += ('<path class="hz" d="M450,140 L530,140 L555,165 L555,262 L450,262 Z"/><path class="ln" d="M530,140 L530,165 L555,165"/>')
    d += t(502, 210, "(blank)", "sm", "middle")
    # a speech bubble
    d += ('<path class="hz" d="M730,150 Q730,135 745,135 L915,135 Q930,135 930,150 L930,205 Q930,220 915,220 L800,220 L780,245 L785,220 L745,220 Q730,220 730,205 Z"/>')
    d += t(830, 175, "\"I can't", "tx", "middle") + t(830, 200, "answer that\"", "tx", "middle")
    d += t(170, 295, "looks fine, so it goes on a slide", "sm", "middle")
    d += t(500, 295, "looks like \"nothing sold\"", "sm", "middle")
    d += t(830, 295, "honest, if annoying", "sm", "middle")
    d += '<rect class="zr" x="20" y="315" width="300" height="10" rx="4"/><rect class="zy" x="350" y="315" width="300" height="10" rx="4"/><rect class="zg" x="680" y="315" width="300" height="10" rx="4"/>'
    return figure(1000, 340, d,
                  "Three kinds of wrong, each with what the person sees. Misread the question, stories 1 and 2: a slide with a confident 2.69 crore and a tick, it looks fine. Looked in the wrong place, stories 3 and 4: a blank sheet that looks like nothing sold. Nothing to answer with, stories 5 to 7: a speech bubble saying I can't answer that, honest if annoying.",
                  "The same three kinds, seen from the chair of the person asking. Only the first one looks like a good answer.")


def drawing_aiw_fixes():
    b, a, t, n, p = kit.box, kit.arrow, kit.text, kit.num, kit.path
    steps = ["The question", "Read it", "Check it", "Run it", "Show it"]
    subs = ["in plain words", "pick metric, filters", "before the database", "the query", "the answer"]
    fixes = [None, ("Define the metric", ["an owner for each;", "refusals are backlog"]),
             ("Values exist?", ["any case: 'Web'", "becomes 'web'"]),
             ("Empty is news", ["say no rows matched,", "never show a blank"]),
             ("Show the reading", ["\"revenue, FY 2024-25,", "all customers\""])]
    d = ""
    for i, s in enumerate(steps):
        x = 15 + i * 197
        d += b(x, 40, 180, 80, s, subs[i], "bxm" if i == 0 else "bx")
        if i < 4:
            d += a(x + 182, 80, x + 210, 80)
        if fixes[i]:
            title, sub = fixes[i]
            d += f'<line class="lnd" x1="{x + 90}" y1="122" x2="{x + 90}" y2="158"/>'
            d += b(x, 160, 180, 95, title, sub, "bxs") + n(x + 14, 160, i)
    d += p("M893,257 Q893,320 694,320", "lnd") + p("M308,320 Q90,320 105,125", "lnd")
    d += n(175, 296, 5)
    d += b(310, 290, 380, 60, "A question bank", "real questions, checked answers, every change", "solid")
    return figure(1000, 365, d,
                  "A question travels through five steps: the question, read it, check it, run it, show it. Four numbered fixes sit under the steps: 1, define the metric, under read it; 2, values exist in any case, under check it; 3, empty is news, under run it; 4, say how it was read, under show it. A dashed loop from the answer back to the question carries fix 5: a question bank of real questions with checked answers, run after every change.",
                  "Where each fix sits on a question's journey. Fix 5 wraps the whole thing: the bank of questions that found all seven failures.")


DRAWINGS = {"aiw-seven": drawing_aiw_seven, "aiw-quarter": drawing_aiw_quarter, "aiw-kinds": drawing_aiw_kinds,
            "aiw-fixes": drawing_aiw_fixes}
