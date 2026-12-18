"""Drawing for 'Ask about the well before you lay the pipe'. kit, figure, E and ROOT are injected by build.py."""


def drawing_well_three():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 22, "three questions to put to every source before any pipeline is built", "sm", "middle")
    d += ('<rect class="hz" x="40" y="50" width="110" height="80" rx="6"/>'
          '<ellipse class="hz" cx="95" cy="50" rx="55" ry="12"/>'
          '<path class="ln" d="M60,78 q12,-8 24,0 t24,0 t24,0" style="fill:none"/>')
    d += t(95, 160, "the source", "sm", "middle")
    qs = [("1. How do rows change?", ["updated, added", "or really deleted"], "bx"),
          ("2. When did it change?", ["a trustworthy", "last-modified column"], "bxs"),
          ("3. What names a row?", ["a business key", "that is never reused"], "bx")]
    for i, (n, s, k) in enumerate(qs):
        x = 220 + i * 260
        d += a(150 if i == 0 else x - 40, 90, x - 4, 90) if i == 0 else ""
        d += b(x, 50, 230, 96, n, s, k)
    d += t(500, 195, "the load pattern, the cost, the history and the duplicates all follow from these", "sm", "middle")
    return figure(1000, 210, d,
                  "A cartoon well labelled the source, with three boxes beside it: how do rows change, when did a row change, and what names a row.",
                  "Ask about the well before laying the pipe.")


DRAWINGS = {"well-three": drawing_well_three}
