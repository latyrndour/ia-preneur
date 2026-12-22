"""Génère build/interieur.html et build/couverture.html (puis PDF via rendu.js)."""
import json, pathlib
from scenes import SCENES, heros, svg
ici = pathlib.Path(__file__).parent; cfg = json.loads((ici/"config.json").read_text()); out = ici/"build"; out.mkdir(exist_ok=True)
A, TF, TE, SF, SE = (cfg[k] for k in ("auteur", "titre_fr", "titre_en", "sous_titre_fr", "sous_titre_en")); D = {s[1]: s[6] for s in SCENES}
FONT = "".join(f"@font-face{{font-family:Fr;font-weight:{w};src:url(../fonts/Fredoka-{w}.ttf)}}" for w in (500, 700))
BASE = FONT + "*{box-sizing:border-box;margin:0;padding:0}body{font-family:Fr;font-weight:500;color:#000}svg{display:block}"

# ---------- Intérieur : 8,5 x 11 po, noir et blanc, sans fond perdu ----------
def page(html="", cls=""): return f'<section class="{cls}">{html}</section>'
def scene(s):
    fr, en, pf, pe, rf, re_, fn = s
    return page(f'<div class="tt">{fr}</div><div class="te">{en}</div><div class="img">{svg(fn)}</div><div class="ph">{pf}</div><div class="pe">{pe}</div><div class="ref">{rf} / {re_}</div>', "s")
p = [page(f'<h1>{TF}<br>{TE}</h1><h2>{SF}<br>{SE}</h2><div class="t">{svg(heros)}</div><h3>{A}</h3>', "c"),
     page(f'<div class="bas">{TF} / {TE}<br>{SF} / {SE}<br><br>© {cfg["annee"]} {A}<br>Tous droits réservés. / All rights reserved.<br><br>Les phrases sont des résumés pour enfants, pas des citations de la Bible.<br>The sentences are summaries for children, not Bible quotations.<br><br>Police / Font: Fredoka (SIL Open Font License)</div>'),
     page(f'<h2>Ce livre appartient à<br>This book belongs to</h2><div class="ligne"></div><div class="t">{svg(D["The Rainbow"])}</div><h2>J\'ai <span class="case"></span> ans. / I am <span class="case"></span> years old.</h2>', "c"),
     page('<h2>Pour les grands</h2><p>24 grandes histoires de la Bible, de la création au tombeau vide, à colorier et à raconter ensemble.</p><ul><li>Lisez la phrase à voix haute, en français puis en anglais.</li><li>La référence en bas de page indique où lire l\'histoire dans votre Bible.</li><li>Le verso des dessins est blanc. Avec des feutres, glissez une feuille sous la page.</li></ul><h2>For grown-ups</h2><p>24 great Bible stories, from creation to the empty tomb, to color and share together.</p><ul><li>Read the sentence out loud, in French, then in English.</li><li>The reference at the bottom shows where to read the story in your Bible.</li><li>The back of each drawing is blank. With markers, slip a sheet of paper under the page.</li></ul>', "g")]
for s in SCENES: p += [scene(s), page()]
p += [page('<h2>Toutes mes histoires / All my stories</h2><div class="liste">' + "".join(f'<div>{svg(s[6])}<span><b>{s[0]}</b><br>{s[1]}<br>{s[4]}</span></div>' for s in SCENES) + '</div>', "c"),
      page('<h2>J\'essaie mes couleurs<br>I test my colors</h2><div class="test">' + '<i></i>'*24 + '</div>', "c"),
      page(f'<div class="dip"><h1>Bravo !<br>Well done!</h1><div class="ligne"></div><h2>a colorié les 24 histoires de l\'Arche.<br>colored all 24 stories of the Ark.</h2><div class="t">{svg(D["Noah\'s Ark"])}</div><h2>Date : ____________</h2></div>', "c"), page()]
