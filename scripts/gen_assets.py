"""Gera os SVGs do README no estilo terminal de fósforo verde.

Uso: python scripts/gen_assets.py  (sem dependências; reescreve assets/*.svg)

O GitHub mostra SVG dentro de <img>: sem JavaScript e sem fontes externas,
então tudo é CSS/SMIL e as fontes caem na monoespaçada do sistema.
"""
import random
import re
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

BG = "#050806"
PANEL = "#0a110c"
INK = "#d6e6d3"
MUTED = "#8aa287"
PHOSPHOR = "#a7ef9e"
LINE = "#1f3a24"
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"


def write(name: str, svg: str) -> None:
    (ASSETS / name).write_text(svg.strip() + "\n", encoding="utf-8")
    print(f"{name}: {len(svg.encode()) / 1024:.1f} KB")


def stack_icon(name: str) -> str:
    """Reaproveita o ícone (path 24x24) do chip de mesmo nome em assets/stack.svg."""
    s = (ASSETS / "stack.svg").read_text(encoding="utf-8")
    for block in re.findall(r'<g class="chip".*?</text>\s*</g>', s, re.S):
        if re.findall(r">([^<>]+)</text>", block)[-1] == name:
            return re.search(r'scale\(0\.75\)">(.*?)</g>', block, re.S).group(1)
    raise KeyError(name)


def header_chips(cx: float, y: float) -> str:
    """Linha de chips centralizada: com ícone quando existe, só texto quando não."""
    items = [("Node.js", True), ("TypeScript", True), ("Next.js", True), ("integrações", False), ("IA aplicada", False)]
    cw, h, gap, ico = 8.4, 32, 10, 16
    widths = [round(len(n) * cw + (ico + 8 if i else 0) + 26) for n, i in items]
    x = cx - (sum(widths) + gap * (len(items) - 1)) / 2
    out = []
    for (name, has_icon), w in zip(items, widths):
        tx = x + 13
        g = f'<rect x="{x:.1f}" y="{y}" width="{w}" height="{h}" fill="{PANEL}" fill-opacity=".94" stroke="#2c5a33"/>'
        if has_icon:
            g += f'<g transform="translate({tx:.1f},{y + (h - ico) / 2}) scale({ico / 24})">{stack_icon(name)}</g>'
            tx += ico + 8
        g += f'<text class="m" x="{tx:.1f}" y="{y + 21}" font-size="14" fill="{INK}">{name}</text>'
        out.append(g)
        x += w + gap
    return "".join(out)


