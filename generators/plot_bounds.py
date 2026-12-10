"""Render the README figure from checked bounds using only the standard library."""
from fractions import Fraction
from pathlib import Path
import re

base = Path(__file__).resolve().parent
dual = base / 'dualgen'
mean = {int(k): Fraction(f) for k, f in re.findall(
    r'^k (\d+) mean frequency > (\d+/\d+)', (dual / 'verification.txt').read_text(), re.M)}
mean[3] = Fraction(re.search(r'bound (\d+/\d+)', (dual / 'verification_cubic.txt').read_text())[1])
# The projection certificate covers 8 through 15. Its shifted bound starts at 16.
pointwise = {int(line.split()[0]): Fraction(line.split()[-1])
             for line in (base / 'projection/every_point.log').read_text().splitlines()
             if line and line[0].isdigit()}
k0 = min(pointwise)
assert k0 == 8 and set(pointwise) == set(range(k0, 16))
assert min(pointwise.values()) > Fraction(1, 2)
shift = (base / 'projection/verify_projection.txt').read_text()
assert Fraction(re.search(r'lower: 3 16 16 (\d+/\d+)', shift)[1]) > Fraction(1, 2)
# Section 4 uses p_v < 7/8. Floor the *strict* share bounds to tenths of a percent.
heights = [(mean[k] - Fraction(1, 2)) * Fraction(8, 3) for k in range(3, k0)]
heights.append(Fraction(1))
print("""<svg xmlns="http://www.w3.org/2000/svg" width="972" height="404" viewBox="0 0 972 404" role="img" aria-labelledby="title description">
<title id="title">Points that occur in more than half the distinct unions</title>
<desc id="description">Lower bounds for linear k-uniform generators when every point has degree three. The share is above 2.4 percent for k equal to three, above 43.3 percent at seven, and exactly 100 percent for k at least eight.</desc>
<rect width="972" height="404" rx="12" fill="#f6f9fb"/>
<g font-family="DejaVu Sans,Arial,sans-serif" fill="#13334d">
<text x="30" y="41" font-weight="bold" font-size="24">Points that occur in more than half the distinct unions</text>
<text x="30" y="70" font-size="16" fill="#3e576b">Guaranteed share of all points in a linear system of point degree three</text>""")
for tick in range(0, 101, 25):
    y = 324 - 2 * tick
    print(f'<path d="M78 {y}H942" stroke="#c4d1db"/>')
    print(f'<text x="68" y="{y+5}" text-anchor="end" font-size="14" fill="#496173">{tick}%</text>')
for k, bound in enumerate(heights, 3):
    x = 150 + (k - 3) * 144
    height = float(200 * bound)
    color = '#145e87' if k == k0 else '#007568'
    value = bound * 1000 // 1
    label = '100%' if k == k0 else f'&gt;{value//10}.{value%10}%'
    tick = '8+' if k == k0 else str(k)
    print(f'<rect x="{x-42}" y="{324-height:.2f}" width="84" height="{height:.2f}" rx="2" fill="{color}"/>')
    print(f'<text x="{x}" y="{314-height:.2f}" text-anchor="middle" font-size="14" font-weight="bold" fill="{color}">{label}</text>')
    print(f'<text x="{x}" y="348" text-anchor="middle" font-size="16">{tick}</text>')
print("""<text x="510" y="384" text-anchor="middle" font-weight="bold" font-size="16">Generator size k</text>
</g>
</svg>""")
