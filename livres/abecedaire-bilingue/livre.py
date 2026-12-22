"""Génère build/interieur.html, build/couverture.html (puis PDF via rendu.js)."""
import json, pathlib
from dessins import MOTS, svg
ici = pathlib.Path(__file__).parent; cfg = json.loads((ici/"config.json").read_text()); out = ici/"build"; out.mkdir(exist_ok=True)
A = cfg["auteur"]; TF = cfg["titre_fr"]; TE = cfg["titre_en"]; D = {m[0]: m for m in MOTS}
FONT = "".join(f"@font-face{{font-family:Fr;font-weight:{w};src:url(../fonts/Fredoka-{w}.ttf)}}" for w in (500, 700))
BASE = FONT + "*{box-sizing:border-box;margin:0;padding:0}body{font-family:Fr;font-weight:500;color:#000}svg{display:block}"

# ---------- Intérieur : 60 pages, 8,5 x 11 po, noir et blanc, sans fond perdu ----------
def page(html="", cls=""): return f'<section class="{cls}">{html}</section>'
def dessin(m):
    l, a1, fr, a2, en, fn = m
    return page(f'<div class="ltr">{l}{l.lower()}</div><div class="img">{svg(fn)}</div><div class="mots"><div><small>FRANÇAIS</small>{a1} <b>{fr}</b></div><div><small>ENGLISH</small>{a2} <b>{en}</b></div></div>', "d")
p = [page(f'<h1 style="font-size:42pt">{TF}<br>{TE}</h1><h2>Abécédaire bilingue à colorier<br>Bilingual ABC Coloring Book</h2><div class="t">{svg(D["C"][5])}</div><h3>{A}</h3>', "c"),
     page(f'<div class="bas">{TF} / {TE}<br>Abécédaire bilingue à colorier / Bilingual ABC Coloring Book<br><br>© {cfg["annee"]} {A}<br>Tous droits réservés. / All rights reserved.<br><br>Police / Font: Fredoka (SIL Open Font License)</div>'),
     page(f'<h2>Ce livre appartient à<br>This book belongs to</h2><div class="ligne"></div><div class="t">{svg(D["L"][5])}</div><h2>J\'ai <span class="case"></span> ans. / I am <span class="case"></span> years old.</h2>', "c"),
     page('<h2>Pour les grands</h2><p>Dans ce livre, chaque mot commence par la même lettre en français et en anglais. Une seule lettre à retenir, deux mots à découvrir !</p><ul><li>Dites la lettre, puis les deux mots à voix haute.</li><li>Repassez les grandes lettres du doigt, puis coloriez-les.</li><li>Le verso des dessins est blanc. Avec des feutres, glissez une feuille sous la page.</li></ul><h2>For grown-ups</h2><p>In this book, every word starts with the same letter in French and in English. One letter to remember, two words to discover!</p><ul><li>Say the letter, then both words out loud.</li><li>Trace the big letters with a finger, then color them in.</li><li>The back of each drawing is blank. With markers, slip a sheet of paper under the page.</li></ul>', "g")]
for m in MOTS: p += [dessin(m), page()]
p += [page('<h2>Tous mes mots / All my words</h2><div class="liste">' + "".join(f'<div>{svg(m[5])}<span><b>{m[0]}</b> {m[2]}<br>{m[4]}</span></div>' for m in MOTS) + '</div>', "c l"),
      page('<h2>J\'essaie mes couleurs<br>I test my colors</h2><div class="test">' + '<i></i>'*24 + '</div>', "c"),
      page(f'<div class="dip"><h1>Bravo !<br>Well done!</h1><div class="ligne"></div><h2>connaît l\'alphabet en français et en anglais.<br>knows the alphabet in French and English.</h2><div class="t">{svg(D["R"][5])}</div><h2>Date : ____________</h2></div>', "c"), page()]
assert len(p) == 60
css = BASE + """@page{size:8.5in 11in;margin:0}section{width:8.5in;height:11in;padding:.6in .75in;overflow:hidden;break-after:page;position:relative}section:last-child{break-after:auto}
.ltr{font-weight:700;font-size:112pt;line-height:1.35in;height:1.5in;text-align:center;letter-spacing:.12in;color:#fff;-webkit-text-stroke:8pt #000;paint-order:stroke fill}.img{width:6.85in;margin:.2in auto .2in}
.mots{display:flex;justify-content:space-between;text-align:center;font-size:27pt;line-height:1.15}.mots div{width:3.4in;white-space:nowrap}.mots small{display:block;font-size:11pt;letter-spacing:.08em;margin-bottom:.05in}
.c{text-align:center}h1{font-size:50pt;line-height:1.1;margin:.2in 0}h2{font-size:21pt;line-height:1.35;font-weight:500;margin:.15in 0}h3{font-size:18pt}.t{width:5in;margin:.35in auto}
.bas{position:absolute;bottom:.8in;left:.9in;font-size:11pt;line-height:1.5}.ligne{border-bottom:3pt solid #000;height:.8in;width:5.5in;margin:0 auto .3in}.case{display:inline-block;width:.6in;height:.6in;border:3pt solid #000;border-radius:.1in;vertical-align:middle}
.g{padding:1in 1.1in}.g p,.g li{font-size:15pt;line-height:1.5}.g ul{margin:.15in 0 .55in .3in}.g h2{font-weight:700}
.liste{display:grid;grid-template-columns:repeat(4,1fr);gap:.14in .08in;margin-top:.2in}.liste div{display:flex;align-items:center;text-align:left;font-size:10pt;line-height:1.25}.liste svg{width:.74in;flex:none;margin-right:.06in}
.test{display:grid;grid-template-columns:repeat(4,1fr);gap:.3in;margin-top:.4in}.test i{height:1.05in;border:4pt solid #000;border-radius:.25in}.dip{border:5pt solid #000;border-radius:.4in;height:9.8in;padding:.4in}.dip .t{width:3.7in;margin:.15in auto}"""
(out/"interieur.html").write_text(f'<!doctype html><meta charset=utf-8><style>{css}</style>' + "".join(p))

