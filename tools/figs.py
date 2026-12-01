"""Figuras por etapa do playbook (notacao Elmasri & Navathe, como nas Aulas 20-21)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from er import Diagram

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "../docs/img")
which = sys.argv[1:] or None


def fig(name):
    def deco(fn):
        if which and name not in which:
            return fn
        d = Diagram(0, 0)
        fn(d)
        d.save(os.path.join(IMG, name + ".svg"))
        print("ok", name, round(d.W), "x", round(d.H))
        return fn
    return deco


def at(d, owner, x, y, t, kind="normal"):
    a = d.attr(x, y, t, kind)
    d.link(owner, a)
    return a


def composite(d, owner, x, y, t, kids, kind="normal"):
    a = at(d, owner, x, y, t, kind)
    for kx, ky, kt in kids:
        k = d.attr(kx, ky, kt)
        d.link(a, k)
    return a


def perfil(d, owner, x, y, k1, k2):
    """perfil_social: multivalorado composto (rede, usuario)."""
    return composite(d, owner, x, y, "perfil_social", [k1 + ("rede",), k2 + ("usuario",)], "multi")


# ---------------------------------------------------------------- Fig. 1
@fig("fig-participante")
def f1(d):
    P = d.entity(760, 470, "PARTICIPANTE", w=230)
    at(d, P, 520, 290, "id_participante", "key")
    at(d, P, 780, 240, "email")
    at(d, P, 1030, 290, "data_nasc")
    at(d, P, 1090, 470, "idade", "derived")
    at(d, P, 840, 700, "telefone", "multi")
    composite(d, P, 440, 470, "nome_completo", [(190, 380, "nome"), (190, 560, "sobrenome")])
    perfil(d, P, 520, 700, (330, 800), (600, 830))


# ---------------------------------------------------------------- Fig. 2
@fig("fig-part-viagem")
def f2(d):
    P = d.entity(300, 430, "PARTICIPANTE", w=230)
    V = d.entity(1150, 430, "VIAGEM", w=170)
    part = d.rel(725, 300, "PARTICIPA")
    org = d.rel(725, 560, "ORGANIZA")
    d.connect(P, part, "M")
    d.connect(V, part, "N", total=True)
    d.connect(P, org, "M")
    d.connect(V, org, "N", total=True)
    at(d, part, 725, 150, "peso")
    at(d, P, 130, 330, "id_participante", "key")
    at(d, V, 1330, 330, "id_viagem", "key")
    # auto-relacionamento
    conv = d.rel(300, 790, "CONVIDA")
    d.connect(P, conv, "1", ent_pt=(235, 461), role="convidante", card_side=-1)
    d.connect(P, conv, "N", ent_pt=(365, 461), role="convidado", card_side=1)


# ---------------------------------------------------------------- Fig. 3
@fig("fig-viagem-destino")
def f3(d):
    V = d.entity(740, 460, "VIAGEM", w=170)
    DST = d.entity(740, 70, "DESTINO", w=170)
    ORC = d.entity(1480, 460, "ORCAMENTO", w=190)
    ATV = d.entity(740, 870, "ATIVIDADE", w=190, weak=True)
    vai = d.rel(740, 265, "VAI_PARA")
    pos = d.rel(1110, 460, "POSSUI")
    prog = d.rel(740, 665, "PROGRAMA", ident=True, w=190)
    d.connect(V, vai, "N", total=True); d.connect(DST, vai, "1")
    d.connect(V, pos, "1"); d.connect(ORC, pos, "1", total=True)
    d.connect(V, prog, "1"); d.connect(ATV, prog, "N", total=True)
    # destino
    at(d, DST, 440, 40, "id_destino", "key"); at(d, DST, 470, 150, "cidade")
    at(d, DST, 1000, 40, "pais"); at(d, DST, 1000, 150, "moeda")
    perfil(d, DST, 1000, 260, (1180, 190), (1180, 330))
    # viagem
    at(d, V, 400, 380, "id_viagem", "key"); at(d, V, 400, 480, "titulo")
    at(d, V, 440, 580, "data_inicio"); at(d, V, 460, 300, "data_fim")
    perfil(d, V, 1000, 620, (1180, 560), (1180, 700))
    # orcamento
    at(d, ORC, 1480, 320, "id_orcamento", "key")
    at(d, ORC, 1740, 400, "valor_limite"); at(d, ORC, 1740, 520, "data_definicao")
    # atividade (fraca)
    at(d, ATV, 430, 870, "ordem", "partial"); at(d, ATV, 1060, 830, "titulo")
    at(d, ATV, 1060, 920, "local"); at(d, ATV, 740, 1010, "data_hora")


# ---------------------------------------------------------------- Fig. 4
@fig("fig-despesa")
def f4(d):
    P = d.entity(300, 150, "PARTICIPANTE", w=230)
    V = d.entity(1150, 150, "VIAGEM", w=170)
    D = d.entity(720, 650, "DESPESA", w=180)
    paga = d.rel(300, 400, "PAGA")
    div = d.rel(610, 380, "DIVIDE_COM", w=190)
    inc = d.rel(1100, 400, "INCLUI")
    d.connect(P, paga, "1", ent_pt=(260, 181)); d.connect(D, paga, "N", total=True, ent_pt=(655, 619))
    d.connect(P, div, "N", ent_pt=(380, 181)); d.connect(D, div, "M", total=True, ent_pt=(720, 619))
    d.connect(V, inc, "1"); d.connect(D, inc, "N", total=True, ent_pt=(785, 619), card_side=-1)
    at(d, div, 600, 210, "valor_devido")
    at(d, P, 100, 90, "id_participante", "key")
    at(d, V, 1340, 90, "id_viagem", "key")
    at(d, D, 430, 600, "id_despesa", "key"); at(d, D, 450, 720, "descricao")
    at(d, D, 720, 810, "valor"); at(d, D, 1010, 720, "data")
    at(d, D, 1040, 600, "tipo_despesa")


# ---------------------------------------------------------------- Fig. 5
@fig("fig-acerto")
def f5(d):
    P = d.entity(300, 560, "PARTICIPANTE", w=230)
    V = d.entity(1150, 560, "VIAGEM", w=170)
    ac = d.rel(725, 250, "ACERTO")
    d.connect(P, ac, "M", ent_pt=(250, 529), role="devedor", card_side=1, card_off=(-14, -6))
    d.connect(P, ac, "N", ent_pt=(350, 529), role="credor", card_side=-1)
    d.connect(V, ac, "P")
    at(d, ac, 570, 110, "valor"); at(d, ac, 880, 110, "data")
    at(d, P, 130, 660, "id_participante", "key")
    at(d, V, 1330, 660, "id_viagem", "key")


# ---------------------------------------------------------------- Fig. 6
@fig("fig-eer-despesa")
def f6(d):
    D = d.entity(720, 130, "DESPESA", w=180)
    c = d.isa(720, 350, "d")
    H = d.entity(280, 590, "HOSPEDAGEM", w=200)
    T = d.entity(720, 590, "TRANSPORTE", w=200)
    A = d.entity(1160, 590, "ALIMENTACAO", w=210)
    p1 = (D.cx, D.cy + D.h / 2); p2 = c.boundary(*p1)
    d._seg(p1, p2, True)  # total: linha dupla
    d.text(c.cx + 85, 262, "tipo_despesa", italic=True, size=16)
    for s, lab in ((H, "'hospedagem'"), (T, "'transporte'"), (A, "'alimentacao'")):
        q1 = c.boundary(s.cx, s.cy - s.h / 2); q2 = (s.cx, s.cy - s.h / 2)
        q2 = s.boundary(*q1)
        d._seg(q1, q2, False)
        d.subset_mark(q1, q2, at=0.74)
        mx, my = q1[0] + (q2[0] - q1[0]) * 0.40, q1[1] + (q2[1] - q1[1]) * 0.40
        d.text(mx + (-70 if s is H else 70 if s is A else 78), my + 4, lab, italic=True, size=15)
    at(d, D, 420, 60, "id_despesa", "key"); at(d, D, 430, 175, "descricao")
    at(d, D, 1020, 60, "valor"); at(d, D, 1010, 175, "data")
    at(d, D, 720, 10, "tipo_despesa")
    at(d, H, 130, 720, "diarias"); at(d, H, 360, 740, "estabelecimento")
    at(d, T, 560, 740, "trecho_origem"); at(d, T, 860, 740, "trecho_destino"); at(d, T, 710, 830, "meio")
    at(d, A, 1160, 730, "refeicao")


# ---------------------------------------------------------------- Fig. 7
@fig("fig-eer-participante")
def f7(d):
    P = d.entity(720, 130, "PARTICIPANTE", w=230)
    c = d.isa(720, 350, "d")
    M = d.entity(340, 590, "MOTORISTA", w=190)
    N = d.entity(1100, 590, "MENOR", w=150)
    p1 = (P.cx, P.cy + P.h / 2); p2 = c.boundary(*p1)
    d._seg(p1, p2, False)  # parcial: linha simples
    for s in (M, N):
        q1 = c.boundary(s.cx, s.cy - s.h / 2); q2 = s.boundary(*q1)
        d._seg(q1, q2, False)
        d.subset_mark(q1, q2, at=0.74)
    resp = d.rel(1370, 350, "RESPONSAVEL_POR", w=270)
    d.connect(N, resp, "N", ent_pt=(1125, 559), card_side=-1)
    d.connect(P, resp, "1", ent_pt=(835, 130))
    at(d, P, 420, 60, "id_participante", "key")
    at(d, M, 180, 720, "cnh"); at(d, M, 480, 740, "tipo_cnh")
    at(d, N, 1100, 730, "autorizacao")


# ---------------------------------------------------------------- Fig. 8 (categoria)
@fig("fig-categoria")
def f8(d):
    A = d.entity(300, 100, "PARTICIPANTE", w=230)
    B = d.entity(730, 100, "DESTINO", w=170)
    C = d.entity(1130, 100, "VIAGEM", w=170)
    u = d.union_circle(730, 340)
    for s in (A, B, C):
        p1 = s.boundary(u.cx, u.cy); p2 = u.boundary(*p1)
        d._seg(p1, p2, False)
    K = d.entity(730, 590, "PROPRIETARIO", w=230)
    q1 = u.boundary(K.cx, K.cy); q2 = K.boundary(*q1)
    d._seg(q1, q2, True)  # categoria total
    d.subset_mark(q1, q2, at=0.42)
    rel = d.rel(730, 790, "TEM_PERFIL", w=200)
    PF = d.entity(730, 990, "PERFIL_SOCIAL", w=230)
    d.connect(K, rel, "1"); d.connect(PF, rel, "N", total=True)
    at(d, PF, 440, 990, "id_perfil", "key"); at(d, PF, 1020, 990, "rede"); at(d, PF, 730, 1100, "usuario")


# ---------------------------------------------------------------- Extra A: destino como atributo
@fig("fig-destino-atributo")
def fa(d):
    V = d.entity(600, 330, "VIAGEM", w=170)
    at(d, V, 330, 170, "id_viagem", "key"); at(d, V, 600, 130, "titulo")
    at(d, V, 880, 170, "data_inicio"); at(d, V, 920, 330, "data_fim")
    at(d, V, 600, 540, "destino")


# ---------------------------------------------------------------- Extra B: tres binarios no lugar do ternario
@fig("fig-binarios")
def fb(d):
    P = d.entity(380, 250, "PARTICIPANTE", w=230)
    V = d.entity(1100, 250, "VIAGEM", w=170)
    ac = d.rel(740, 250, "ACERTA_EM", w=190)
    d.connect(P, ac, "M"); d.connect(V, ac, "N")
    dev = d.rel(380, 560, "DEVE_A")
    d.connect(P, dev, "M", ent_pt=(320, 281), role="devedor", card_side=-1)
    d.connect(P, dev, "N", ent_pt=(440, 281), role="credor", card_side=1)
    at(d, dev, 640, 600, "valor")
    at(d, ac, 740, 110, "valor")


# ---------------------------------------------------------------- Extra C: notacao (min,max)
@fig("fig-minmax")
def fc(d):
    P = d.entity(300, 330, "PARTICIPANTE", w=230)
    V = d.entity(1150, 330, "VIAGEM", w=170)
    D = d.entity(300, 760, "DESPESA", w=180)
    part = d.rel(725, 330, "PARTICIPA")
    paga = d.rel(300, 545, "PAGA")
    d.connect(P, part, "(0,n)", card_off=(22, -24)); d.connect(V, part, "(1,n)", card_off=(0, -8))
    d.connect(P, paga, "(0,n)", card_off=(34, 0)); d.connect(D, paga, "(1,1)", card_off=(34, 0))


# ---------------------------------------------------------------- Extra D: quatro casos de hierarquia
@fig("fig-quatro-casos")
def fd(d):
    def painel(ox, oy, letra, total, titulo):
        S = d.entity(ox + 300, oy + 60, "PARTICIPANTE", w=230)
        c = d.isa(ox + 300, oy + 230, letra)
        p1 = (S.cx, S.cy + S.h / 2); p2 = c.boundary(*p1)
        d._seg(p1, p2, total)
        for sx, nome in ((ox + 90, "MOTORISTA"), (ox + 510, "GUIA")):
            s = d.entity(sx, oy + 400, nome, w=170)
            q1 = c.boundary(s.cx, s.cy - s.h / 2); q2 = s.boundary(*q1)
            d._seg(q1, q2, False); d.subset_mark(q1, q2, at=0.74)
        d.text(ox + 300, oy + 500, titulo, bold=True, size=18)
    painel(0, 0, "d", False, "parcial e disjunta")
    painel(780, 0, "o", False, "parcial e sobreposta")
    painel(0, 640, "d", True, "total e disjunta")
    painel(780, 640, "o", True, "total e sobreposta")


# ---------------------------------------------------------------- Diagrama completo (EER)
@fig("fig-completo")
def fz(d):
    P = d.entity(900, 1150, "PARTICIPANTE", w=230)
    V = d.entity(1950, 1150, "VIAGEM", w=170)
    DST = d.entity(1950, 480, "DESTINO", w=170)
    ORC = d.entity(2700, 1150, "ORCAMENTO", w=190)
    ATV = d.entity(1950, 2000, "ATIVIDADE", w=190, weak=True)
    DSP = d.entity(900, 2050, "DESPESA", w=180)
    MOT = d.entity(250, 900, "MOTORISTA", w=190)
    MEN = d.entity(250, 1400, "MENOR", w=150)
    HOS = d.entity(250, 2450, "HOSPEDAGEM", w=200)
    TRA = d.entity(750, 2450, "TRANSPORTE", w=200)
    ALI = d.entity(1250, 2450, "ALIMENTACAO", w=210)

    # --- relacionamentos entre PARTICIPANTE e VIAGEM
    part = d.rel(1450, 1030, "PARTICIPA"); org = d.rel(1450, 1270, "ORGANIZA")
    d.connect(P, part, "M", ent_pt=(1015, 1130)); d.connect(V, part, "N", total=True, ent_pt=(1865, 1130))
    d.connect(P, org, "M", ent_pt=(1015, 1175)); d.connect(V, org, "N", total=True, ent_pt=(1865, 1175))
    at(d, part, 1450, 880, "peso")
    # --- ACERTO (ternario)
    ac = d.rel(1450, 700, "ACERTO")
    d.connect(P, ac, "M", ent_pt=(915, 1119), role="devedor", card_side=1, card_off=(-12, -6), role_off=(-34, -6))
    d.connect(P, ac, "N", ent_pt=(1005, 1119), role="credor", card_side=-1, role_off=(34, 10))
    d.connect(V, ac, "P", ent_pt=(1900, 1119))
    at(d, ac, 1300, 540, "valor"); at(d, ac, 1600, 540, "data")
    # --- destino, orcamento, atividade
    vai = d.rel(1950, 800, "VAI_PARA"); d.connect(V, vai, "N", total=True); d.connect(DST, vai, "1")
    pos = d.rel(2325, 1150, "POSSUI"); d.connect(V, pos, "1"); d.connect(ORC, pos, "1", total=True)
    prog = d.rel(1950, 1580, "PROGRAMA", ident=True, w=190)
    d.connect(V, prog, "1"); d.connect(ATV, prog, "N", total=True)
    # --- despesa
    inc = d.rel(1450, 1650, "INCLUI"); d.connect(V, inc, "1", ent_pt=(1900, 1181)); d.connect(DSP, inc, "N", total=True, ent_pt=(990, 2030))
    paga = d.rel(800, 1650, "PAGA"); d.connect(P, paga, "1", ent_pt=(870, 1181)); d.connect(DSP, paga, "N", total=True, ent_pt=(850, 2019))
    div = d.rel(1060, 1650, "DIVIDE_COM", w=190); d.connect(P, div, "N", ent_pt=(960, 1181)); d.connect(DSP, div, "M", total=True, ent_pt=(940, 2019))
    at(d, div, 1270, 1730, "valor_devido")
    # --- auto-relacionamento CONVIDA
    conv = d.rel(520, 1700, "CONVIDA")
    d.connect(P, conv, "1", ent_pt=(785, 1174), role="convidante", card_side=-1, role_off=(-30, 0))
    d.connect(P, conv, "N", ent_pt=(850, 1181), role="convidado", card_side=1, role_off=(34, 0))
    # --- hierarquia de PARTICIPANTE
    cP = d.isa(560, 1150, "d")
    p1 = (785, 1128); p2 = cP.boundary(*p1); d._seg(p1, p2, False)
    for s in (MOT, MEN):
        q1 = cP.boundary(s.cx, s.cy); q2 = s.boundary(*q1); d._seg(q1, q2, False); d.subset_mark(q1, q2, at=0.74)
    rp = d.rel(500, 1310, "RESPONSAVEL_POR", w=270)
    d.connect(MEN, rp, "N"); d.connect(P, rp, "1", ent_pt=(785, 1152))
    at(d, MOT, 120, 780, "cnh"); at(d, MOT, 380, 760, "tipo_cnh"); at(d, MEN, 250, 1520, "autorizacao")
    # --- hierarquia de DESPESA
    cD = d.isa(900, 2260, "d")
    p1 = (900, 2050 + 31); p2 = cD.boundary(*p1); d._seg(p1, p2, True)
    d.text(1010, 2180, "tipo_despesa", italic=True, size=16)
    for s in (HOS, TRA, ALI):
        q1 = cD.boundary(s.cx, s.cy - s.h / 2); q2 = s.boundary(*q1); d._seg(q1, q2, False); d.subset_mark(q1, q2, at=0.74)
    at(d, HOS, 130, 2580, "diarias"); at(d, HOS, 370, 2600, "estabelecimento")
    at(d, TRA, 620, 2600, "trecho_origem"); at(d, TRA, 880, 2600, "trecho_destino"); at(d, TRA, 750, 2690, "meio")
    at(d, ALI, 1250, 2590, "refeicao")
    # --- atributos das entidades
    at(d, P, 518, 912, "id_participante", "key"); at(d, P, 636, 786, "data_nasc")
    composite(d, P, 791, 713, "nome_completo", [(584, 503, "nome"), (875, 430, "sobrenome")])
    at(d, P, 963, 704, "email"); at(d, P, 1125, 760, "idade", "derived")
    at(d, P, 1150, 1400, "telefone", "multi")
    perfil(d, P, 1330, 1440, (1230, 1540), (1480, 1540))
    at(d, V, 2100, 890, "id_viagem", "key"); at(d, V, 2290, 874, "titulo"); at(d, V, 2270, 1020, "data_inicio")
    at(d, V, 2180, 1343, "data_fim")
    perfil(d, V, 2090, 1500, (2300, 1560), (2160, 1650))
    at(d, DST, 1700, 380, "id_destino", "key"); at(d, DST, 1950, 290, "cidade"); at(d, DST, 2200, 380, "pais"); at(d, DST, 2220, 480, "moeda")
    perfil(d, DST, 2260, 620, (2470, 560), (2470, 690))
    at(d, ORC, 2700, 960, "id_orcamento", "key"); at(d, ORC, 2950, 1040, "valor_limite"); at(d, ORC, 2950, 1260, "data_definicao")
    at(d, ATV, 1650, 2000, "ordem", "partial"); at(d, ATV, 2250, 1960, "titulo"); at(d, ATV, 2250, 2060, "local"); at(d, ATV, 1950, 2140, "data_hora")
    at(d, DSP, 520, 1960, "id_despesa", "key"); at(d, DSP, 560, 2090, "descricao")
    at(d, DSP, 1250, 2010, "valor"); at(d, DSP, 1260, 2120, "data"); at(d, DSP, 1180, 2230, "tipo_despesa")
