"""Génère build/interieur.html et build/couverture.html (puis PDF via rendu.js)."""
import json, pathlib
from animaux import A_, heros, ours_, svg
ici = pathlib.Path(__file__).parent; cfg = json.loads((ici/"config.json").read_text()); out = ici/"build"; out.mkdir(exist_ok=True)
nb = lambda t: t.replace(" !", "\u00a0!").replace(" ?", "\u00a0?").replace(" :", "\u00a0:")
A, TF, TE, SF, SE = (nb(cfg[k]) for k in ("auteur", "titre_fr", "titre_en", "sous_titre_fr", "sous_titre_en")); D = {a[1]: a[10] for a in A_}
FONT = "".join(f"@font-face{{font-family:Fr;font-weight:{w};src:url(../fonts/Fredoka-{w}.ttf)}}" for w in (500, 700))
BASE = FONT + "*{box-sizing:border-box;margin:0;padding:0}body{font-family:Fr;font-weight:500;color:#000}svg{display:block}"
AGE = "3-6 ans / ages 3-6"

# ---------- Intérieur : 8,5 x 11 po, noir et blanc, sans fond perdu ----------
def page(html="", cls=""): return f'<section class="{cls}">{html}</section>'
def fiche(a):
    nf, ne, cf, ce, pf, pe, qf, qe, rf, re_, fn = [nb(x) if isinstance(x, str) else x for x in a]
    return page(f'<div class="bf">{cf}</div><div class="be">{ce}</div><div class="img">{svg(fn)}</div><div class="n"><b>{nf}</b> / {ne}</div><div class="ph">{pf}<br>{pe}</div><div class="pr">{qf}<br>{qe}</div><div class="ref">{rf} / {re_}</div>', "s")
p = [page(f'<h1 class="gt">{TF}<br><span>{TE}</span></h1><h2>{SF}<br>{SE}</h2><div class="t">{svg(heros)}</div><h3>{A}</h3>', "c"),
     page(f'<div class="bas">{TF} / {TE}<br>{SF} / {SE}<br><br>© {cfg["annee"]} {A}<br>Tous droits réservés. / All rights reserved.<br><br>Les phrases sont des résumés pour enfants, pas des citations de la Bible.<br>Selon les traductions, le nom d\'un animal ou le numéro d\'un verset peut changer.<br>The sentences are summaries for children, not Bible quotations.<br>Animal names and verse numbers may vary between translations.<br><br>Police / Font: Fredoka (SIL Open Font License)</div>'),
     page(f'<h2>Ce livre appartient à<br>This book belongs to</h2><div class="ligne"></div><div class="t">{svg(D["the lamb"])}</div><h2>J\'ai <span class="case"></span> ans. / I am <span class="case"></span> years old.</h2>', "c"),
     page('<h2>Pour les grands</h2><p>Un animal, un cri, une histoire, une prière : un petit moment à partager.</p><ul><li>Poussez ensemble le cri de l\'animal.</li><li>Lisez son histoire. La référence indique où la trouver dans votre Bible.</li><li>Dites la petite prière, puis « Amen ! »</li><li>Coloriez ! Le verso est blanc. Avec des feutres, glissez une feuille sous la page.</li></ul><h2>For grown-ups</h2><p>One animal, one sound, one story, one prayer: a little moment to share.</p><ul><li>Make the animal\'s sound together.</li><li>Read its story. The reference shows where to find it in your Bible.</li><li>Say the little prayer, then "Amen!"</li><li>Color! The back is blank. With markers, slip a sheet of paper under the page.</li></ul>', "g")]
for a in A_: p += [fiche(a), page()]
p += [page('<h2 class="b">Mes 50 amis de la Bible / My 50 Bible Friends</h2><h4>Coche la case quand tu as fini. / Check the box when you are done.</h4><div class="liste">' + "".join(f'<div>{svg(a[10])}<span><b>{a[0]}</b><br>{a[1]}</span><i></i></div>' for a in A_) + '</div>', "c l"),
      page('<h2 class="b">Ma prière à moi / My Very Own Prayer</h2><h2>Dessine ce qui te fait dire merci.<br>Draw what makes you say thank you.</h2><div class="cadre"></div><h2>Amen !</h2>'.replace(" !", "\u00a0!"), "c"),
      page(f'<div class="dip"><h1>Bravo !<br>Well done!</h1><div class="ligne"></div><h2>a colorié 50 animaux de la Bible.<br>colored 50 Bible animals.</h2><div class="t">{svg(heros)}</div><h2>Date : ____________</h2></div>', "c"), page()]
