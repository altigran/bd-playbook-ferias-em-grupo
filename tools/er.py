"""Gerador de diagramas ER/EER na notacao de Elmasri & Navathe (SVG).

Convencoes (iguais as Aulas 20 e 21):
  entidade = retangulo; entidade fraca = retangulo duplo
  relacionamento = losango; identificador = losango duplo
  atributo = elipse; chave = sublinhado; chave parcial = sublinhado tracejado
  multivalorado = elipse dupla; derivado = elipse tracejada; composto = elipses filhas
  participacao total = linha dupla; parcial = linha simples
  razao de cardinalidade = 1, N, M (rotulo junto a entidade)
  EER: circulo d/o, simbolo de subconjunto na linha da subclasse, linha dupla = total
"""
import math

INK = "#1f2937"
FILL_ENT = "#dbeafe"
FILL_REL = "#fef3c7"
FILL_ATT = "#ffffff"
FILL_ISA = "#e9d5ff"
FS = 17


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Shape:
    def __init__(self, kind, cx, cy, w, h, text="", **kw):
        self.kind, self.cx, self.cy, self.w, self.h, self.text = kind, cx, cy, w, h, text
        self.kw = kw

    def boundary(self, tx, ty):
        dx, dy = tx - self.cx, ty - self.cy
        if dx == 0 and dy == 0:
            return self.cx, self.cy
        a, b = self.w / 2, self.h / 2
        if self.kind in ("entity", "weak"):
            t = 1 / max(abs(dx) / a, abs(dy) / b)
        elif self.kind in ("rel", "ident"):
            t = 1 / (abs(dx) / a + abs(dy) / b)
        else:  # ellipse / circle
            t = 1 / math.sqrt((dx / a) ** 2 + (dy / b) ** 2)
        return self.cx + dx * t, self.cy + dy * t