# ---------- Couverture : dos + tranche + face, fond perdu 0,125 po ----------
tranche = len(p)*0.002252; larg = 17 + tranche + .25
im = lambda l, x, y, w, r=0: f'<div class="v" style="left:{x}in;top:{y}in;width:{w}in;transform:rotate({r}deg)">{svg(D[l][5], True)}</div>'
face = .125 + 8.5 + tranche
face_html = '<div class="rond"></div>' + "".join(im(*a) for a in (("G", .45, 8.0, 2.35, -4), ("Z", 5.75, 8.05, 2.25, 4), ("H", .45, 5.05, 1.6, -5), ("F", 6.55, 5.0, 1.5, 6))) + im("C", 2.0, 4.65, 4.5)
dos = "".join(im(l, .75+(i%3)*2.4, 4.5+(i//3)*2.35, 2.1) for i, l in enumerate("ELKTXR"))
cov = f'''<!doctype html><meta charset=utf-8><style>{BASE}@page{{size:{larg:.4f}in 11.25in;margin:0}}html{{background:#35b8b0}}body{{width:{larg:.4f}in;height:11.249in;background:#ffd84d;position:relative;overflow:hidden}}
.v{{position:absolute}}.face{{position:absolute;left:{face:.4f}in;top:.125in;width:8.5in;height:11in}}.dos{{position:absolute;left:.125in;top:.125in;width:8.5in;height:11in}}
.fond{{position:absolute;left:{face:.4f}in;right:0;top:0;bottom:0;background:#35b8b0}}.titre{{position:absolute;top:.4in;width:8.5in;text-align:center;font-weight:700;font-size:64pt;line-height:1.02;color:#fff;-webkit-text-stroke:13pt #14313a;paint-order:stroke fill}}.titre em{{font-style:normal;color:#ffd84d}}
.ten{{position:absolute;top:2.52in;width:8.5in;text-align:center;font-weight:700;font-size:36pt;line-height:1.1;color:#fff}}.st{{position:absolute;top:3.12in;width:8.5in;text-align:center;font-weight:700;font-size:18pt;line-height:1.25;color:#14313a}}.bul{{position:absolute;top:3.85in;left:1.9in;width:4.7in;background:#ff6b6b;color:#fff;border-radius:.4in;text-align:center;font-weight:700;font-size:15pt;padding:.09in}}
.rond{{position:absolute;left:1.75in;top:4.65in;width:5in;height:5in;border-radius:50%;background:#fff3c4}}.aut{{position:absolute;top:10.15in;width:8.5in;text-align:center;font-weight:700;font-size:17pt;color:#14313a}}
.txt{{position:absolute;left:.75in;top:.7in;width:7in;color:#14313a;font-size:16pt;line-height:1.42}}.txt b{{display:block;font-size:25pt;margin-bottom:.06in}}.txt p{{margin-bottom:.22in}}.code{{position:absolute;left:6.1in;top:9.35in;width:2.1in;height:1.3in;background:#fff}}.age{{position:absolute;left:.75in;top:9.6in;font-size:18pt;font-weight:700;color:#14313a}}</style>
<div class="fond"></div><div class="dos"><div class="txt"><b>Une lettre, deux langues !</b><p>Avion et airplane. Chat et cat. Zèbre et zebra. 26 grands dessins à colorier, et chaque mot commence par la même lettre en français et en anglais.</p><b>One letter, two languages!</b><p>26 big, simple drawings to color. Every word starts with the same letter in French and in English.</p></div>{dos}<div class="age">3-5 ans / Ages 3-5<br>Dessins au recto seulement<br>Single-sided drawings</div><div class="code"></div></div>
<div class="face"><div class="titre">L'ABC des<br><em>mots jumeaux</em></div><div class="ten">{TE}</div><div class="st">Abécédaire bilingue à colorier<br>Bilingual ABC Coloring Book</div><div class="bul">Français + English · 3-5 ans / ages 3-5</div>{face_html}<div class="aut">{A}</div></div>'''
(out/"couverture.html").write_text(cov)
(out/"dims.json").write_text(json.dumps({"larg": round(larg, 4)}))
