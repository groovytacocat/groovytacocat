NAME = "groovytacocat"
RULE = 110
ROWS = 26
TOP, BOTTOM = (227, 161, 58), (176, 48, 96)

row = [int(b) for ch in NAME.encode() for b in format(ch, "08b")]
n = len(row)
W, H = n * 10, ROWS * 10

svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">',
    f"<title>{NAME}</title>",
    "<style>.r{animation:a .4s both}@keyframes a{from{opacity:0}}"
    "@media (prefers-reduced-motion:reduce){.r{animation:none}}</style>",
    f'<rect width="{W}" height="{H}" rx="12" fill="#0d1117"/>',
]

for y in range(ROWS):
    color = ",".join(str(int(a + (b - a) * y / (ROWS - 1))) for a, b in zip(TOP, BOTTOM))
    cells = "".join(
        f"M{x * 10 + 1} {y * 10 + 1}h8v8h-8z"
        for x in range(n)
        if row[x] and not (17 <= x < 87 and 8 <= y < 18)  # gap for the name
    )
    svg.append(f'<path class="r" style="animation-delay:{y * 0.06:.2f}s" fill="rgb({color})" d="{cells}"/>')
    row = [(RULE >> (row[x - 1] * 4 + row[x] * 2 + row[(x + 1) % n])) & 1 for x in range(n)]

svg.append(
    f'<text x="{W // 2}" y="150" text-anchor="middle" textLength="640" '
    'lengthAdjust="spacingAndGlyphs" font-size="80" font-weight="500" fill="#e6edf3" '
    f'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">{NAME}</text></svg>'
)

with open("banner.svg", "w") as f:
    f.write("\n".join(svg))