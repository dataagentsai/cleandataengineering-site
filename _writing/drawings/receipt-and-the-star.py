"""Drawing for 'The receipt test'. kit, figure, E and ROOT are injected by build.py."""


def drawing_receipt_star():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 22, "one fact in the middle, the things that describe it around it", "sm", "middle")
    d += b(390, 80, 220, 110, "FACT: one receipt line", ["2 tyres", "value 9,000"], "solid")
    for x, y, n, s in [(60, 40, "Shop", "which one"), (60, 170, "Product", "which tyre"), (720, 40, "Day", "which date"), (720, 170, "Customer", "who bought")]:
        d += b(x, y, 220, 80, n, s, "bx")
        if x < 300:
            d += a(x + 222, y + 40, 388, 135)
        else:
            d += a(718, y + 40, 612, 135)
    d += t(500, 290, "the numbers live in the fact; the descriptions live in the dimensions", "sm", "middle")
    return figure(1000, 305, d,
                  "A star: a box in the middle for one receipt line with a quantity and a value, joined to four boxes around it: shop, product, day and customer.",
                  "Facts happen and have numbers. Dimensions describe them.")


DRAWINGS = {"receipt-star": drawing_receipt_star}
