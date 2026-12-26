"""Gera assets/objetos.<língua>.svg: objetos 3D em ASCII, um por projeto, a rodar.

    python gerar.py

Só usa a biblioteca padrão. Para mudar os textos, edita PROJETOS.
"""
import math
from html import escape
from pathlib import Path

FUNDO, TEXTO, CINZA, COR = "#0d1117", "#e6edf3", "#9198a1", "#58a6ff"  # tema escuro do GitHub
FONTE = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
COLS, FILAS, CW, CH = 60, 27, 7, 12
QUADROS, DT, TROCA = 36, 0.15, 9  # quadros por objeto, segundos por quadro, quadros da troca
RAMPA = ":-=+*#%@"  # do mais escuro para o mais claro


def grelha(n):
    return [(i + 0.5) / n for i in range(n)]


def caixa(cx, cy, cz, lx, ly, lz, pinta=lambda face, a, b: 0, n=44):
    """Pontos (posição, normal, tinta) das 6 faces. Tinta: 0 clara, 1 de destaque, 2 vidro, 3 cheia."""
    for a in grelha(n):
        for b in grelha(n):
            u, v = a * 2 - 1, b * 2 - 1
            for s in (-1, 1):
                yield (cx + u * lx, cy + v * ly, cz + s * lz), (0, 0, s), pinta("z", a, b)
                yield (cx + s * lx, cy + v * ly, cz + u * lz), (s, 0, 0), pinta("x", a, b)
                yield (cx + u * lx, cy + s * ly, cz + v * lz), (0, s, 0), pinta("y", a, b)


def esfera(cx, cy, cz, r, pinta=lambda x, y, z: 0, n=70):
    for a in grelha(n):
        for b in grelha(n):
            t, p = math.acos(1 - 2 * a), 2 * math.pi * b
            x, y, z = math.sin(t) * math.cos(p), math.cos(t), math.sin(t) * math.sin(p)
            yield (cx + r * x, cy + r * y, cz + r * z), (x, y, z), pinta(x, y, z)


def virus():
    yield from esfera(0, 0, 0, 0.92)
    for i in range(18):  # espigões repartidos por igual (espiral de Fibonacci)
        y = 1 - 2 * (i + 0.5) / 18
        r, p = math.sqrt(1 - y * y), i * 2.39996
        x, z = r * math.cos(p), r * math.sin(p)
        for k in range(8):
            d = 0.92 + k * 0.05
            yield from esfera(x * d, y * d, z * d, 0.06, lambda *_: 1, 8)
        yield from esfera(x * 1.38, y * 1.38, z * 1.38, 0.15, lambda *_: 1, 14)


def casa():
    def parede(face, a, b):
        if face == "z":
            return 1 if 0.42 < a < 0.58 and b > 0.45 else 2 if (0.12 < a < 0.3 or 0.7 < a < 0.88) and 0.3 < b < 0.65 else 0
        return 2 if face == "x" and 0.3 < a < 0.7 and 0.3 < b < 0.65 else 0

    yield from caixa(0, 0.5, 0, 1.25, 0.6, 0.85, parede)
    yield from caixa(0.75, -0.85, 0.35, 0.13, 0.35, 0.13, n=16)
    n = 1 / math.hypot(1.05, 0.95)
    for a in grelha(70):
        for b in grelha(60):
            for s in (-1, 1):  # duas águas e as empenas
                yield ((a * 2 - 1) * 1.42, -1.05 + b * 0.95, s * b * 1.05), (0, -1.05 * n, s * 0.95 * n), 1
                yield (s * 1.25, -1.05 + b * 0.95, (a * 2 - 1) * b * 0.85), (s, 0, 0), 0


def autocarro():
    def chapa(face, a, b):
        if 0.15 < b < 0.5:
            if face == "z":
                return 2 if (a * 6) % 1 > 0.16 else 0
            if face == "x":
                return 2 if 0.1 < a < 0.9 else 0
        return 1 if face != "y" and 0.6 < b < 0.78 else 0

    yield from caixa(0, 0, 0, 1.6, 0.68, 0.52, chapa, 60)
    for x in (-0.95, 0.95):
        for s in (-1, 1):
            for a in grelha(16):
                for b in grelha(40):
                    p = 2 * math.pi * b
                    yield (x + 0.3 * a * math.cos(p), 0.68 + 0.3 * a * math.sin(p), s * 0.56), (0, 0, s), 3
                    yield (x + 0.3 * math.cos(p), 0.68 + 0.3 * math.sin(p), s * (0.3 + 0.26 * a)), (math.cos(p), math.sin(p), 0), 3