assert len(p) % 2 == 0
css = BASE + """@page{size:8.5in 11in;margin:0}section{width:8.5in;height:11in;padding:.55in .75in;overflow:hidden;break-after:page;position:relative}section:last-child{break-after:auto}
.s{text-align:center}.tt{font-weight:700;font-size:36pt;line-height:1.1;white-space:nowrap;color:#fff;letter-spacing:.05em;-webkit-text-stroke:5pt #000;paint-order:stroke fill}.te{font-weight:700;font-size:21pt;line-height:1.2;margin-top:.05in}.img{width:6.95in;margin:.14in auto .16in}
.ph,.pe{font-size:20pt;line-height:1.3}.ref{font-size:12pt;margin-top:.08in}
.c{text-align:center}h1{font-size:46pt;line-height:1.1;margin:.2in 0}h2{font-size:21pt;line-height:1.35;font-weight:500;margin:.15in 0}h3{font-size:18pt}.t{width:5in;margin:.35in auto}
.bas{position:absolute;bottom:.8in;left:.9in;font-size:11pt;line-height:1.5}.ligne{border-bottom:3pt solid #000;height:.8in;width:5.5in;margin:0 auto .3in}.case{display:inline-block;width:.6in;height:.6in;border:3pt solid #000;border-radius:.1in;vertical-align:middle}
.g{padding:1in 1.1in}.g p,.g li{font-size:15pt;line-height:1.5}.g ul{margin:.15in 0 .55in .3in}.g h2{font-weight:700}
.liste{display:grid;grid-template-columns:repeat(3,1fr);gap:.12in .08in;margin-top:.15in}.liste div{display:flex;align-items:center;text-align:left;font-size:9.5pt;line-height:1.25}.liste svg{width:.98in;flex:none;margin-right:.08in}
.test{display:grid;grid-template-columns:repeat(4,1fr);gap:.3in;margin-top:.4in}.test i{height:1.05in;border:4pt solid #000;border-radius:.25in}.dip{border:5pt solid #000;border-radius:.4in;height:9.8in;padding:.4in}.dip .t{width:3.7in;margin:.15in auto}"""
(out/"interieur.html").write_text(f'<!doctype html><html lang="fr"><meta charset=utf-8><title>{TF}</title><style>{css}</style>' + "".join(p))

# ---------- Couverture : dos + tranche + face, fond perdu 0,125 po ----------
tranche = len(p)*0.002252; larg = 17 + tranche + .25; face = .125 + 8.5 + tranche; encre = "#1b2a55"
dos = "".join(f'<div class="v" style="left:{.7+(i%3)*2.42}in;top:{4.35+(i//3)*2.42}in;width:2.25in">{svg(D[n], True)}</div>' for i, n in enumerate(("Baby Moses", "Daniel and the Lions", "The Lost Sheep", "Jonah and the Fish", "Jesus Is Born", "David the Shepherd")))
cov = f'''<!doctype html><html lang="fr"><meta charset=utf-8><title>{TF}</title><style>{BASE}@page{{size:{larg:.4f}in 11.25in;margin:0}}html{{background:#ffd84d}}body{{width:{larg:.4f}in;height:11.249in;background:#fff3c4;position:relative;overflow:hidden;color:{encre}}}
.v{{position:absolute}}.v svg{{background:#fff;border-radius:.18in}}.face,.dos{{position:absolute;top:.125in;width:8.5in;height:11in}}.face{{left:{face:.4f}in}}.dos{{left:.125in}}.fond{{position:absolute;left:{face:.4f}in;right:0;top:0;bottom:0;background:#ffd84d}}
.face>div{{position:absolute;width:8.5in;text-align:center;font-weight:700}}.titre{{top:.6in;font-size:54pt;line-height:1.05;color:#fff;-webkit-text-stroke:12pt {encre};paint-order:stroke fill}}.ten{{top:1.55in;font-size:32pt;line-height:1.1}}.st{{top:2.25in;font-size:18pt;line-height:1.3}}
.face .bul{{top:3.05in;left:1.75in;width:5in;background:#e0483e;color:#fff;border-radius:.4in;font-size:15pt;padding:.09in}}.face .h{{top:2.5in;left:.65in;width:7.2in}}.aut{{top:10.05in;font-size:18pt}}
.txt{{position:absolute;left:.7in;top:.6in;width:7.1in;font-size:16pt;line-height:1.4}}.txt b{{display:block;font-size:24pt}}.txt p{{margin-bottom:.18in}}.code{{position:absolute;left:6.1in;top:9.4in;width:2.1in;height:1.3in;background:#fff}}.age{{position:absolute;left:.7in;top:9.6in;font-size:17pt;font-weight:700}}</style>
<div class="fond"></div><div class="dos"><div class="txt"><b>Monte à bord avec tes crayons !</b><p>24 histoires de la Bible à colorier, de la création au tombeau vide. Une grande image, une phrase simple et la référence pour lire l'histoire ensemble.</p><b>Climb aboard with your crayons!</b><p>24 Bible stories to color, from creation to the empty tomb. One big picture, one simple sentence in French and English.</p></div>{dos}<div class="age">3-6 ans / Ages 3-6<br>Dessins au recto seulement<br>Single-sided drawings</div><div class="code"></div></div>
<div class="face"><div class="titre">{TF}</div><div class="ten">{TE}</div><div class="st">{SF}<br>{SE}</div><div class="bul">Français + English · 3-6 ans / ages 3-6</div><div class="h">{svg(heros, True)}</div><div class="aut">{A}</div></div>'''
(out/"couverture.html").write_text(cov); (out/"dims.json").write_text(json.dumps({"larg": round(larg, 4)}))
