#!/usr/bin/env python3
"""Monta o Documento de Projeto (PDF) do projeto 2 a partir dos arquivos do repositório."""
import re, subprocess, sys, html, pathlib, tempfile

REPO = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2])
P2 = REPO / "projeto-2"
BUILD = pathlib.Path(__file__).parent
TMP = pathlib.Path(tempfile.mkdtemp())  # arquivos intermediários (HTML, SVGs ajustados)

def md(text):
    return subprocess.run(["pandoc", "-f", "gfm", "-t", "html"], input=text,
                          capture_output=True, text=True, check=True).stdout

def section(text, start, end=None):
    i = text.index(start)
    j = text.index(end, i + 1) if end else len(text)
    return text[i:j]

def shift(text, n):
    return re.sub(r"^(#+)", lambda m: "#" * min(6, len(m.group(1)) + n), text, flags=re.M)

def drop_h1(text):
    return re.sub(r"^# .*\n", "", text, count=1, flags=re.M)

def strip_rules(text):
    return re.sub(r"^---\s*$", "", text, flags=re.M)

modelagem = (P2 / "modelagem-do-sistema.md").read_text(encoding="utf-8")
specs = (P2 / "casos-de-uso" / "especificacoes.md").read_text(encoding="utf-8")
dic = (P2 / "componentes" / "dicionario.md").read_text(encoding="utf-8")
simb = (P2 / "componentes" / "simbolos.md").read_text(encoding="utf-8")

visao = section(modelagem, "## 1. Visão geral", "## 2. Requisitos")
visao_par = visao.split("\n", 1)[1].strip().strip("-").strip()
requisitos = section(modelagem, "## 2. Requisitos", "## 3. Atores")
atores = section(modelagem, "## 3. Atores", "## 4. Casos de uso")
uc_lista = section(modelagem, "### 4.1 Lista", "### 4.2")
uc_rel = section(modelagem, "### 4.2", "### 4.3")
uc_assoc = section(modelagem, "### 4.3", "## 5.")

def clean(t):
    t = strip_rules(t)
    t = re.sub(r"^> \*\*(Lembrete de notação|Fronteira do sistema):\*\*.*\n", "", t, flags=re.M)
    t = re.sub(r"^#+ .*\n", "", t, count=1, flags=re.M)  # remove o título da seção original
    return t

INTEGRANTES = [
    ("Carlos Antônio Rodrigues Soares", "202009548"),
    ("Gabriel Borges Garcia", "202201691"),
    ("Heitor Gonçalves Costa", "202605510"),
    ("Luis Henrique Oliveira de Jesus", "202603247"),
    ("Rafael Barbosa da Silva", "202302628"),
]

capa_rows = "".join(f"<tr><td>{html.escape(n)}</td><td>{html.escape(m)}</td></tr>" for n, m in INTEGRANTES)

def img(path, cap, cls=""):
    return (f'<figure class="{cls}"><img src="{path.as_uri()}"/>'
            f"<figcaption>{html.escape(cap)}</figcaption></figure>")

uc_dir = P2 / "casos-de-uso"

def svg(path):
    """Cópia do SVG para o PDF: a fonte "Dialog" do Java não existe no navegador e cairia numa
    fonte serifada; troca pela Liberation Sans (mesmas medidas da Arial)."""
    out = TMP / path.name
    out.write_text(path.read_text(encoding="utf-8").replace(
        'font-family="Dialog"', 'font-family="Liberation Sans, Arial, Helvetica, sans-serif"'), encoding="utf-8")
    return out
