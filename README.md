# Férias em grupo: do enunciado ao esquema relacional

Playbook de revisão da Unidade IV de Bancos de Dados I (IComp/UFAM): um exercício de modelagem resolvido do começo ao fim, com a notação de Elmasri & Navathe usada nas Aulas 19 a 22.

**Página:** https://altigran.github.io/bd-playbook-ferias-em-grupo/

O percurso: requisitos → esquema ER → esquema EER → esquema relacional (mapeamento em 8 passos) → SQL. Cada etapa traz a caixa "Revisando: Aula X", com os links do vídeo e dos slides, e blocos "tenta antes de virar".

## Conteúdo do repositório

- `docs/index.html`: a página (arquivo único, com figuras e estilo embutidos). É o que o GitHub Pages publica.
- `docs/img/`: as figuras em SVG.
- `sql/`: script de criação (PostgreSQL 16), dados de exemplo, consultas de verificação e a saída real delas.
- `tools/`: gerador das figuras (`figs.py`, `er.py`) e da página (`build.py`).

## Regenerar

```sh
python3 tools/figs.py     # figuras SVG em docs/img
python3 tools/build.py    # monta docs/index.html a partir de docs/src/index.src.html
```
