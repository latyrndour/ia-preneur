"""Étape 1 (pages) : écrit build/ebook.html. Étape 2 (epub) : assemble ebook.epub depuis build/ebook/*.jpg."""
import json, pathlib, sys, zipfile, uuid
from html import escape
from dessins import MOTS, svg
ici = pathlib.Path(__file__).parent; cfg = json.loads((ici/"config.json").read_text()); out = ici/"build"
A = cfg["auteur"]; TF, TE = cfg["titre_fr"], cfg["titre_en"]; T = f"{TF} / {TE}"; ST = "Imagier bilingue / Bilingual ABC Picture Book"
W, H = 1200, 1920
D = {m[0]: m for m in MOTS}; FONDS = ["#ffe9a8", "#c9ecff", "#ffd6e4", "#d3f3cb", "#e4d9ff", "#ffdcbf"]
im = lambda l, x, y, w, r=0: f'<div class="v" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)">{svg(D[l][5], True)}</div>'
P = [("cover", f"Couverture : {T}, {A}", f'<div class="ti">L\'ABC des<br><em>mots jumeaux</em></div><div class="ten">{TE}</div><div class="st">Imagier bilingue<br>Bilingual ABC Picture Book</div><div class="rond"></div>{im("H",40,690,270,-5)}{im("F",915,690,250,6)}{im("G",30,1330,390,-4)}{im("Z",800,1350,380,4)}{im("C",220,720,760)}<div class="au">{A}</div>', "#35b8b0"),
     ("p00", f"{T}. {ST}. © {cfg['annee']} {A}. Tous droits réservés. All rights reserved.", f'<div class="tx c" style="top:130px"><b style="font-size:80px">{TF}<br>{TE}</b>Imagier bilingue<br>Bilingual ABC Picture Book</div>{im("L",250,620,700)}<div class="tx c" style="top:1400px;font-size:52px">{A}</div><div class="tx c" style="top:1640px;font-size:34px">© {cfg["annee"]} {A}<br>Tous droits réservés. / All rights reserved.</div>', "#fff3c4"),
     ("p01", "Dans ce livre, chaque mot commence par la même lettre en français et en anglais. In this book, every word starts with the same letter in French and in English.", '<div class="tx" style="top:260px"><b>Pour les grands</b>Dans ce livre, chaque mot commence par la même lettre en français et en anglais.<br><br>Montrez la lettre, puis dites les deux mots ensemble.</div><div class="tx" style="top:1010px"><b>For grown-ups</b>In this book, every word starts with the same letter in French and in English.<br><br>Point to the letter, then say both words together.</div>', "#ffffff")]
for i, (l, a1, fr, a2, en, fn) in enumerate(MOTS):
    P.append((f"l{l.lower()}", f"{l} : {a1} {fr}, {a2} {en}", f'<div class="lt">{l}{l.lower()}</div><div class="carte">{svg(fn, True)}</div><div class="mo"><small>FRANÇAIS</small>{a1} <b>{fr}</b><small style="margin-top:34px">ENGLISH</small>{a2} <b>{en}</b></div>', FONDS[i % 6]))
P.append(("fin", "Tous mes mots, all my words : " + ", ".join(f"{m[2]} / {m[4]}" for m in MOTS), '<div class="tx c" style="top:70px;left:40px;width:1120px"><b>Tous mes mots<br>All my words</b></div><div class="li">' + "".join(f'<div>{svg(m[5], True)}<span>{m[2]}<br>{m[4]}</span></div>' for m in MOTS) + '</div>', "#ffffff"))