body = f"""
<section class="capa">
  <div class="inst">Universidade Federal de Goiás<br/>Modelagem de Software</div>
  <div class="meio">
    <div class="sub">Documento de Projeto · Projeto 2</div>
    <h1 class="titulo">Plataforma de Reservas de Viagens e Hotéis</h1>
    <div class="sub2">Diagrama de Casos de Uso e Diagrama de Componentes</div>
  </div>
  <div class="grupo">
    <div class="rot">Tema</div><p>Plataforma de Reservas de Viagens e Hotéis</p>
    <div class="rot">Integrantes</div>
    <table class="int"><thead><tr><th>Nome</th><th>Matrícula</th></tr></thead><tbody>{capa_rows}</tbody></table>
  </div>
  <div class="data">Goiânia, novembro de 2026</div>
</section>

<section class="sumario">
<h2 class="nonum">Sumário</h2>
<ol>
<li>Visão geral do sistema</li>
<li>Casos de uso
  <ol><li>Atores</li><li>Lista de casos de uso e relacionamentos</li><li>Diagramas de casos de uso</li><li>Especificação textual</li></ol></li>
<li>Componentes (projeto arquitetural)
  <ol><li>Diagrama de componentes</li><li>Dicionário de componentes</li></ol></li>
<li>Ferramenta e lista de símbolos</li>
</ol>
</section>

<section class="quebra">
<h2>1. Visão geral do sistema</h2>
{md(visao_par)}
<h3>1.1 Requisitos</h3>
{md(shift(clean(requisitos), 1))}
</section>

<section class="quebra">
<h2>2. Casos de uso</h2>
<h3>2.1 Atores</h3>
{md(shift(clean(atores), 1))}
<h3>2.2 Lista de casos de uso e relacionamentos</h3>
{md(clean(uc_lista))}
<h4>Relacionamentos entre casos de uso</h4>
{md(clean(uc_rel))}
<h4>Associações ator ↔ caso de uso</h4>
{md(clean(uc_assoc))}
</section>

<section class="paisagem">
<h3>2.3 Diagramas de casos de uso</h3>
<p>O diagrama foi dividido em três visões, uma por área funcional da plataforma. A generalização
Cliente → Visitante aparece na primeira visão, e a generalização Parceiro → Hotel Parceiro /
Companhia Aérea Parceira aparece na segunda. Os casos de uso Verificar Disponibilidade e
Autenticar Usuário aparecem em mais de uma visão porque são incluídos por casos de áreas diferentes.</p>
{img(svg(uc_dir / "busca-e-cadastro.svg"), "Figura 1 – Visão Busca e Cadastro", "larga")}
{img(svg(uc_dir / "portal-do-parceiro.svg"), "Figura 2 – Visão Portal do Parceiro", "media")}
</section>
<section class="paisagem">
{img(svg(uc_dir / "reservas-e-pagamento.svg"), "Figura 3 – Visão Reservas e Pagamento", "alta")}
</section>

<section class="quebra specs">
<h3>2.4 Especificação textual</h3>
{md(shift(strip_rules(drop_h1(specs)), 1))}
</section>

<section class="cheia">
<h2>3. Componentes (projeto arquitetural)</h2>
<h3>3.1 Diagrama de componentes</h3>
{img(P2 / "componentes" / "componentes.png", "Figura 4 – Diagrama de componentes", "comp")}
</section>

<section class="quebra dic">
<h3>3.2 Dicionário de componentes</h3>
{md(shift(strip_rules(drop_h1(dic)), 2))}
</section>

<section class="quebra">
<h2>4. Ferramenta e lista de símbolos</h2>
{md(shift(strip_rules(drop_h1(simb)), 1))}
</section>
"""

css = (BUILD / "style.css").read_text(encoding="utf-8")
doc = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"/>
<title>Plataforma de Reservas de Viagens e Hotéis – Documento de Projeto</title>
<style>{css}</style></head><body>{body}</body></html>"""
htmlfile = TMP / "documento.html"
htmlfile.write_text(doc, encoding="utf-8")
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                "--no-pdf-header-footer", f"--print-to-pdf={OUT}", htmlfile.as_uri()],
               check=True, capture_output=True)
print("ok", OUT)
