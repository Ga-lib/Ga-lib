"""Generate the animated profile banner in dark and light themes.

Run: python scripts/banner.py  ->  assets/banner-dark.svg, assets/banner-light.svg
"""
import random
from pathlib import Path

W, H = 1200, 320
THEMES = {
    "dark": dict(bg1="#0b1020", bg2="#111a33", text="#e6edf7", muted="#8b98b5",
                 accent="#22d3ee", accent2="#a78bfa", edge="#24314f", node="#16213d"),
    "light": dict(bg1="#f7f9fc", bg2="#eaf0fb", text="#0f172a", muted="#52607a",
                  accent="#0891b2", accent2="#7c3aed", edge="#c9d4e8", node="#ffffff"),
}
TAGLINES = [
    "Building multi-agent LLM systems",
    "Shipping RAG apps to production",
    "Training models that hold up in the real world",
    "Full-stack: React · FastAPI · Django · Flutter",
]
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'Cascadia Code', 'SF Mono', Consolas, monospace"


def network():
    """Layered neural-net layout on the right side of the banner."""
    layers = [3, 5, 5, 2]
    x0, x1 = 760, 1120
    nodes = []
    for li, n in enumerate(layers):
        x = x0 + (x1 - x0) * li / (len(layers) - 1)
        gap = 220 / max(n - 1, 1)
        top = H / 2 - gap * (n - 1) / 2
        nodes.append([(x, top + gap * i) for i in range(n)])
    edges = [(a, b) for l in range(len(nodes) - 1) for a in nodes[l] for b in nodes[l + 1]]
    return nodes, edges


def render(t):
    rnd = random.Random(7)
    nodes, edges = network()
    cycle = 3.2 * len(TAGLINES)
    o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
             f'role="img" aria-label="Wakib Jahan Galib, Machine Learning and Full-Stack Engineer">')
    o.append(f"""<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
  <linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{t['edge']}" stroke-width="0.6" opacity="0.5"/></pattern>
</defs>
<style>
  .name {{ font: 700 46px {FONT}; fill: {t['text']}; }}
  .role {{ font: 600 20px {FONT}; fill: url(#ac); letter-spacing: .5px; }}
  .tag  {{ font: 500 19px {MONO}; fill: {t['muted']}; opacity: 0; animation: swap {cycle}s infinite; }}
  .cur  {{ fill: {t['accent']}; animation: blink 1s steps(1) infinite; }}
  .pulse {{ stroke: url(#ac); stroke-width: 2; fill: none; stroke-dasharray: 14 400; stroke-dashoffset: 414;
           animation: flow 2.8s linear infinite; }}
  .node {{ fill: {t['node']}; stroke: {t['accent']}; stroke-width: 1.6; }}
  .glow {{ fill: {t['accent']}; opacity: .0; animation: glow 2.8s ease-in-out infinite; }}
  @keyframes swap {{ 0% {{opacity:0; transform:translateY(6px)}} 3% {{opacity:1; transform:none}}
                     {100/len(TAGLINES)-3:.1f}% {{opacity:1}} {100/len(TAGLINES):.1f}% {{opacity:0}} 100% {{opacity:0}} }}
  @keyframes blink {{ 50% {{ opacity: 0 }} }}
  @keyframes flow {{ to {{ stroke-dashoffset: 0 }} }}
  @keyframes glow {{ 0%,100% {{ opacity: 0 }} 50% {{ opacity: .35 }} }}
  @media (prefers-reduced-motion: reduce) {{ .tag, .pulse, .glow, .cur {{ animation: none; }} .tag:first-of-type {{ opacity: 1; }} }}
</style>""")
    o.append(f'<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>')
    o.append(f'<rect width="{W}" height="{H}" rx="18" fill="url(#grid)"/>')
    # network edges, a few animated pulses travelling along them
    for (a, b) in edges:
        o.append(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="{t["edge"]}" stroke-width="1.2"/>')
    for (a, b) in rnd.sample(edges, 9):
        d = rnd.uniform(0, 2.8)
        o.append(f'<path class="pulse" style="animation-delay:-{d:.2f}s" d="M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}"/>')
    for layer in nodes:
        for (x, y) in layer:
            d = rnd.uniform(0, 2.8)
            o.append(f'<circle class="glow" style="animation-delay:-{d:.2f}s" cx="{x:.0f}" cy="{y:.0f}" r="15"/>')
            o.append(f'<circle class="node" cx="{x:.0f}" cy="{y:.0f}" r="8"/>')
    # text block
    o.append(f'<text class="role" x="64" y="104">MACHINE LEARNING &amp; FULL-STACK ENGINEER</text>')
    o.append(f'<text class="name" x="62" y="164">Wakib Jahan Galib</text>')
    o.append(f'<rect x="64" y="184" width="88" height="4" rx="2" fill="url(#ac)"/>')
    for i, line in enumerate(TAGLINES):
        o.append(f'<text class="tag" x="64" y="236" style="animation-delay:{i*3.2}s">&gt; {line}<tspan class="cur">▍</tspan></text>')
    o.append(f'<text x="64" y="282" style="font: 500 15px {FONT}; fill: {t["muted"]}">Dhaka, Bangladesh  ·  North South University, CS \'26</text>')
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        (out / f"banner-{name}.svg").write_text(render(theme), encoding="utf-8")
        print("wrote", out / f"banner-{name}.svg")