if sys.argv[1] == "pages":
    F = "".join(f"@font-face{{font-family:Fr;font-weight:{w};src:url(../fonts/Fredoka-{w}.ttf)}}" for w in (500, 700))
    css = F + f"""*{{box-sizing:border-box;margin:0}}body{{font-family:Fr;font-weight:500;color:#14313a}}svg{{display:block}}section{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}.v{{position:absolute}}
.lt{{position:absolute;top:40px;width:100%;text-align:center;font-weight:700;font-size:250px;line-height:1.15}}.carte{{position:absolute;left:100px;top:360px;width:1000px;height:1000px;padding:40px;background:#fff;border-radius:80px}}
.mo{{position:absolute;top:1405px;width:100%;text-align:center;font-size:112px;line-height:1.1}}.mo small{{display:block;font-size:40px;letter-spacing:.08em}}
.ti{{position:absolute;top:55px;width:100%;text-align:center;font-weight:700;font-size:152px;line-height:1.05;color:#fff;-webkit-text-stroke:36px #14313a;paint-order:stroke fill}}.ti em{{font-style:normal;color:#ffd84d}}.ten{{position:absolute;top:438px;width:100%;text-align:center;font-weight:700;font-size:92px;line-height:1.1;color:#fff}}.st{{position:absolute;top:545px;width:100%;text-align:center;font-weight:700;font-size:46px;line-height:1.2}}
.rond{{position:absolute;left:150px;top:670px;width:900px;height:900px;border-radius:50%;background:#fff3c4}}.au{{position:absolute;top:1790px;width:100%;text-align:center;font-weight:700;font-size:62px}}
.tx{{position:absolute;left:120px;width:960px;font-size:58px;line-height:1.35}}.tx b{{display:block;font-size:92px;line-height:1.15;margin-bottom:30px}}.c{{text-align:center}}
.li{{position:absolute;top:360px;left:40px;width:1120px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px 10px}}.li div{{text-align:center;font-size:33px;line-height:1.1}}.li svg{{width:120px;margin:0 auto 4px}}"""
    (out/"ebook.html").write_text(f"<!doctype html><meta charset=utf-8><style>{css}</style>" + "".join(f'<section id="{n}" style="background:{bg}">{h}</section>' for n, _, h, bg in P))
else:
    uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, T + ST)); int_ = P[1:]
    X = lambda t, corps, head="": f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="fr" xml:lang="fr"><head><title>{escape(t)}</title>{head}</head><body>{corps}</body></html>'
    vp = f'<meta name="viewport" content="width={W}, height={H}"/><style>html,body{{margin:0;padding:0}}img{{display:block;width:{W}px;height:{H}px}}</style>'
    man = "".join(f'<item id="{n}" href="{n}.xhtml" media-type="application/xhtml+xml"/><item id="i-{n}" href="{n}.jpg" media-type="image/jpeg"/>' for n, *_ in int_)
    opf = f'''<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="uid">{uid}</dc:identifier><dc:title>{T}</dc:title><dc:creator>{escape(A)}</dc:creator><dc:language>fr</dc:language><dc:language>en</dc:language><meta property="dcterms:modified">{cfg["annee"]}-12-21T00:00:00Z</meta><meta property="rendition:layout">pre-paginated</meta><meta property="rendition:orientation">portrait</meta><meta property="rendition:spread">none</meta><meta name="cover" content="cover"/><meta name="fixed-layout" content="true"/><meta name="original-resolution" content="{W}x{H}"/><meta name="orientation-lock" content="portrait"/></metadata>
<manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="cover" href="cover.jpg" media-type="image/jpeg" properties="cover-image"/>{man}</manifest><spine>{"".join(f'<itemref idref="{n}"/>' for n, *_ in int_)}</spine></package>'''
    nav = X("Sommaire", '<nav epub:type="toc"><h1>Sommaire</h1><ol>' + "".join(f'<li><a href="{n}.xhtml">{escape(t)}</a></li>' for n, t in [("p00", "Titre"), ("p01", "Pour les grands / For grown-ups")] + [(f"l{m[0].lower()}", f"{m[0]} : {m[2]} / {m[4]}") for m in MOTS] + [("fin", "Tous mes mots / All my words")]) + "</ol></nav>")
    with zipfile.ZipFile(ici/"ebook.epub", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        z.writestr("OEBPS/content.opf", opf); z.writestr("OEBPS/nav.xhtml", nav)
        for n, alt, *_ in P: z.write(out/"ebook"/f"{n}.jpg", f"OEBPS/{n}.jpg")
        for n, alt, *_ in int_: z.writestr(f"OEBPS/{n}.xhtml", X(alt[:60], f'<div><img src="{n}.jpg" alt="{escape(alt)}"/></div>', vp))
    from PIL import Image  # PDF à importer dans Kindle Create pour produire un KPF
    ims = [Image.open(out/"ebook"/f"{n}.jpg").convert("RGB") for n, *_ in int_]
    ims[0].save(ici/"ebook-pour-kindle-create.pdf", save_all=True, append_images=ims[1:], resolution=200, quality=92)
