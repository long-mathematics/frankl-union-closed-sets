"""Render the regular linear parameter ranges from the checked chapter tables."""

from xml.sax.saxutils import escape

from check import regular_certificates, verify_coverage


def label(x, y, value, size=16, color="#1d374e", weight=500, anchor="middle"):
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
        f'fill="{color}" text-anchor="{anchor}">{escape(str(value))}</text>'
    )


def main():
    verify_coverage()
    tails, cases = regular_certificates()
    colors = {"count": "#1b465f", "linear": "#08796d", "fiber": "#f1b94d", "gap": "#e4eaf0"}
    keys = {"count": "V", "linear": "III", "fiber": "VI", "gap": ""}
    print("""<svg xmlns="http://www.w3.org/2000/svg" width="990" height="536" viewBox="0 0 990 536"
  role="img" aria-labelledby="title desc" font-family="DejaVu Sans, Arial, sans-serif">
<title id="title">Mean frequency at least one half in regular linear systems</title>
<desc id="desc">The rows show point degree d and the columns generator size k.
The result holds for all k at most eight or d at most eleven, and for the pairs
(k,d) equal to (11,12), (12,12) and (13,13). Cell labels are proof chapters.
Gray cells have no conclusion from these general ranges.</desc>
<rect width="990" height="536" rx="12" fill="#f8fafc"/>""")
    print(label(32, 38, "Mean frequency at least half in regular linear systems", 24, weight=700, anchor="start"))
    print(label(32, 69, "Generator size k", 17, weight=700, anchor="start"))
    print(label(957, 69, "Each cell names a proof chapter", 15, "#435d70", anchor="end"))
    print('<g transform="translate(39 281) rotate(-90)">')
    print(label(0, 0, "Point degree d", 17, weight=700))
    print("</g>")
    for k in range(3, 18):
        print(label(141 + 56 * (k - 3), 99, k, 16, weight=700))
    for d in range(3, 15):
        y = 110 + (d - 3) * 29
        print(label(87, y + 18, d, 16, weight=700))
        for k in range(3, 18):
            x = 115 + 56 * (k - 3)
            if k <= 8 or d <= 3:
                proof = "count"
            elif d in tails and k >= tails[d]:
                proof = "linear"
            else:
                proof = cases.get((k, d), "gap")
            print(f'<rect x="{x}" y="{y}" width="52" height="25" rx="3" fill="{colors[proof]}"/>')
            if keys[proof]:
                ink = "#283d4c" if proof == "fiber" else "#ffffff"
                print(label(x + 26, y + 17, keys[proof], 13, ink, 700))
    for x, key, title in [(33, "count", "V · Counting"), (215, "linear", "III · Entropy"),
                          (395, "fiber", "VI · Entropy and counting"), (703, "gap", "Outside these ranges")]:
        print(f'<rect x="{x}" y="474" width="18" height="18" rx="3" fill="{colors[key]}"/>')
        print(label(x + 26, 489, title, 15, weight=600, anchor="start"))
    print(label(33, 519, "The bounds for k ≤ 8 or d ≤ 11 continue beyond the displayed window.", 15, "#435d70", anchor="start"))
    print("</svg>")


if __name__ == "__main__":
    main()
