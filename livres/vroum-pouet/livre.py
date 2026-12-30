"""Génère build/interieur.html et build/couverture.html (puis PDF via rendu.js)."""
import json, pathlib
from vehicules import V_, sol, svg
ici = pathlib.Path(__file__).parent; cfg = json.loads((ici/"config.json").read_text()); out = ici/"build"; out.mkdir(exist_ok=True)
nb = lambda t: t.replace(" !", "\u00a0!")
A, TF, TE, SF, SE = (nb(cfg[k]) for k in ("auteur", "titre_fr", "titre_en", "sous_titre_fr", "sous_titre_en")); D = {v[1]: v[4] for v in V_}
FONT = "".join(f"@font-face{{font-family:Fr;font-weight:{w};src:url(../fonts/Fredoka-{w}.ttf)}}" for w in (500, 700))
BASE = FONT + "*{box-sizing:border-box;margin:0;padding:0}body{font-family:Fr;font-weight:500;color:#000}svg{display:block}"
AGE = "2-5 ans / ages 2-5"

# ---------- Intérieur : 8,5 x 11 po, noir et blanc, sans fond perdu ----------
def page(html="", cls=""): return f'<section class="{cls}">{html}</section>'
def fiche(v):
    fr, en, bf, be, fn = v
    return page(f'<div class="bf">{nb(bf)}</div><div class="be">{be}</div><div class="img">{svg(fn)}</div><div class="nf">{fr}</div><div class="ne">{en}</div>', "s")
p = [page(f'<h1 class="gt">{TF}<br>{TE}</h1><h2>{SF}<br>{SE}</h2><div class="t">{svg(D["a fire truck"])}</div><h3>{A}</h3>', "c"),
     page(f'<div class="bas">{TF} / {TE}<br>{SF} / {SE}<br><br>© {cfg["annee"]} {A}<br>Tous droits réservés. / All rights reserved.<br><br>Police / Font: Fredoka (SIL Open Font License)</div>'),
     page(f'<h2>Ce livre appartient à<br>This book belongs to</h2><div class="ligne"></div><div class="t">{svg(D["a car"])}</div><h2>J\'ai <span class="case"></span> ans. / I am <span class="case"></span> years old.</h2>', "c"),
     page('<h2>Pour les grands</h2><p>Chaque véhicule a son bruit. Criez-le ensemble avant de colorier !</p><ul><li>Lisez le bruit, puis le nom, en français et en anglais.</li><li>Les grosses lettres se colorient aussi.</li><li>Le verso des dessins est blanc. Avec des feutres, glissez une feuille sous la page.</li></ul><h2>For grown-ups</h2><p>Every vehicle has its own sound. Shout it together before you color!</p><ul><li>Read the sound, then the name, in French and in English.</li><li>The big letters can be colored too.</li><li>The back of each drawing is blank. With markers, slip a sheet of paper under the page.</li></ul>', "g")]
for v in V_: p += [fiche(v), page()]
p += [page('<h2 class="b">Je les ai vus en vrai ! / I saw them for real!</h2><h4>Coche la case quand tu en vois un. / Check the box when you see one.</h4><div class="liste">' + "".join(f'<div>{svg(v[4])}<span><b>{v[0].split(" ", 1)[1]}</b><br>{v[1].split(" ", 1)[1]}</span><i></i></div>' for v in V_) + '</div>', "c l"),
      page('<h2>J\'essaie mes couleurs<br>I test my colors</h2><div class="test">' + '<i></i>'*24 + '</div>', "c"),
      page(f'<div class="dip"><h1>Bravo !<br>Well done!</h1><div class="ligne"></div><h2>a colorié 50 véhicules.<br>colored 50 vehicles.</h2><div class="t">{svg(D["a race car"])}</div><h2>Date : ____________</h2></div>', "c"), page()]
assert len(p) == 108  # au-delà, le coût d'impression KDP dépend du nombre de pages
css = BASE + """@page{size:8.5in 11in;margin:0}section{width:8.5in;height:11in;padding:.55in .75in;overflow:hidden;break-after:page;position:relative}section:last-child{break-after:auto}
.s{text-align:center}.bf,.be,.gt{font-weight:700;white-space:nowrap;color:#fff;letter-spacing:.04em;-webkit-text-stroke:7pt #000;paint-order:stroke fill}.bf{font-size:58pt;line-height:1.1}.be{font-size:36pt;line-height:1.2;-webkit-text-stroke-width:5.5pt}.img{width:6.95in;margin:.05in auto 0}.nf{font-weight:700;font-size:30pt;line-height:1.15}.ne{font-size:24pt;line-height:1.2}
.c{text-align:center}h1{font-size:46pt;line-height:1.15;margin:.2in 0}h1.gt{font-size:60pt}h2{font-size:21pt;line-height:1.35;font-weight:500;margin:.15in 0}h3{font-size:18pt}h4{font-size:12pt;font-weight:500}.t{width:4.8in;margin:.25in auto}
.bas{position:absolute;bottom:.8in;left:.9in;font-size:11pt;line-height:1.5}.ligne{border-bottom:3pt solid #000;height:.8in;width:5.5in;margin:0 auto .3in}.case{display:inline-block;width:.6in;height:.6in;border:3pt solid #000;border-radius:.1in;vertical-align:middle}
.g{padding:1in 1.1in}.g p,.g li{font-size:15pt;line-height:1.5}.g ul{margin:.15in 0 .55in .3in}.g h2,.b{font-weight:700}
.l h2{margin:0}.liste{display:grid;grid-template-columns:repeat(4,1fr);gap:.02in .1in;margin-top:.1in}.liste div{display:flex;align-items:center;text-align:left;font-size:7pt;line-height:1.15;height:.66in}.liste svg{width:.62in;flex:none;margin-right:.05in}.liste span{flex:1}.liste i{width:.17in;height:.17in;border:1.5pt solid #000;border-radius:.03in;flex:none}
.test{display:grid;grid-template-columns:repeat(4,1fr);gap:.3in;margin-top:.4in}.test i{height:1.05in;border:4pt solid #000;border-radius:.25in}.dip{border:5pt solid #000;border-radius:.4in;height:9.8in;padding:.4in}.dip .t{width:3.7in;margin:.05in auto}"""
(out/"interieur.html").write_text(f'<!doctype html><html lang="fr"><meta charset=utf-8><title>{TF}</title><style>{css}</style>' + "".join(p))