def planeta():
    def terra(x, y, z):
        return 0 if math.sin(3.1 * x + 1) + math.sin(3.7 * y + 2 * z) + math.sin(4.3 * z - x) > 0.35 else 2

    yield from esfera(0, 0, 0, 0.88, terra, 90)
    inc = 0.42
    for a in grelha(420):  # órbita inclinada e o asteroide que a percorre
        p = 2 * math.pi * a
        x, z = 1.62 * math.cos(p), 1.62 * math.sin(p)
        yield (x, x * inc * 0.6, z), None, 1
    yield from esfera(1.62, 1.62 * inc * 0.6, 0, 0.24, lambda *_: 3, 22)


TITULO = {"pt": "Objetos ASCII em 3D a rodar, um por projeto: ", "en": "Rotating 3D ASCII objects, one per project: "}
PROJETOS = [
    (virus, "Python  C#  React", {
        "pt": ("RAT Analyzer", "Triagem de malware:", "análise estática, regras", "YARA e uma VM isolada."),
        "en": ("RAT Analyzer", "Malware triage: static", "analysis, YARA rules and", "an isolated VM."),
    }),
    (casa, "Rust  egui  wgpu", {
        "pt": ("CADBuilder", "Desenho de edifícios em", "planta e em 3D, numa", "app nativa e offline."),
        "en": ("CADBuilder", "Building design in plan", "and in 3D, in a native,", "offline app."),
    }),
    (autocarro, "Python  Kotlin  SQL", {
        "pt": ("Covilhã Desloca", "Rotas de transporte", "público, com um motor", "RAPTOR feito de raiz."),
        "en": ("Covilhã Desloca", "Public transport routes,", "with a RAPTOR engine", "built from scratch."),
    }),
    (planeta, "T-SQL  Python", {
        "pt": ("Asteroides", "Base de dados de objetos", "próximos da Terra, com", "gestão de alertas."),
        "en": ("Asteroids", "Database of near-Earth", "objects, with alert", "management."),
    }),
]


def camara(q, inclina=-0.36):
    """Rotação do quadro q, vista ligeiramente de cima."""
    ang = 0.6 + 2 * math.pi * q / QUADROS
    sa, ca, si, ci = math.sin(ang), math.cos(ang), math.sin(inclina), math.cos(inclina)

    def roda(x, y, z):
        x, z = x * ca + z * sa, z * ca - x * sa
        return x, y * ci + z * si, z * ci - y * si

    return roda


def encaixa(pontos):
    """Maior escala, e centro vertical, com que o objeto cabe na imagem durante a volta toda."""
    vistos = [(abs(x) * 7 / (7 + z), y * 7 / (7 + z)) for q in range(QUADROS) for roda in [camara(q)] for x, y, z in (roda(*p[0]) for p in pontos[::5])]
    cima, baixo = min(y for _, y in vistos), max(y for _, y in vistos)
    return min((COLS / 2 - 1) * CW / CH / max(x for x, _ in vistos), (FILAS - 2) / (baixo - cima)), (cima + baixo) / 2


def desenha(pontos, q, escala, centro):
    """Projeta e resolve a profundidade. Devolve {(coluna, fila): (carácter, destaque)}."""
    roda = camara(q)
    fundo = {}
    for pos, normal, tinta in pontos:
        x, y, z = roda(*pos)
        k = 7 / (7 + z)
        brilho = 0.4
        if normal:
            nx, ny, nz = roda(*normal)
            if nx * x + ny * y + nz * (z + 7) >= 0:
                continue
            brilho = max(0, -0.5 * nx - 0.62 * ny - 0.6 * nz)
        c, f = int(COLS / 2 + x * k * escala * CH / CW), int(FILAS / 2 + (y * k - centro) * escala)
        assert 0 <= c < COLS and 0 <= f < FILAS, "o objeto não cabe na imagem"
        if z < fundo.get((c, f), (9e9,))[0]:
            ch = {2: ".", 3: "@"}.get(tinta) or RAMPA[min(7, int(brilho * 8))]
            fundo[c, f] = (z, ch, tinta == 1)
    return {k: v[1:] for k, v in fundo.items()}