# ---------------------------------------------------------------- banner
def header() -> str:
    W, H, C = 1200, 380, 20  # largura, altura, tamanho da célula
    rnd = random.Random(7)
    cells = []
    for r in range(H // C):
        for c in range(W // C):
            x, y = c * C, r * C
            # ondas de densidade, como o ruído do Faulty Terminal
            dens = 0.22 + 0.18 * ((c * 0.37 + r * 0.61) % 3.1) / 3.1
            if rnd.random() > dens:
                continue
            g = rnd.choice("bbbbppd")  # bloco, mais, bloco duplo
            f = rnd.randrange(6)
            d = rnd.uniform(0, 6)
            cells.append(f'<use href="#{g}" x="{x}" y="{y}" class="f{f}" style="animation-delay:-{d:.2f}s"/>')

    name, name_w = "Guilherme Carrion", 748
    nx = (W - name_w) / 2
    prompt = "guilherme@carrion:~$ whoami"
    prompt_w = len(prompt) * 9.6  # 16px * 0.6em

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Guilherme Carrion, Desenvolvedor Full Stack">
<defs>
  <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse">
    <rect width="4" height="2" fill="{PHOSPHOR}"/>
  </pattern>
  <symbol id="b" viewBox="0 0 20 20" width="20" height="20"><rect x="3" y="3" width="14" height="14" fill="url(#scan)"/></symbol>
  <symbol id="d" viewBox="0 0 20 20" width="20" height="20"><rect x="3" y="3" width="6" height="14" fill="url(#scan)"/><rect x="11" y="3" width="6" height="14" fill="url(#scan)"/></symbol>
  <symbol id="p" viewBox="0 0 20 20" width="20" height="20"><path d="M8 3h4v5h5v4h-5v5H8v-5H3V8h5z" fill="url(#scan)"/></symbol>
  <radialGradient id="hole" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="{BG}" stop-opacity=".93"/>
    <stop offset=".55" stop-color="{BG}" stop-opacity=".8"/>
    <stop offset="1" stop-color="{BG}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vig" cx="50%" cy="50%" r="75%">
    <stop offset=".6" stop-color="#000" stop-opacity="0"/>
    <stop offset="1" stop-color="#000" stop-opacity=".75"/>
  </radialGradient>
  <pattern id="lines" width="4" height="3" patternUnits="userSpaceOnUse"><rect y="2" width="4" height="1" fill="#000" fill-opacity=".35"/></pattern>
  <linearGradient id="band" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{PHOSPHOR}" stop-opacity="0"/>
    <stop offset=".5" stop-color="{PHOSPHOR}" stop-opacity=".09"/>
    <stop offset="1" stop-color="{PHOSPHOR}" stop-opacity="0"/>
  </linearGradient>
  <filter id="glow" x="-10%" y="-40%" width="120%" height="180%">
    <feGaussianBlur stdDeviation="6" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="shadow" x="-10%" y="-60%" width="120%" height="220%">
    <feGaussianBlur stdDeviation="7"/>
  </filter>
  <clipPath id="type"><rect x="{(W - prompt_w) / 2 - 4}" y="110" height="30" width="0">
    <animate attributeName="width" from="0" to="{prompt_w + 8}" dur="1.4s" begin=".3s" fill="freeze" calcMode="discrete"
      values="{';'.join(f'{i * 9.6:.1f}' for i in range(len(prompt) + 2))}"/>
  </rect></clipPath>
  <style>
    .m {{ font-family: {MONO}; }}
    use {{ opacity: .1; }}
    .f0 {{ animation: a 2.4s steps(1) infinite; }}
    .f1 {{ animation: a 3.1s steps(1) infinite; }}
    .f2 {{ animation: b 4.3s ease-in-out infinite; }}
    .f3 {{ animation: b 5.7s ease-in-out infinite; }}
    .f4 {{ animation: c 3.7s steps(1) infinite; }}
    .f5 {{ animation: c 6.1s steps(1) infinite; }}
    @keyframes a {{ 0%,100% {{ opacity: .12; }} 20% {{ opacity: .7; }} 45% {{ opacity: .25; }} 70% {{ opacity: .9; }} }}
    @keyframes b {{ 0%,100% {{ opacity: .08; }} 50% {{ opacity: .6; }} }}
    @keyframes c {{ 0%,60%,100% {{ opacity: .05; }} 62% {{ opacity: 1; }} 66% {{ opacity: .3; }} 70% {{ opacity: .8; }} }}
    .sweep {{ animation: sweep 7s linear infinite; }}
    @keyframes sweep {{ from {{ transform: translateY(-120px); }} to {{ transform: translateY({H + 20}px); }} }}
    .glitch {{ animation: glitch 9s steps(1) infinite; }}
    @keyframes glitch {{ 0%,91%,100% {{ transform: none; opacity: 1; }} 92% {{ transform: translateX(-6px); opacity: .75; }} 93% {{ transform: translateX(5px); }} 94% {{ transform: none; }} }}
    .cur {{ animation: blink 1.1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    .in {{ opacity: 0; animation: in .9s ease-out forwards; }}
    @keyframes in {{ to {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} use {{ opacity: .35; }} .in {{ opacity: 1; }} }}
  </style>
</defs>
<rect width="{W}" height="{H}" fill="{BG}"/>
<g>{''.join(cells)}</g>
<rect class="sweep" x="0" y="0" width="{W}" height="120" fill="url(#band)"/>
<ellipse cx="{W / 2}" cy="{H / 2 + 6}" rx="470" ry="150" fill="url(#hole)"/>

<g class="glitch">
  <text class="m" x="{(W - prompt_w) / 2}" y="132" font-size="16" clip-path="url(#type)"><tspan fill="{PHOSPHOR}">guilherme@carrion</tspan><tspan fill="{MUTED}">:~$ whoami</tspan></text>

  <g class="in" style="animation-delay:1.6s">
    <text class="m" x="{nx}" y="214" font-size="68" font-weight="700" textLength="{name_w}" lengthAdjust="spacingAndGlyphs" fill="{BG}" filter="url(#shadow)">{name}</text>
    <text class="m" x="{nx}" y="214" font-size="68" font-weight="700" textLength="{name_w}" lengthAdjust="spacingAndGlyphs" fill="{PHOSPHOR}" filter="url(#glow)">{name}</text>
    <rect class="cur" x="{nx + name_w + 10}" y="164" width="34" height="58" fill="{PHOSPHOR}"/>
    <text class="m" x="{W / 2}" y="262" font-size="18" text-anchor="middle" fill="{INK}">Desenvolvedor Full Stack</text>
    {header_chips(W / 2, 280)}
  </g>
</g>

<rect width="{W}" height="{H}" fill="url(#lines)"/>
<rect width="{W}" height="{H}" fill="url(#vig)"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" fill="none" stroke="{LINE}"/>
</svg>"""


# ---------------------------------------------------------------- divisores
def divider(num: str, title: str, cmd: str) -> str:
    W, H = 1200, 84
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{num} / {title}">
<defs>
  <filter id="glow" x="-5%" y="-50%" width="110%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <style>
    .m {{ font-family: {MONO}; }}
    .in {{ opacity: 0; animation: in .7s ease-out forwards; }}
    @keyframes in {{ to {{ opacity: 1; }} }}
    .rule {{ stroke-dasharray: 4 6; stroke-dashoffset: 0; animation: run 1.2s linear infinite; }}
    @keyframes run {{ to {{ stroke-dashoffset: -20; }} }}
    .cur {{ animation: blink 1.1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .in {{ opacity: 1; }} }}
  </style>
</defs>
<text class="m in" x="0" y="24" font-size="14" fill="{MUTED}"><tspan fill="{PHOSPHOR}">~$</tspan> {cmd}</text>
<text class="m in" x="0" y="66" font-size="30" font-weight="700" fill="{PHOSPHOR}" filter="url(#glow)" style="animation-delay:.2s"><tspan fill="{MUTED}" font-weight="400">{num} /</tspan> {title}</text>
<line class="rule" x1="{40 + 19 * (len(num) + 3 + len(title))}" y1="56" x2="{W - 40}" y2="56" stroke="{LINE}" stroke-width="2"/>
<rect class="cur" x="{W - 30}" y="42" width="14" height="26" fill="{PHOSPHOR}"/>
</svg>"""


# ---------------------------------------------------------------- botões
ICONS = {
    "linkedin": '<path fill="{c}" d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28ZM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13ZM7.12 20.45H3.56V9h3.56v11.45ZM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0Z"/>',
    "email": '<g fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></g>',
    "github": '<path fill="{c}" d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.87-1.37-3.87-1.37-.53-1.33-1.29-1.69-1.29-1.69-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.71 1.26 3.37.96.1-.75.4-1.26.73-1.55-2.56-.29-5.25-1.28-5.25-5.69 0-1.26.45-2.28 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.83 1.19 3.09 0 4.42-2.69 5.39-5.26 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5Z"/>',
}


def button(icon: str, label: str, solid: bool = False) -> str:
    w, h = 56 + len(label) * 9 + 4, 44
    fg, bg = (BG, PHOSPHOR) if solid else (PHOSPHOR, PANEL)
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">
<defs><style>.m {{ font-family: {MONO}; }}</style></defs>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" fill="{bg}" stroke="{PHOSPHOR}"/>
<g transform="translate(18,13) scale(.75)">{ICONS[icon].format(c=fg)}</g>
<text class="m" x="46" y="27" font-size="15" font-weight="500" fill="{fg}">{label}</text>
</svg>"""


# ---------------------------------------------------------------- stack: recolore os SVGs existentes
def rethemestack(name: str) -> None:
    p = ASSETS / name
    s = p.read_text(encoding="utf-8")
    s = s.replace('font-family:\'Inter\',\'Segoe UI\',system-ui,-apple-system,Helvetica,Arial,sans-serif', f"font-family:{MONO}")
    s = s.replace('fill="#111827" stroke="#1f2937"', f'fill="{PANEL}" stroke="{LINE}"')
    s = s.replace('fill="#07090d"', f'fill="{BG}"').replace('stroke="#141c2b"', 'stroke="#0c160e"')
    s = s.replace('fill="#d1d5db"', f'fill="{INK}"').replace('fill="#64748b"', f'fill="{MUTED}"')
    s = s.replace('<tspan fill="#22d3ee">//</tspan>', f'<tspan fill="{PHOSPHOR}">~$ ls</tspan>')
    s = re.sub(r'rx="1[08]"', 'rx="0"', s)
    # ícones e brilhos de marca viram fósforo: tudo monocromático, como um terminal
    s = re.sub(r'(fill|stroke)="#(?!0a110c|050806|0c160e|1f3a24|d6e6d3|8aa287)[0-9a-fA-F]{6}"', rf'\1="{PHOSPHOR}"', s)
    s = s.replace('fill="#e6edf3"', f'fill="{PHOSPHOR}"').replace('stroke="#e6edf3"', f'stroke="{PHOSPHOR}"')
    # moldura externa discreta, como a borda das janelas do site
    s = re.sub(r'(<rect x="\.5" y="\.5"[^>]*fill="none" stroke=)"#[0-9a-fA-F]{6}"', rf'\1"{LINE}"', s)
    p.write_text(s, encoding="utf-8")
    print(f"{name}: recolorido")


# ---------------------------------------------------------------- cards de projeto
def chips(items: list[str], width: int = 560) -> str:
    """Chips só de texto, quebrando linha dentro de `width` (meia coluna do README)."""
    cw, h, gap, x, y, out = 7.8, 28, 8, 0, 0, []
    for it in items:
        w = round(len(it) * cw + 22)
        if x and x + w > width:
            x, y = 0, y + h + gap
        out.append(f'<g class="c" style="animation-delay:{len(out) * 0.06:.2f}s"><rect x="{x + .5}" y="{y + .5}" width="{w}" height="{h}" fill="{PANEL}" stroke="{LINE}"/>'
                   f'<text class="m" x="{x + 11}" y="{y + 19}" font-size="13" fill="{INK}">{it}</text></g>')
        x += w + gap
    H = y + h + 1
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{H}" viewBox="0 0 {width} {H}" role="img" aria-label="{', '.join(items)}">
<defs><style>.m {{ font-family: {MONO}; }} .c {{ opacity: 0; animation: in .5s ease-out forwards; }} @keyframes in {{ to {{ opacity: 1; }} }}
@media (prefers-reduced-motion: reduce) {{ .c {{ animation: none; opacity: 1; }} }}</style></defs>
{''.join(out)}
</svg>"""


def badge(label: str, live: bool) -> str:
    w, h = round(len(label) * 7.8 + 44), 28
    color = PHOSPHOR if live else MUTED
    dot = (f'<circle cx="16" cy="14" r="4" fill="{PHOSPHOR}"/><circle class="p" cx="16" cy="14" r="4" fill="none" stroke="{PHOSPHOR}"/>'
           if live else f'<circle cx="16" cy="14" r="3.5" fill="none" stroke="{MUTED}" stroke-width="1.5"/>')
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">
<defs><style>.m {{ font-family: {MONO}; }}
.p {{ transform-origin: 16px 14px; animation: p 1.8s ease-out infinite; }} @keyframes p {{ from {{ transform: scale(1); opacity: .9; }} to {{ transform: scale(2.6); opacity: 0; }} }}
@media (prefers-reduced-motion: reduce) {{ .p {{ animation: none; opacity: 0; }} }}</style></defs>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" fill="{BG}" stroke="{color}"/>
{dot}
<text class="m" x="30" y="18.5" font-size="13" fill="{color}">{label}</text>
</svg>"""


# ---------------------------------------------------------------- terminais animados (IA e automação)
AMBER = "#e8c86a"


def esc(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def terminal(path: str, lines: list, step: float = 0.9, hold: float = 4.5) -> str:
    """Janela de terminal cujas linhas aparecem uma a uma e o ciclo recomeça.

    lines: lista de listas de (texto, cor). Uma linha vazia ([]) só dá uma pausa.
    """
    W, BAR, LH, PADX = 580, 36, 23, 18
    H = BAR + 18 + LH * len(lines) + 14
    D = step * len(lines) + hold  # duração do ciclo
    rows, css = [], []
    for i, segs in enumerate(lines):
        if not segs:
            continue
        t = (i + 1) * step / D * 100
        css.append(f"@keyframes l{i} {{ 0%,{t:.1f}% {{ opacity: 0; }} {t + .1:.1f}%,97% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}"
                   f" .l{i} {{ animation: l{i} {D:.1f}s steps(1) infinite; }}")
        spans = "".join(f'<tspan fill="{c}">{esc(tx)}</tspan>' for tx, c in segs)
        rows.append(f'<text class="m l{i}" x="{PADX}" y="{BAR + 23 + i * LH}" font-size="14.5" xml:space="preserve">{spans}</text>')
    dots = "".join(f'<circle cx="{20 + k * 18}" cy="{BAR / 2}" r="5" fill="none" stroke="{LINE}" stroke-width="1.5"/>' for k in range(3))
    tw = len(path) * 7.8
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(path)}">
<defs><style>.m {{ font-family: {MONO}; }}
{chr(10).join(css)}
.cur {{ animation: blink 1.1s steps(1) infinite; }} @keyframes blink {{ 50% {{ opacity: 0; }} }}
@media (prefers-reduced-motion: reduce) {{ text {{ animation: none !important; opacity: 1 !important; }} }}</style>
<pattern id="sl" width="4" height="3" patternUnits="userSpaceOnUse"><rect y="2" width="4" height="1" fill="#000" fill-opacity=".25"/></pattern></defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" fill="{BG}" stroke="{LINE}"/>
<rect x="1" y="1" width="{W - 2}" height="{BAR - 1}" fill="{PANEL}"/>
<line x1="1" y1="{BAR}" x2="{W - 1}" y2="{BAR}" stroke="{LINE}"/>
{dots}
<text class="m" x="84" y="{BAR / 2 + 4.5}" font-size="13" fill="{MUTED}">{esc(path)}</text>
<rect class="cur" x="{84 + tw + 6}" y="{BAR / 2 - 7}" width="7" height="14" fill="{PHOSPHOR}"/>
{chr(10).join(rows)}
<rect x="1" y="{BAR + 1}" width="{W - 2}" height="{H - BAR - 2}" fill="url(#sl)"/>
</svg>"""


G, I, M, A = PHOSPHOR, INK, MUTED, AMBER
TERMINAIS = {
    "term-vetta.svg": ("~/ia/clinica-vetta", [
        [("cliente › ", G), ("oi! quero marcar banho pro Thor", I)],
        [("  n8n  ", A), ("▸ webhook do chat recebe a mensagem", M)],
        [("  n8n  ", A), ("▸ Google Sheets: conversa desse telefone?", M)],
        [("  groq ", A), ("▸ extrai { pet: Thor, serviço: banho, data: ? }", M)],
        [("bot     › ", G), ("Claro! Que dia e horário fica bom?", I)],
        [("cliente › ", G), ("sexta às 10h", I)],
        [("  groq ", A), ("▸ dados completos, data no futuro ✓", M)],
        [("  ✓ ", G), ("agendamento salvo · status ", I), ("Pendente", A)],
        [("  painel ", G), ("▸ equipe aprova → ", M), ("Confirmado", G)],
    ]),
    "term-sql.svg": ("~/ia/sql-terminal-agent", [
        [("Pergunta: ", G), ("quantos acessos tivemos por localização?", I)],
        [],
        [("SQL Sugerido:", M)],
        [("SELECT location, COUNT(*) AS acessos", A)],
        [("FROM access_log GROUP BY location;", A)],
        [("Deseja executar SQL (S/N)? ", G), ("S", I)],
        [("Resultado: ", M), ("resposta em português, só com os dados", I)],
        [("Pergunta: ", G), ("apaga os logs antigos", I)],
        [("✗ Comando bloqueado: DELETE", A), ("  (só leitura)", M)],
    ]),
    "term-blog.svg": ("~/ia/blog-ai", [
        [("$ ", G), ('curl -X POST /posts/draft -d \'{"idea":"..."}\'', I)],
        [("  mastra ", A), ("▸ agente redige título + post em Markdown", M)],
        [("  groq   ", A), ("▸ gpt-oss-120b", M)],
        [("  zod    ", A), ("▸ saída validada { title, content } ✓", M)],
        [("← 201 ", G), ('{ "status": "draft" }', I)],
        [],
        [("$ ", G), ("curl -X PATCH /posts/42/approve", I)],
        [("← 200 ", G), ('{ "status": "approved" }', I)],
        [("  ✓ nada é publicado sem aprovação humana", G)],
    ]),
    "term-devops.svg": ("~/infra/api-devops", [
        [("$ ", G), ("kubectl -n tarefas get pods", I)],
        [("app-6d8f9c-2xk7q    1/1   ", I), ("Running", G)],
        [("app-6d8f9c-9wq4m    1/1   ", I), ("Running", G)],
        [("postgres-0          1/1   ", I), ("Running", G)],
        [("redis-5b7d4-lp2tz   1/1   ", I), ("Running", G)],
        [("  prometheus ", A), ("▸ http_requests_total ▁▂▃▅▆▅▃", M)],
        [("$ ", G), ("curl /simulate/error   ", I), ("# ×300", M)],
        [("⚠ Grafana → Discord: ", A), ("Taxa de erro alta (>10% 5xx)", I)],
        [("  CI ", A), ("▸ smoke test ✓ · imagem publicada no GHCR", M)],
    ]),
}


if __name__ == "__main__":
    write("header.svg", header())
    write("divider-00.svg", divider("00", "Sobre", "cat sobre.md"))
    write("footer.svg", divider("logout", "obrigado pela visita", "exit"))
    write("divider-01.svg", divider("01", "Projetos", "ls ./projetos"))
    write("divider-02.svg", divider("02", "IA e automação", "ls ./ia-e-automacao"))
    write("divider-03.svg", divider("03", "Stack", "cat package.json"))
    write("btn-linkedin.svg", button("linkedin", "linkedin", solid=True))
    write("btn-email.svg", button("email", "e-mail"))
    write("badge-moven.svg", badge("SaaS · em produção", live=True))
    write("badge-devlog.svg", badge("aberto para todos", live=False))
    write("chips-moven.svg", chips(["Next.js", "TypeScript", "Prisma", "PostgreSQL", "WhatsApp Cloud API", "Vercel"]))
    write("chips-devlog.svg", chips(["NestJS", "Next.js", "Python", "Prisma", "PostgreSQL", "GitHub Actions"]))
    rethemestack("stack.svg")
    for name, (path, lines) in TERMINAIS.items():
        write(name, terminal(path, lines))
    write("chips-vetta.svg", chips(["n8n", "Groq", "Google Sheets", "Next.js", "Tailwind"]))
    write("chips-sql.svg", chips(["Node.js", "Vercel AI SDK", "Groq", "Zod", "SQLite"]))
    write("chips-blog.svg", chips(["Node.js", "Mastra", "Groq", "Zod", "PostgreSQL", "Docker"]))
    write("chips-devops.svg", chips(["Docker", "Kubernetes", "Prometheus", "Grafana", "Redis", "GitHub Actions"]))
    write("divider-02.svg", divider("02", "IA e automação", "ls ./ia-e-automacao"))