# ---------- Couverture : dos + tranche + face, fond perdu 0,125 po ----------
tranche = len(p)*0.002252; larg = 17 + tranche + .25; face = .125 + 8.5 + tranche; encre = "#16244d"
sans_sol = lambda n: svg(D[n], True).replace(sol(), "").replace(sol(500), "")
dos = "".join(f'<div class="v" style="left:{.7+(i%3)*2.42}in;top:{4.3+(i//3)*2.42}in;width:2.25in">{svg(D[n], True)}</div>' for i, n in enumerate(("a rocket", "a steam train", "a tractor", "a race car", "a monster truck", "a submarine")))
cov = f'''<!doctype html><html lang="fr"><meta charset=utf-8><title>{TF}</title><style>{BASE}@page{{size:{larg:.4f}in 11.25in;margin:0}}html{{background:#35b6f2}}body{{width:{larg:.4f}in;height:11.249in;background:#ffd84d;position:relative;overflow:hidden;color:{encre}}}
.v{{position:absolute}}.dos .v svg{{background:#fff;border-radius:.18in}}.face,.dos{{position:absolute;top:.125in;width:8.5in;height:11in}}.face{{left:{face:.4f}in}}.dos{{left:.125in}}.fond{{position:absolute;left:{face:.4f}in;right:0;top:0;bottom:0;background:#35b6f2}}
.route{{position:absolute;left:{face:.4f}in;right:0;bottom:0;height:2.2in;background:#4a5468;border-top:.09in solid #000}}.face .x{{position:absolute;text-align:center;font-weight:700;width:8.5in}}
.titre{{top:.42in;font-size:104pt;line-height:.95;color:#ffd84d;-webkit-text-stroke:22pt {encre};paint-order:stroke fill}}.ten{{top:3.4in;font-size:50pt;line-height:1.1;color:#fff;-webkit-text-stroke:14pt {encre};paint-order:stroke fill}}
.face .bul{{top:4.4in;left:.75in;width:7in;background:#e0303a;color:#fff;border-radius:.4in;font-size:20pt;line-height:1.2;padding:.1in}}.aut{{top:10.1in;font-size:20pt;color:#fff}}.face .bas2{{top:9.62in;font-size:17pt;color:#ffd84d}}
.txt{{position:absolute;left:.7in;top:.55in;width:7.1in;font-size:15.5pt;line-height:1.38}}.txt b{{display:block;font-size:25pt}}.txt p{{margin-bottom:.16in}}.code{{position:absolute;left:6.1in;top:9.4in;width:2.1in;height:1.3in;background:#fff}}.age{{position:absolute;left:.7in;top:9.5in;font-size:17pt;font-weight:700}}</style>
<div class="fond"></div><div class="route"></div><div class="dos"><div class="txt"><b>Pin-pon ! Tchou tchou ! Scrountch !</b><p>50 véhicules tout simples à colorier, et 50 bruits à crier ! Gros traits, grands dessins et grosses lettres : parfait pour les petites mains.</p><b>Wee-oo! Choo choo! Scoop!</b><p>50 simple vehicles to color and 50 sounds to shout! Thick lines, big pictures and big letters for little hands. Every page in French and English.</p></div>{dos}<div class="age">{AGE}<br>Dessins au recto seulement<br>Single-sided drawings</div><div class="code"></div></div>
<div class="face"><div class="x titre">{TF.replace(" ", "<br>", 1)}</div><div class="x ten">{TE}</div><div class="x bul">{SF}<br>{SE}</div>
<div class="v" style="left:3.75in;top:5.32in;width:4.35in">{sans_sol("an excavator")}</div><div class="v" style="left:.35in;top:5.3in;width:4.9in">{sans_sol("a fire truck")}</div>
<div class="x bas2">Français + English · {AGE}</div><div class="x aut">{A}</div></div>'''
(out/"couverture.html").write_text(cov); (out/"dims.json").write_text(json.dumps({"larg": round(larg, 4)}))
