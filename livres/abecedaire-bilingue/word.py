"""Génère interieur.docx à partir de interieur.pdf."""
import json, pathlib, subprocess
from dessins import MOTS
ici = pathlib.Path(__file__).parent; out = ici/"build"; A = json.loads((ici/"config.json").read_text())
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image

def langue(rpr, code):
    for e in rpr.findall(qn("w:lang")): rpr.remove(e)
    e = OxmlElement("w:lang"); e.set(qn("w:val"), code); rpr.append(e)
def doc(l, h, marge, titre):
    d = Document(); s = d.sections[0]; s.page_width, s.page_height = Inches(l), Inches(h)
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(marge); s.header_distance = s.footer_distance = Inches(.2)
    d.core_properties.title, d.core_properties.author, d.core_properties.language, d.core_properties.comments = titre, A["auteur"], "fr-CA", ""
    d.settings.element.find(qn("w:zoom")).set(qn("w:percent"), "100")
    n = d.styles["Normal"]; n.font.name = "Arial"; n.font.size = Pt(14); n.paragraph_format.space_after = Pt(8)
    langue(n.element.get_or_add_rPr(), "fr-CA")
    for nom, t in (("Title", 30), ("Heading 1", 34)):
        st = d.styles[nom]; st.font.name = "Arial"; st.font.size = Pt(t); st.font.bold = True; st.font.color.rgb = RGBColor(0x14, 0x31, 0x3A)
        st.paragraph_format.alignment = AL.CENTER; st.paragraph_format.space_before = Pt(0); st.paragraph_format.space_after = Pt(10)
        rf = st.element.rPr.rFonts
        for k in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"): rf.attrib.pop(qn("w:" + k), None)
    return d
def image(p, f, larg, alt):
    p.add_run().add_picture(str(f), width=Inches(larg)); p.alignment = AL.CENTER
    x = p._p.findall(".//" + qn("wp:docPr"))[-1]; x.set("descr", alt); x.set("name", alt[:40])
T = f'{A["titre_fr"]} / {A["titre_en"]}'

# Livre broché : les 60 pages du PDF en images 300 ppp, marges de 0,5 po
subprocess.run(["pdftoppm", "-r", "300", "-gray", "-png", ici/"interieur.pdf", out/"pg"], check=True)
d = doc(8.5, 11, .5, T); alts = {5+2*i: f"{m[1]} {m[2]} / {m[3]} {m[4]}" for i, m in enumerate(MOTS)}
for n in range(1, 61):
    p = d.add_paragraph(); f = p.paragraph_format; f.space_after = Pt(0); f.page_break_before = n > 1
    im = Image.open(out/f"pg-{n:02d}.png")
    if im.getextrema()[0] == 255: continue  # page blanche
    q = out/f"c-{n:02d}.png"; im.crop((150, 150, 2400, 3120)).quantize(16).save(q, dpi=(300, 300), optimize=True)
    image(p, q, 7.5, alts.get(n, f"Page {n}"))
d.save(ici/"interieur.docx")