def roda_tudo():
    giros = []
    for forma, *_ in PROJETOS:
        pontos = list(forma())
        encaixe = encaixa(pontos)
        giros.append([desenha(pontos, q, *encaixe) for q in range(QUADROS)])
    return giros


def gera(lingua, giros):
    n = len(PROJETOS)
    total, ciclo = n * QUADROS, n * QUADROS * DT
    s = []
    for i in range(n):
        for q in range(QUADROS):
            novo, velho = giros[i][q], giros[i - 1][q]
            corte = FILAS * (q + 1) // TROCA if q < TROCA else FILAS  # a linha de varrimento desce
            camadas = []
            for destaque in (False, True):
                filas = []
                for f in range(FILAS):
                    fonte = novo if f < corte else velho
                    txt = "".join(fonte[c, f][0] if (c, f) in fonte and fonte[c, f][1] == destaque else " " for c in range(COLS)).rstrip()
                    if txt:
                        filas.append(f'<tspan x="44" y="{20 + f * CH}">{txt}</tspan>')
                camadas.append(f'<text class="{"r" if destaque else "o"}">{"".join(filas)}</text>')
            if corte < FILAS:
                camadas.append(f'<path d="M44 {13 + corte * CH}h420" stroke="{COR}" stroke-width="2"/>')
            # começa no objeto 0 já desenhado: é também o que se vê sem animação
            atraso = ((i * QUADROS + q - TROCA) % total) * DT - ciclo
            base = ' id="b"' if i == 0 and q == TROCA else ""
            s.append(f'<g class="q"{base} style="animation-delay:{atraso:.2f}s">{"".join(camadas)}</g>')
    for i, (_, feito, textos) in enumerate(PROJETOS):
        nome, *desc = textos[lingua]
        atraso = ((i * QUADROS - TROCA // 2) % total) * DT - ciclo
        corpo = f'<text x="490" y="122" class="n">{escape(nome)}</text>'
        corpo += "".join(f'<text x="490" y="{156 + j * 24}" class="d">{escape(l)}</text>' for j, l in enumerate(desc))
        corpo += f'<text x="490" y="242" class="d r">{escape(feito)}</text>'
        s.append(f'<g class="p"{" id=" + chr(34) + "a" + chr(34) if i == 0 else ""} style="animation-delay:{atraso:.2f}s">{corpo}</g>')

    titulo = TITULO[lingua] + ", ".join(p[2][lingua][0] for p in PROJETOS)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 348" width="800" height="348" role="img" aria-label="{titulo}">
<title>{titulo}</title>
<style>
text{{font:{CW / 0.6:.2f}px {FONTE};fill:{TEXTO};white-space:pre}}
.r{{fill:{COR}}}
.o{{fill:{CINZA}}}
.n{{font-size:27px;font-weight:700}}
.d{{font-size:17px}}
.q,.p{{visibility:hidden;animation:q {ciclo:g}s step-end infinite}}
.p{{animation-name:p}}
@keyframes q{{0%{{visibility:visible}}{100 / total:.4f}%{{visibility:hidden}}}}
@keyframes p{{0%{{visibility:visible}}{100 / n:g}%{{visibility:hidden}}}}
@media (prefers-reduced-motion:reduce){{.q,.p{{animation:none}}#a,#b{{visibility:visible}}}}
</style>
<rect width="800" height="348" rx="6" fill="{FUNDO}"/>
<g xml:space="preserve">
{chr(10).join(s)}
</g></svg>
"""


if __name__ == "__main__":
    giros = roda_tudo()
    for lingua in TITULO:
        destino = Path(__file__).parent / "assets" / f"objetos.{lingua}.svg"
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(gera(lingua, giros), encoding="utf-8", newline="\n")
        print(destino, f"{destino.stat().st_size / 1024:.0f} KB")
