"""Monta site/index.html (arquivo unico, autocontido) a partir de site/src/index.src.html."""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assets import CSS, JS

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
SRC = os.path.join(ROOT, "docs", "src", "index.src.html")
OUT = os.path.join(ROOT, "docs", "index.html")
IMG = os.path.join(ROOT, "docs", "img")
SQL = os.path.join(ROOT, "sql")

PL = "PLhyf4Hm3tvmim64VUQkS45NjHQ2o56Jb5"
AULAS = {
    19: ("Projeto de Bancos de Dados", "J8XVQMhPKuE", 20, "1vOLXNlwLOB3yOEv8A4ZkS9vZ5j62-su0"),
    20: ("Modelo Entidade-Relacionamento", "VL3jx_MiArI", 21, "1XOxgpatE7GtIKG4aABv1IQ6Ya6yQxJMY"),
    21: ("Modelo ER Estendido (EER)", "cBgbUJGMBx0", 22, "1XPJIfKakFSlgY891fiCF-50llpwqIyFz"),
    22: ("Mapeamento ER-Relacional", "8K2uFDf43s8", 23, "1aPyvROMCFXP0eq2818TZllM4hvH-6ZFN"),
}


def aula_links(n):
    t, yt, idx, sl = AULAS[n]
    return (f'<a href="https://www.youtube.com/watch?v={yt}&list={PL}&index={idx}" target="_blank" rel="noopener">▶ vídeo da Aula {n}</a>'
            f'<a href="https://drive.google.com/file/d/{sl}/view" target="_blank" rel="noopener">📄 slides da Aula {n}</a>')


def fig_html(m):
    name, _, cap = m.group(1).partition("|")
    svg = open(os.path.join(IMG, name + ".svg"), encoding="utf-8").read()
    w = re.search(r'width="([\d.]+)"', svg)
    mw = min(int(float(w.group(1))), 1000) if w else 1000
    svg = re.sub(r'(<svg[^>]*?) width="[\d.]+" height="[\d.]+"', r'\1', svg, count=1)
    svg = svg.replace("<svg ", f'<svg role="img" aria-label="{html.escape(cap)}" style="width:100%;max-width:{mw}px;height:auto" ', 1)
    return f'<figure><div class="fig" title="Clicar para ampliar">{svg}</div><figcaption>{cap}</figcaption></figure>'


def rev_html(m):
    nums = [int(x) for x in m.group(1).split(",")]
    body = m.group(2).strip()
    titulos = " e ".join(f"Aula {n} ({AULAS[n][0]})" for n in nums)
    links = "".join(f'<div class="links">{aula_links(n)}</div>' for n in nums)
    return f'<aside class="rev"><b class="t">Revisando: {titulos}</b><div>{body}</div>{links}</aside>'


def rels_html(m):
    out = []
    for line in m.group(1).strip().splitlines():
        line = line.strip()
        if not line:
            continue
        mm = re.match(r"(\S+)\s*:\s*(.*)", line)
        name, cols = mm.group(1), mm.group(2)
        cs = []
        for c in [x.strip() for x in cols.split(",")]:
            new = c.startswith("!")
            c = c.lstrip("!")
            cls = "nw" if new else ""
            if c.startswith("*+"):
                col, ref = c[2:].split(">")
                cs.append(f'<span class="pk fk {cls}">{col}<small>→{ref}</small></span>')
            elif c.startswith("*"):
                cs.append(f'<span class="pk {cls}">{c[1:]}</span>')
            elif c.startswith("+"):
                col, ref = c[1:].split(">")
                cs.append(f'<span class="fk {cls}">{col}<small>→{ref}</small></span>')
            else:
                cs.append(f'<span class="{cls}">{c}</span>')
        out.append(f'<div class="rb"><div class="nm">{name}</div><div class="cols">{", ".join(cs)}</div></div>')
    return '<div class="rels">' + "".join(out) + "</div>"


def sql_html(m):
    path = os.path.join(SQL, m.group(1))
    if not os.path.exists(path):
        return '<p><em>(arquivo SQL ainda não gerado)</em></p>'
    code = html.escape(open(path, encoding="utf-8").read().rstrip())
    return f'<pre><code>{code}</code></pre>'


def sqlout_html(m):
    path = os.path.join(SQL, "README.md")
    txt = open(path, encoding="utf-8").read()
    blk = re.search(r"## Saídas reais\s+```\n(.*?)```", txt, flags=re.S)
    return f'<pre><code>{html.escape(blk.group(1).rstrip())}</code></pre>' if blk else ""


def build():
    s = open(SRC, encoding="utf-8").read()
    s = re.sub(r"\{\{fig:([^}]+)\}\}", fig_html, s)
    s = re.sub(r'<rev aulas="([\d,]+)">(.*?)</rev>', rev_html, s, flags=re.S)
    s = re.sub(r"<rels>(.*?)</rels>", rels_html, s, flags=re.S)
    s = re.sub(r"\{\{sql:([^}]+)\}\}", sql_html, s)
    s = s.replace("{{sqlout}}", sqlout_html(None))
    s = s.replace("/*CSS*/", CSS).replace("/*JS*/", JS)
    open(OUT, "w", encoding="utf-8").write(s)
    print("ok", OUT, len(s) // 1024, "KB")


if __name__ == "__main__":
    build()