class Diagram:
    def __init__(self, width, height, title=None):
        self.W, self.H = width, height
        self.back, self.mid, self.front = [], [], []
        self.title = title
        self.shapes = []

    # ---- formas -------------------------------------------------------
    def entity(self, cx, cy, text, w=None, h=62, weak=False):
        w = w or max(140, 13 * len(text) + 36)
        s = Shape("weak" if weak else "entity", cx, cy, w, h, text)
        self.shapes.append(s)
        x, y = cx - w / 2, cy - h / 2
        o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{FILL_ENT}" stroke="{INK}" stroke-width="2"/>']
        if weak:
            o.append(f'<rect x="{x+5}" y="{y+5}" width="{w-10}" height="{h-10}" fill="none" stroke="{INK}" stroke-width="2"/>')
        o.append(self._text(cx, cy, text, bold=True))
        self.front.append("".join(o))
        return s

    def rel(self, cx, cy, text, w=None, h=None, ident=False):
        w = w or max(150, 11.5 * len(text) + 84)
        h = h or 92
        s = Shape("ident" if ident else "rel", cx, cy, w, h, text)
        self.shapes.append(s)
        def pts(k):
            return f"{cx},{cy-h/2*k} {cx+w/2*k},{cy} {cx},{cy+h/2*k} {cx-w/2*k},{cy}"
        o = [f'<polygon points="{pts(1)}" fill="{FILL_REL}" stroke="{INK}" stroke-width="2"/>']
        if ident:
            o.append(f'<polygon points="{pts(0.84)}" fill="none" stroke="{INK}" stroke-width="2"/>')
        o.append(self._text(cx, cy, text, bold=True, size=15))
        self.front.append("".join(o))
        return s

    def attr(self, cx, cy, text, kind="normal", w=None, h=44):
        """kind: normal | key | partial | multi | derived"""
        w = w or max(90, 10.4 * len(text) + 46)
        s = Shape("attr", cx, cy, w, h, text, akind=kind)
        self.shapes.append(s)
        stroke_dash = ' stroke-dasharray="6 4"' if kind == "derived" else ""
        o = [f'<ellipse cx="{cx}" cy="{cy}" rx="{w/2}" ry="{h/2}" fill="{FILL_ATT}" stroke="{INK}" stroke-width="1.8"{stroke_dash}/>']
        if kind == "multi":
            o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{w/2-5}" ry="{h/2-5}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
        o.append(self._text(cx, cy, text, underline=("single" if kind == "key" else "dashed" if kind == "partial" else None)))
        self.front.append("".join(o))
        return s

    def isa(self, cx, cy, letter, r=17):
        s = Shape("isa", cx, cy, 2 * r, 2 * r, letter)
        self.shapes.append(s)
        self.front.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{FILL_ISA}" stroke="{INK}" stroke-width="2"/>'
            + self._text(cx, cy, letter, bold=True, size=15))
        return s

    def union_circle(self, cx, cy, r=17):
        s = Shape("isa", cx, cy, 2 * r, 2 * r, "U")
        self.shapes.append(s)
        self.front.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{FILL_ISA}" stroke="{INK}" stroke-width="2"/>'
            + self._text(cx, cy, "U", bold=True, size=16))
        return s

    # ---- linhas -------------------------------------------------------
    def line(self, a, b, double=False, a_pt=None, b_pt=None, dash=False):
        ax, ay = a_pt if a_pt else (a.cx, a.cy)
        bx, by = b_pt if b_pt else (b.cx, b.cy)
        p1 = a.boundary(bx, by) if a else (ax, ay)
        p2 = b.boundary(ax, ay) if b else (bx, by)
        if a_pt:
            p1 = a.boundary(*b_pt) if False else a_pt
        if b_pt:
            p2 = b_pt
        self._seg(p1, p2, double, dash)
        return p1, p2

    def _seg(self, p1, p2, double=False, dash=False):
        (x1, y1), (x2, y2) = p1, p2
        d = ' stroke-dasharray="6 4"' if dash else ""
        if not double:
            self.back.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="1.8"{d}/>')
            return
        L = math.hypot(x2 - x1, y2 - y1) or 1
        nx, ny = -(y2 - y1) / L * 2.6, (x2 - x1) / L * 2.6
        for k in (1, -1):
            self.back.append(
                f'<line x1="{x1+nx*k:.1f}" y1="{y1+ny*k:.1f}" x2="{x2+nx*k:.1f}" y2="{y2+ny*k:.1f}" stroke="{INK}" stroke-width="1.6"/>')

    def connect(self, ent, rel, card=None, total=False, role=None, ent_pt=None, card_side=1, role_off=None, card_off=None):
        """Liga entidade a relacionamento. ent_pt: ponto de ancoragem forcado na entidade."""
        if ent_pt:
            p1 = ent_pt
            p2 = rel.boundary(*ent_pt)
        else:
            p1 = ent.boundary(rel.cx, rel.cy)
            p2 = rel.boundary(ent.cx, ent.cy)
        self._seg(p1, p2, total)
        if card:
            self.label_near(p1, p2, card, 24, 13 * card_side, bold=True, size=19, off=card_off)
        if role:
            self.label_near(p1, p2, role, 0.5, -16 * card_side, italic=True, size=16, frac=True, off=role_off)
        return p1, p2

    def link(self, a, b, a_pt=None, b_pt=None, dash=False):
        """Linha simples (atributo-entidade etc.)."""
        p1 = a_pt or a.boundary(*( b_pt if b_pt else (b.cx, b.cy)))
        p2 = b_pt or b.boundary(*(a_pt if a_pt else (a.cx, a.cy)))
        self._seg(p1, p2, False, dash)
        return p1, p2

    def label_near(self, p1, p2, text, dist, perp, bold=False, italic=False, size=14, frac=False, off=None):
        (x1, y1), (x2, y2) = p1, p2
        L = math.hypot(x2 - x1, y2 - y1) or 1
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        d = dist * L if frac else dist
        x = x1 + ux * d + (-uy) * perp
        y = y1 + uy * d + ux * perp
        if off:
            x, y = x + off[0], y + off[1]
        self.front.append(self._text(x, y, text, bold=bold, italic=italic, size=size, halo=True))

    def text(self, x, y, t, **kw):
        size = kw.get("size", FS)
        self.shapes.append(Shape("text", x, y, 0.6 * size * len(t), size * 1.5, t))
        self.front.append(self._text(x, y, t, halo=True, **kw))

    def subset_mark(self, p_from, p_to, at=0.78, size=12):
        """Simbolo de subconjunto na linha circulo -> subclasse, abertura para a superclasse."""
        (x1, y1), (x2, y2) = p_from, p_to
        L = math.hypot(x2 - x1, y2 - y1) or 1
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        nx, ny = -uy, ux
        cx, cy = x1 + ux * L * at, y1 + uy * L * at
        a = (cx + nx * size, cy + ny * size)
        b = (cx - nx * size, cy - ny * size)
        # arco com bojo na direcao da subclasse (+u): abertura voltada para o circulo
        self.mid.append(
            f'<path d="M {a[0]:.1f} {a[1]:.1f} A {size} {size} 0 0 0 {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.8"/>')

    # ---- texto --------------------------------------------------------
    def _text(self, x, y, t, bold=False, italic=False, size=FS, underline=None, halo=False):
        w = "700" if bold else "400"
        st = "italic" if italic else "normal"
        out = []
        if halo:
            out.append(
                f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" dominant-baseline="central" font-size="{size}" '
                f'font-weight="{w}" font-style="{st}" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round">{esc(t)}</text>')
        out.append(
            f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" dominant-baseline="central" font-size="{size}" '
            f'font-weight="{w}" font-style="{st}" fill="{INK}">{esc(t)}</text>')
        if underline:
            tw = 0.58 * size * len(t)
            ds = ' stroke-dasharray="4 3"' if underline == "dashed" else ""
            out.append(
                f'<line x1="{x-tw/2:.1f}" y1="{y+size*0.60:.1f}" x2="{x+tw/2:.1f}" y2="{y+size*0.60:.1f}" stroke="{INK}" stroke-width="1.5"{ds}/>')
        return "".join(out)

    def svg(self):
        if self.shapes:
            m = 40
            x0 = min(q.cx - q.w / 2 for q in self.shapes) - m
            y0 = min(q.cy - q.h / 2 for q in self.shapes) - m
            x1 = max(q.cx + q.w / 2 for q in self.shapes) + m
            y1 = max(q.cy + q.h / 2 for q in self.shapes) + m
            self.X0, self.Y0, self.W, self.H = x0, y0, x1 - x0, y1 - y0
        else:
            self.X0 = self.Y0 = 0
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{self.X0} {self.Y0} {self.W} {self.H}" width="{self.W}" height="{self.H}" '
                f'font-family="Helvetica, Arial, sans-serif">'
                f'<rect x="{self.X0}" y="{self.Y0}" width="{self.W}" height="{self.H}" fill="#ffffff"/>')
        return head + "".join(self.back) + "".join(self.mid) + "".join(self.front) + "</svg>"

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.svg())