assert len(p) == 108  # au-delà, le coût d'impression KDP dépend du nombre de pages
css = BASE + """@page{size:8.5in 11in;margin:0}section{width:8.5in;height:11in;padding:.5in .75in;overflow:hidden;break-after:page;position:relative}section:last-child{break-after:auto}
.s{text-align:center}.bf,.be,.gt{font-weight:700;white-space:nowrap;color:#fff;letter-spacing:.04em;-webkit-text-stroke:7pt #000;paint-order:stroke fill}.bf{font-size:52pt;line-height:1.1}.be{font-size:30pt;line-height:1.2;-webkit-text-stroke-width:5pt}.img{width:6.2in;margin:.08in auto .06in}
.n{font-size:19pt;line-height:1.2}.ph{font-size:16.5pt;line-height:1.25;margin-top:.04in}.pr{display:inline-block;font-size:14.5pt;line-height:1.25;border:2.5pt solid #000;border-radius:.3in;padding:.07in .3in;margin-top:.1in}.ref{font-size:11pt;margin-top:.06in}
.c{text-align:center}h1{font-size:46pt;line-height:1.15;margin:.2in 0}h1.gt{font-size:56pt}.gt span{font-size:46pt}h2{font-size:21pt;line-height:1.35;font-weight:500;margin:.15in 0}h3{font-size:18pt}h4{font-size:12pt;font-weight:500}.t{width:4.8in;margin:.25in auto}
.bas{position:absolute;bottom:.8in;left:.9in;font-size:11pt;line-height:1.5}.ligne{border-bottom:3pt solid #000;height:.8in;width:5.5in;margin:0 auto .3in}.case{display:inline-block;width:.6in;height:.6in;border:3pt solid #000;border-radius:.1in;vertical-align:middle}
.g{padding:.9in 1.1in}.g p,.g li{font-size:15pt;line-height:1.45}.g ul{margin:.15in 0 .45in .3in}.g h2,.b{font-weight:700}
.l h2{margin:0}.liste{display:grid;grid-template-columns:repeat(4,1fr);gap:.02in .1in;margin-top:.1in}.liste div{display:flex;align-items:center;text-align:left;font-size:7pt;line-height:1.15;height:.68in}.liste svg{width:.64in;flex:none;margin-right:.05in}.liste span{flex:1}.liste i{width:.17in;height:.17in;border:1.5pt solid #000;border-radius:.03in;flex:none}
.cadre{border:5pt solid #000;border-radius:.4in;height:6.6in;margin:.2in 0}.dip{border:5pt solid #000;border-radius:.4in;height:9.8in;padding:.4in}.dip .t{width:3.7in;margin:.05in auto}"""
(out/"interieur.html").write_text(f'<!doctype html><html lang="fr"><meta charset=utf-8><title>{TF}</title><style>{css}</style>' + "".join(p))

# ---------- Couverture : dos + tranche + face, fond perdu 0,125 po ----------
tranche = len(p)*0.002252; larg = 17 + tranche + .25; face = .125 + 8.5 + tranche; encre = "#2b1d55"
dos = "".join(f'<div class="v" style="left:{.7+(i%3)*2.42}in;top:{4.3+(i//3)*2.42}in;width:2.25in">{svg(D[n], True)}</div>' for i, n in enumerate(("the monkey", "the camel", "the hippo", "the fox", "the snake", "the peacock")))
cov = f'''<!doctype html><html lang="fr"><meta charset=utf-8><title>{TF}</title><style>{BASE}@page{{size:{larg:.4f}in 11.25in;margin:0}}html{{background:#ffc93c}}body{{width:{larg:.4f}in;height:11.249in;background:#d9f2ff;position:relative;overflow:hidden;color:{encre}}}
.v{{position:absolute}}.dos .v svg{{background:#fff;border-radius:.18in}}.face,.dos{{position:absolute;top:.125in;width:8.5in;height:11in}}.face{{left:{face:.4f}in}}.dos{{left:.125in}}.fond{{position:absolute;left:{face:.4f}in;right:0;top:0;bottom:0;background:#ffc93c}}
.pre{{position:absolute;left:{face:.4f}in;right:0;bottom:0;height:2.3in;background:#6cc25a;border-top:.09in solid #000}}.face .x{{position:absolute;text-align:center;font-weight:700;width:8.5in}}
.titre{{top:.4in;font-size:100pt;line-height:.98;color:#fff;-webkit-text-stroke:22pt {encre};paint-order:stroke fill}}.ten{{top:3.4in;font-size:42pt;line-height:1.1;color:#ffe45c;-webkit-text-stroke:13pt {encre};paint-order:stroke fill}}
.face .bul{{top:4.24in;left:.75in;width:7in;background:#d7263d;color:#fff;border-radius:.4in;font-size:20pt;line-height:1.2;padding:.1in}}.aut{{top:10.2in;font-size:20pt;color:#fff}}.face .bas2{{top:9.72in;font-size:17pt;color:#fff}}
.txt{{position:absolute;left:.7in;top:.5in;width:7.1in;font-size:15pt;line-height:1.36}}.txt b{{display:block;font-size:22pt}}.txt p{{margin-bottom:.14in}}.code{{position:absolute;left:6.1in;top:9.4in;width:2.1in;height:1.3in;background:#fff}}.age{{position:absolute;left:.7in;top:9.5in;font-size:17pt;font-weight:700}}</style>
<div class="fond"></div><div class="pre"></div><div class="dos"><div class="txt"><b>Un cri, une histoire, une prière : Amen !</b><p>Qui a parlé à Balaam ? Qui a apporté du pain à Élie ? 50 animaux de la Bible à colorier, chacun avec son cri rigolo, son histoire en une phrase et une petite prière.</p><b>One sound, one story, one prayer: Amen!</b><p>Who talked to Balaam? Who brought bread to Elijah? 50 Bible animals to color, each with a funny sound, a one-sentence story and a little prayer. Every page in French and English.</p></div>{dos}<div class="age">{AGE}<br>Dessins au recto seulement<br>Single-sided drawings</div><div class="code"></div></div>
<div class="face"><div class="x titre">{TF.replace(" ", "<br>", 1)}</div><div class="x ten">{TE}</div><div class="x bul">{SF}<br>{SE}</div>
<div class="v" style="left:4.95in;top:6.62in;width:3.1in">{svg(ours_, True)}</div><div class="v" style="left:1in;top:5.08in;width:4.65in">{svg(heros, True)}</div>
<div class="x bas2">Français + English · {AGE}</div><div class="x aut">{A}</div></div>'''
(out/"couverture.html").write_text(cov); (out/"dims.json").write_text(json.dumps({"larg": round(larg, 4)}))
