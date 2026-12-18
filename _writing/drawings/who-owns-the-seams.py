"""Drawing for 'Who owns the seams?'. kit, figure, E and ROOT are injected by build.py."""


def drawing_seams():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 22, "each team does its own part; the trouble is in the gaps between them", "sm", "middle")
    names = [("Source team", "bx"), ("Platform team", "bxs"), ("Report team", "bx"), ("Operations", "bxs")]
    for i, (n, k) in enumerate(names):
        x = 20 + i * 245
        d += b(x, 55, 200, 80, n, "does its part", k)
        if i < 3:
            d += '<line class="lnd" x1="%d" y1="48" x2="%d" y2="150"/>' % (x + 222, x + 222)
            d += t(x + 222, 170, "seam", "sm", "middle")
    d += b(300, 195, 400, 70, "The technical anchor", "owns the question: does it work end to end?", "solid")
    return figure(1000, 280, d,
                  "Four team boxes in a row with dashed lines between them marked seam, and below them a box for the technical anchor who owns the whole.",
                  "Projects fail in the seams, so someone has to own them.")


DRAWINGS = {"seams": drawing_seams}
