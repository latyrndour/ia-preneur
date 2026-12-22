"""24 scènes bibliques vectorielles (repère 600 x 600)."""
from base import *
S1, S2, S3 = "#e8b98f", "#c98d5f", "#a56b43"   # teints
HB, HN, HG = "#6b4226", "#3b2a20", "#e6e6ea"   # cheveux
EAU, SABLE, TERRE, HERBE = "#8fd3ff", "#ffe3a3", "#d9a066", "#9bdc84"

def perso(x, y, k=1, robe=B, peau=S1, chev=HB, barbe=False, voile=None, g="bas", d="bas", ceinture=Y, bandes=None, couronne=False, halo=False, ailes=False):
    """Tête en (0,0), pieds vers y=220. g/d : position du bras gauche/droit à l'écran."""
    bras = {"bas": "M-40 64Q-76 98-66 140", "haut": "M-40 66Q-92 50-96-14", "cote": "M-40 66Q-80 84-112 72", "devant": "M-42 68Q-72 112-20 112"}
    main = {"bas": (-64, 150), "haut": (-97, -26), "cote": (-122, 68), "devant": (-10, 111)}
    T = lambda dd, w, c: f'<path d="{dd}" fill="none" stroke-width="{w+2*W/k:.1f}"/><path d="{dd}" fill="none" stroke="{f(c)}" stroke-width="{w}"/>'
    s = ""
    if ailes: s += M0(P("M-30 60Q-120-40-150 30Q-150 70-120 80Q-140 100-108 120Q-60 150-30 110Z", "#fff"))
    if halo: s += E(0, -74, 40, 11, Y)
    s += M0(E(-26, 214, 24, 13, peau))
    s += P("M-60 0Q-62-62 0-62Q62-62 60 0L68 70Q0 92-68 70Z", voile) if voile else (P("M-54-4Q-58-58 0-58Q58-58 54-4L56 44Q0 60-56 44Z", chev) if chev else "")
    s += P("M-40 46Q0 58 40 46L76 204Q0 224-76 204Z", robe)
    if bandes:
        h = lambda q: 40+(q-46)*36/158
        for i, c in enumerate(bandes):
            a = 60+i*144/len(bandes); b = 60+(i+1)*144/len(bandes)
            s += P(f"M{-h(a):.0f} {a:.0f}Q0 {a+16:.0f} {h(a):.0f} {a:.0f}L{h(b):.0f} {b:.0f}Q0 {b+18:.0f} {-h(b):.0f} {b:.0f}Z", c)
    elif ceinture: s += P("M-54 112Q0 126 54 112L58 130Q0 144-58 130Z", ceinture)
    for cote, sens in ((g, 1), (d, -1)):
        if cote: s += f'<g transform="scale({sens} 1)">' + T(bras[cote], 24, robe) + C(*main[cote], 14, peau) + "</g>"
    s += C(0, 0, 49, peau)
    if barbe: s += P("M-49 2Q-42 26-26 25Q-12 14 0 20Q12 14 26 25Q42 26 49 2Q50 72 0 82Q-50 72-49 2Z", chev if barbe is True else barbe) + P("M-14 34Q0 39 14 34Q12 51 0 51Q-12 51-14 34Z", PK) + L("M-5 7Q0 12 5 7", 5)
    else: s += smile(0, 16, 15) + (M0(E(-31, 12, 8, 6, PK)) if k >= 1 else "")
    s += P("M-50-4Q-54-60 0-60Q54-60 50-4Q26-28 0-28Q-26-28-50-4Z", voile or chev)
    if couronne: s += P("M-42-46L-48-92L-22-70L0-100L22-70L48-92L42-46Q0-58-42-46Z", Y)
    return G(s + D(-17, -6, 7) + D(17, -6, 7), x, y, k)
def M0(s): return s + f'<g transform="scale(-1 1)">{s}</g>'
def baton(x, y1, y2, crosse=True): return T(f"M{x} {y2}L{x} {y1}" + (f"Q{x} {y1-42} {x+24} {y1-40}Q{x+46} {y1-34} {x+38} {y1-10}" if crosse else ""), 9, BR)
def mouton(x, y, k=1, flip=1):
    s = "".join(R(a, 34, 16, 46, 6, "#5b6475") for a in (-38, -14, 12, 34)) + bumps(0, 0, 54, 10, 19, "#fff") + M0("") + E(-62, -14, 27, 33, "#f3d9c4") + E(-92, -22, 15, 8, "#f3d9c4", -25) + E(-36, -26, 15, 8, "#f3d9c4", 25) + D(-71, -16, 6) + D(-53, -16, 6) + smile(-62, 0, 9) + bumps(-62, -44, 14, 6, 8, "#fff")
    return f'<g transform="translate({x} {y}) scale({k*flip} {k})" stroke-width="{W/k:.2f}">{s}</g>'
def colombe(x, y, k=1, flip=1):
    s = P("M-55 4L-122-18L-106 10L-122 38L-55 24Z", "#fff") + P("M-72 12Q-30-38 28-24Q42-62 74-50Q94-40 90-22L110-12L86-4Q70 42 10 46Q-42 46-72 12Z", "#fff") + P("M-20-2Q-70-52-58-116Q18-98 40-10Q10 12-20-2Z", "#e8f4ff") + D(70, -30, 6) + L("M106-12Q128 0 140 26") + leaf(118, -2, .42, -30) + leaf(130, 10, .42, 20) + leaf(138, 24, .4, 60)
    return f'<g transform="translate({x} {y}) scale({k*flip} {k})" stroke-width="{W/k:.2f}">{s}</g>'
def poisson(x, y, k=1, c=O, rot=0): return G(P("M44 0L82-28L82 28Z", c) + P("M-60 0Q-20-44 50 0Q-20 44-60 0Z", c) + D(-34, -5, 6) + L("M-14-19Q0 0-14 19", 5), x, y, k, rot)
def herbe(x, y): return G(L("M-14 0Q-12-20-22-32") + L("M0 0L0-40") + L("M14 0Q12-20 24-32"), x, y)
def fleurette(x, y, c=PK, k=1): return G(L("M0 14L0 40") + "".join(C(17*cos(a), 17*sin(a), 11, c) for a in [i*2*pi/5-pi/2 for i in range(5)]) + C(0, 0, 10, Y), x, y, k)
def lune(x, y, k=1): return G(P("M20-60A62 62 0 1 0 60 28A52 52 0 0 1 20-60Z", Y), x, y, k)
def sol(y, c=HERBE): return P(f"M10 {y}Q150 {y-28} 300 {y}T590 {y-6}L590 590L10 590Z", c)
def mer(y, c=EAU): return P(f"M10 {y}" + "q24-24 48 0t48 0"*6 + "L586 590L10 590Z", c)
def etoile_mages(x, y): return P(f"M{x} {y-70}L{x+13} {y-14}L{x+58} {y}L{x+13} {y+14}L{x} {y+82}L{x-13} {y+14}L{x-58} {y}L{x-13} {y-14}Z", Y) + "".join(L(f"M{x+a*24} {y+b*24}L{x+a*42} {y+b*42}") for a in (-1, 1) for b in (-1, 1))
def bebe(x, y, k=1): return G(E(12, 28, 100, 44, "#fff") + L("M-20 0Q0 40-26 66") + L("M36-12Q56 24 38 68") + C(-68, 8, 38, S1) + L("M-86 6q8 8 16 0") + L("M-62 6q8 8 16 0") + smile(-66, 20, 8) + L("M-68-30q10-14 16-2"), x, y, k)
def flamme(x, y, k=1): return G(P("M0 40Q-34 28-26-10Q-20-30-4-62Q4-40 18-32Q36 6 24 28Q14 40 0 40Z", O) + P("M0 34Q-16 24-10 2Q-2-10 0-24Q16 4 12 22Q8 32 0 34Z", Y), x, y, k)

def creation(): return (P("M300 0", None) + sun(115, 115, 50) + lune(480, 110, 1) + star(300, 70, 30) + star(385, 190, 20) + star(210, 200, 18) + star(65, 300, 24) + star(540, 270, 26) + star(60, 530, 22) + star(545, 530, 28)
  + C(300, 390, 178, B) + P("M160 290Q200 235 260 222Q290 250 262 282Q290 310 250 330Q230 372 192 352Q170 330 132 340Q140 310 160 290Z", GR) + P("M330 330Q380 290 420 320Q466 330 470 390Q440 400 436 440Q410 490 380 470Q372 420 340 408Q310 370 330 330Z", GR) + P("M190 470Q230 440 270 470Q300 500 262 530Q220 530 190 470Z", GR) + P("M345 245Q385 240 410 262Q380 284 350 272Z", GR))
def eden():
    s = sun(80, 80, 32) + sol(490) + P("M255 500Q285 420 262 300L338 300Q315 420 350 500Q300 515 255 500Z", BR) + bumps(300, 195, 165, 12, 48, GR)
    s += "".join(C(x, y, 24, RR) + L(f"M{x} {y-24}q2-12 10-16") + leaf(x+4, y-30, .3, -10) for x, y in ((215, 130), (320, 95), (400, 180), (190, 235), (300, 215), (385, 280)))
    s += T("M232 470Q280 500 345 455Q360 430 330 415Q280 405 262 385Q256 350 310 352Q400 360 420 390", 20, "#c6e86b") + E(438, 392, 34, 23, "#c6e86b", 10) + D(446, 386, 6) + L("M470 400l20 6m0 0l10-6m-10 6l6 9", 5)
    return s + fleurette(90, 490, PK, 1.3) + fleurette(160, 520, V, 1.1) + fleurette(470, 500, RR, 1.2) + fleurette(540, 480, B, 1.3) + herbe(230, 565) + herbe(400, 560)
def tgirafe(x, y, k=1, flip=1):
    s = T("M-10 180L-2 20", 46, Y) + "".join(E(a, b, 11, 14, BR) for a, b in ((-16, 80), (6, 112), (-14, 142))) + T("M-14-28L-20-60", 8, Y) + C(-21, -66, 10, BR) + T("M12-30L12-62", 8, Y) + C(12, -70, 10, BR) + E(-44, -10, 24, 12, Y, 20) + P("M-34 0Q-32-40 10-38Q60-34 84 0Q92 26 60 32Q0 42-22 28Q-34 18-34 0Z", Y) + D(12, -10, 8) + C(68, 6, 3) + L("M50 22Q64 24 76 16", 5)
    return f'<g transform="translate({x} {y}) scale({k*flip} {k})" stroke-width="{W/k:.2f}">{s}</g>'
def televephant(x, y, k=1): return G(M0(P("M-40-30Q-110-70-122 0Q-120 70-50 60Z", GY) + P("M-52-12Q-92-34-98 4Q-94 42-54 36Z", PK)) + C(0, 0, 62, GY) + M0(D(-24, -8, 9)) + P("M-18 18Q-14 70-24 90Q-34 104-50 92Q-62 90-60 106Q-50 126-20 118Q16 106 20 18", GY) + L("M-16 42Q2 50 19 42", 5) + L("M-17 64Q0 72 15 64", 5), x, y, k)
def tlion(x, y, k=1): return G(bumps(0, 0, 72, 12, 21, O) + M0(C(-42, -42, 15, Y)) + C(0, 0, 54, Y) + M0(D(-19, -8, 8)) + P("M-11 8L11 8L0 20Z", BR) + L("M0 20Q-4 34-18 30") + L("M0 20Q4 34 18 30"), x, y, k)
def arche(): return (sun(75, 80, 30) + cloud(490, 70, .8) + tgirafe(395, 130, 1) + tlion(118, 300, .85) + R(185, 235, 170, 140, 0, Y) + P("M160 240L270 150L380 240Z", RR) + R(238, 275, 64, 100, 30, BR) + televephant(472, 285, .75)
  + P("M40 350Q55 350 60 365L540 365Q545 350 560 350Q555 480 440 520L160 520Q45 480 40 350Z", BR) + L("M52 408Q300 425 548 408") + L("M76 455Q300 472 524 455") + "".join(L(f"M{x} {y}l0 {h}") for x, y, h in ((150, 370, 42), (290, 370, 48), (430, 370, 42), (220, 418, 46), (370, 418, 46), (170, 464, 50), (300, 466, 50), (430, 464, 50))) + mer(520))
def arcenciel():
    s = "".join(P(f"M{300-r} 430A{r} {r} 0 0 1 {300+r} 430Z", c) for r, c in ((270, RR), (236, O), (202, Y), (168, GR), (134, B), (100, V))) + P("M234 430A66 66 0 0 1 366 430Z", "#fff")
    return s + cloud(104, 425, 1) + cloud(498, 425, 1) + cloud(185, 450, .8) + cloud(415, 450, .8) + colombe(290, 100, .65) + mer(505) + "".join(poisson(x, 550, .5, c) for x, c in ((130, O), (330, PK), (500, Y)))
def abraham(): return ("".join(star(x, y, r, rot=t) for x, y, r, t in ((60, 70, 24, 0), (150, 45, 18, .2), (240, 85, 26, 0), (330, 40, 20, .3), (420, 85, 22, 0), (105, 160, 18, .1), (320, 150, 18, 0), (400, 175, 20, .2), (560, 190, 18, 0), (45, 240, 20, 0), (275, 215, 16, .2))) + lune(515, 90, .85)
  + sol(480, SABLE) + P("M300 500L440 235L580 500Z", O) + P("M395 500L440 235L485 500Z", BR) + L("M440 235L428 205") + L("M440 235L454 205") + L("M370 368L350 500") + L("M510 368L530 500") + perso(175, 290, 1.12, V, S2, HG, True, voile="#fff", g="haut", d="cote") + herbe(60, 560) + herbe(330, 565))
def echelle():
    s = star(70, 70, 24) + star(170, 130, 18) + star(80, 230, 22) + star(560, 330, 22) + star(500, 440, 18) + sol(500)
    s += "".join(T(f"M{232+i*27.4:.0f} {470-i*44}L{303+i*27.4:.0f} {490-i*44}", 9, Y) for i in range(9)) + T("M205 505L460 95", 12, BR) + T("M288 520L545 120", 12, BR)
    s += cloud(468, 110, 1.4) + G(perso(0, 0, 1, "#fff", S1, Y, halo=True, ailes=True, ceinture=Y, g="devant", d="devant"), 385, 215, .82)
    dort = P("M150 500Q190 440 330 455Q430 465 440 520Q440 555 380 555L150 555Z", RR) + L("M240 455Q225 510 250 555") + L("M330 456Q320 510 345 555") + R(50, 520, 130, 45, 20, GY) + C(120, 490, 46, S2) + P("M74 486Q70 440 120 438Q168 440 166 484Q140 462 74 486Z", HN) + L("M92 496q10 9 20 0") + L("M128 496q10 9 20 0") + smile(120, 512, 9)
    return s + dort
def joseph(): return (sun(90, 100, 38) + cloud(500, 100, .9) + sol(505) + perso(300, 180, 1.65, O, S2, HB, bandes=[RR, Y, GR, B, V, PK], g="cote", d="cote") + mouton(80, 480, .8, -1) + mouton(530, 480, .8))
def moisebebe():
    j = "".join(T(f"M{x} 470Q{x+a} 330 {x+a} {y}", 8, GR) + E(x+a, y-18, 13, 38, BR) for x, a, y in ((45, 8, 190), (95, -4, 260), (140, 6, 160), (470, -6, 170), (520, 6, 240), (560, -2, 150)))
    return sun(300, 90, 38) + j + mer(400) + P("M130 370Q300 420 470 370Q465 510 390 520L210 520Q135 510 130 370Z", BR) + "".join(L(f"M{140+i*8} {410+i*34}Q300 {452+i*34} {460-i*8} {410+i*34}") for i in range(3)) + "".join(L(f"M{x} {y}L{x+(300-x)*.1:.0f} 516") for x, y in ((205, 392), (268, 398), (332, 398), (395, 392))) + bebe(302, 335, 1.15) + P("M120 365Q300 418 480 365L476 392Q300 446 124 392Z", Y) + waves(555, 60, 4) + poisson(520, 520, .5, PK)
def buisson(): return (P("M10 480Q200 300 330 420Q450 300 590 460L590 590L10 590Z", SABLE) + sol(520, TERRE) + bumps(420, 380, 105, 11, 33, GR) + "".join(flamme(x, y, k) for x, y, k in ((330, 290, 1.1), (420, 235, 1.5), (508, 290, 1.1), (365, 375, .95), (425, 350, 1.1), (485, 385, .95), (425, 445, .8))) + R(405, 475, 30, 60, 4, BR)
  + baton(68, 300, 545) + perso(165, 265, 1.2, RR, S2, HN, True, voile="#fff1d6", g="cote", d="haut") + G(E(0, 0, 26, 11, BR) + L("M-14-3Q0-20 12-3"), 300, 560) + G(E(0, 0, 26, 11, BR) + L("M-14-3Q0-20 12-3"), 365, 572) + sun(80, 90, 34) + cloud(230, 80, .8))
def merrouge():
    m = P("M10 90Q40 50 80 80Q70 110 100 115Q140 75 180 110Q165 135 195 150Q225 140 232 170Q200 260 210 360Q205 480 150 590L10 590Z", B) + L("M40 160Q80 130 110 165T175 210") + L("M35 260Q75 235 105 265T180 300") + L("M35 360Q70 335 100 365T175 400") + L("M35 460Q65 440 95 465T150 490")
    return sun(300, 75, 36) + P("M150 590Q205 480 210 360L390 360Q395 480 450 590Z", SABLE) + M(m) + poisson(95, 315, .6, O) + poisson(505, 415, .6, Y, 180) + poisson(85, 520, .55, PK) + poisson(515, 215, .55, RR, 180) + baton(382, 180, 470, False) + perso(300, 250, 1.1, RR, S2, HG, True, voile="#fff1d6", g="haut", d="cote") + C(230, 560, 8, GY) + C(370, 550, 9, GY) + C(300, 572, 7, GY)
def tables():
    def rom(s, x, y):
        o = ""; w = {"I": 14, "V": 26, "X": 26}; x -= sum(w[c] for c in s)/2
        for c in s:
            o += {"I": L(f"M{x+7} {y-16}l0 32"), "V": L(f"M{x+2} {y-16}l11 32l11-32"), "X": L(f"M{x+2} {y-16}l22 32") + L(f"M{x+24} {y-16}l-22 32")}[c]; x += w[c]
        return o
    s = P("M10 560L130 330L215 420L300 260L395 420L480 320L590 560L590 590L10 590Z", V) + "".join(L(f"M{300+230*cos(a):.0f} {270+230*sin(a):.0f}L{300+275*cos(a):.0f} {270+275*sin(a):.0f}") for a in [-pi+i*pi/8 for i in range(9)])
    for k, t in ((0, ("I", "II", "III", "IV", "V")), (1, ("VI", "VII", "VIII", "IX", "X"))):
        x = 125+k*180; s += P(f"M{x} 500L{x} 200Q{x} 110 {x+85} 110Q{x+170} 110 {x+170} 200L{x+170} 500Z", GY)
        s += "".join(rom(n, x+85, 185+i*66) for i, n in enumerate(t))
    return s + cloud(100, 520, 1.1) + cloud(300, 545, 1.2) + cloud(500, 520, 1.1)
def jericho():
    s = sun(300, 70, 30) + R(90, 190, 420, 230, 0, SABLE) + "".join(L(f"M90 {y}L510 {y}") for y in (236, 282, 328, 374)) + "".join(L(f"M{x+(30 if i%2 else 0)} {190+i*46}l0 46") for i in range(5) for x in range(150, 480, 60))
    s += "".join(R(x, 162, 34, 30, 0, SABLE) for x in (140, 200, 260, 320, 380, 440)) + M(R(40, 130, 90, 290, 0, O) + "".join(R(x, 98, 24, 34, 0, O) for x in (38, 73, 108)) + R(68, 180, 34, 54, 17, "#fff")) + P("M250 420L250 330Q300 270 350 330L350 420Z", BR) + L("M300 300L300 420")
    s += P("M200 200l18 40l-20 26l22 34l-14 40", None, 'fill-opacity="0"') + P("M405 200l-16 36l20 30l-20 36l12 36", None, 'fill-opacity="0"') + sol(440)
    cor = lambda x, y, f: f'<g transform="translate({x} {y}) scale({f} 1)">' + P("M0 0Q50 4 78-44L112-22Q76 34 2 14Z", Y) + "</g>" + L(f"M{x+f*122} {y-52}l{f*18}-14") + L(f"M{x+f*130} {y-30}l{f*24}-2") + L(f"M{x+f*122} {y-8}l{f*18} 10")
    return s + perso(130, 400, .8, B, S2, HB, voile="#fff", g="bas", d=None) + cor(145, 416, 1) + T("M160 455Q200 460 205 432", 18, B) + C(206, 426, 11, S2) + perso(470, 400, .8, GR, S3, HN, voile="#fff1d6", g=None, d="bas") + cor(455, 416, -1) + T("M440 455Q400 460 395 432", 18, GR) + C(394, 426, 11, S3)
def berger():
    harpe = P("M0 120Q-22 40 10-30Q40-62 70-34Q100-10 118-28L128-8Q100 22 62-6Q40-20 26 0Q4 50 26 104L112 60L120 78L24 134Z", Y) + "".join(L(f"M{x} {a}L{x} {b}", 4) for x, a, b in ((44, -6, 92), (62, 6, 84), (80, 14, 74), (97, 16, 66)))
    n = lambda x, y: G(E(0, 0, 13, 10, "#5b6475", -20) + L("M11-3L11-48Q30-40 28-24"), x, y)
    return sun(90, 90, 36) + cloud(240, 80, .7) + sol(430) + perso(270, 215, 1.35, GR, S1, HB, g="bas", d=None, ceinture=BR) + G(harpe, 318, 285, 1.15) + T("M322 305Q352 350 380 352", 28, GR) + C(392, 350, 17, S1) + n(440, 200) + n(500, 150) + n(540, 230) + mouton(110, 470, 1, -1) + mouton(500, 510, .95) + fleurette(200, 520, PK) + fleurette(390, 520, V) + herbe(40, 570)
def goliath():
    g = perso(0, 0, 1, GY, S2, HN, True, g="cote", d="cote", ceinture=BR) + P("M-54-8Q-56-72 0-76Q56-72 54-8L36-8Q30-32 0-32Q-30-32-36-8Z", O) + P("M-8-74Q0-116 34-108Q22-92 8-74Z", RR) + "".join(L(f"M{-34+i*4} {62+i*16}Q0 {74+i*16} {34-i*4} {62+i*16}", 5) for i in range(3))
    lance = T("M530 80L530 520", 10, BR) + P("M530 20L552 82L508 82Z", GY)
    s = sun(80, 80, 32) + cloud(210, 90, .7) + sol(500) + lance + G(g, 385, 190, 1.45) + C(218, 300, 62, RR) + C(218, 300, 40, Y) + C(218, 300, 13, RR)
    return s + perso(105, 390, .78, GR, S1, HB, g="haut", d="bas", ceinture=BR) + L("M30 368Q-4 318 52 292Q108 280 98 318") + C(98, 326, 12, GY) + "".join(C(x, y, 11, GY) for x, y in ((190, 555), (216, 566), (240, 552))) + herbe(300, 575)
def daniel(): return (P("M10 590L10 120Q300-60 590 120L590 590Z", "#e3d3c0") + "".join(P(d, GY) for d in ("M40 150l60-20l20 34l-50 28Z", "M480 130l66 24l-22 42l-54-26Z", "M150 70l50-14l24 26l-54 20Z", "M400 60l50 16l-20 26l-50-18Z")) + sol(500, TERRE) + perso(300, 170, 1.45, B, S2, HN, True, g="devant", d="devant") + G(lion(), -20, 285, .47) + '<g transform="translate(620 0) scale(-1 1)">' + G(lion(), -20, 285, .47) + '</g>')
def jonas(): return (sun(520, 80, 32) + L("M250 150Q245 90 200 70") + L("M250 150Q255 90 300 70") + L("M250 150L250 65") + P("M455 330Q500 250 470 190Q520 195 540 235Q560 190 595 200Q590 290 530 370Z", B) + P("M40 340Q50 160 260 155Q420 160 470 310Q500 330 540 300Q560 440 430 490Q250 540 120 480Q40 440 40 340Z", B)
  + P("M48 390Q130 430 200 520Q150 505 110 475Q50 440 48 390Z", BL) + C(315, 345, 118, "#fff1d6") + G(perso(0, 0, 1, O, S2, HB, True, g="devant", d="devant"), 315, 285, .72) + D(125, 300, 16) + L("M98 266Q120 248 145 262") + L("M48 380Q100 400 150 372") + mer(520))
def naissance(): return (etoile_mages(300, 85) + star(80, 70, 20) + star(520, 70, 20) + P("M30 270L300 160L570 270L560 300L300 196L40 300Z", BR) + R(55, 290, 24, 240, 0, BR) + R(521, 290, 24, 240, 0, BR) + sol(525, SABLE) + perso(155, 300, 1.02, B, S1, HB, voile=BL, g="bas", d="cote") + perso(445, 295, 1.05, GR, S2, HB, True, voile="#fff1d6", g="cote", d="bas")
  + T("M225 440L385 570", 14, BR) + T("M375 440L215 570", 14, BR) + P("M200 410L400 410L370 490L230 490Z", O) + "".join(P(f"M{x} 420l{a}-34l16 34Z", Y) for x, a in ((196, -6), (222, 4), (350, 10), (378, 22))) + L("M212 446L388 446") + bebe(300, 385, .72))
def mages():
    ch = "".join(R(x, 400, 26, 135, 10, SABLE) for x in (215, 262, 385, 430)) + T("M468 340Q505 370 492 430", 8, SABLE) + P("M140 220Q120 210 118 185Q90 190 62 178Q60 145 100 142Q150 130 172 165Q190 190 184 240Q185 310 225 330Q240 270 280 300Q340 210 400 300Q460 290 478 350Q490 430 430 440L240 440Q150 430 140 220Z", SABLE) + P("M150 145Q150 115 172 112Q176 135 168 156Z", SABLE) + D(120, 162, 8) + C(76, 162, 3) + L("M68 176Q88 172 100 180", 5)
    return etoile_mages(110, 75) + star(330, 60, 18) + star(520, 110, 22) + star(230, 130, 15) + P("M10 470Q150 420 300 470T590 450L590 590L10 590Z", O) + sol(530, SABLE) + ch + G(perso(0, 0, 1, V, S3, HN, True, couronne=True, g="bas", d=None), 345, 165, .85) + P("M268 290Q340 250 420 290L430 385Q345 410 262 385Z", RR) + L("M264 366Q345 390 428 366") + T("M385 218Q425 245 440 225", 20, V) + R(425, 178, 50, 42, 4, Y) + R(420, 164, 60, 18, 5, RR) + T("M128 188Q200 270 300 262", 5, BR)
def barque(x=300, y=0): return P(f"M{x-230} {y}Q{x} {y+38} {x+230} {y}Q{x+205} {y+135} {x+110} {y+140}L{x-110} {y+140}Q{x-205} {y+135} {x-230} {y}Z", BR) + L(f"M{x-218} {y+44}Q{x} {y+80} {x+218} {y+44}") + L(f"M{x-196} {y+88}Q{x} {y+118} {x+196} {y+88}")
def peche():
    bord = "M330 330Q300 500 400 555Q520 560 560 470Q580 390 520 320Z"; f = P(bord, "#fff") + f'<clipPath id="filet"><path d="{bord}"/></clipPath><g clip-path="url(#filet)">' + poisson(400, 410, .62, O, 20) + poisson(480, 395, .6, B, -30) + poisson(410, 480, .62, PK, -15) + poisson(495, 465, .62, Y, 25) + poisson(445, 525, .5, RR, 5)
    maille = "".join(L(a, 4) for a in ("M320 390Q440 370 560 390", "M318 455Q440 440 562 455", "M345 515Q440 505 540 515", "M385 325Q365 440 400 552", "M455 322Q460 440 455 562", "M500 320Q535 420 505 545"))
    return sun(80, 80, 32) + cloud(450, 90, .9) + perso(150, 165, 1.05, B, S1, HB, True, g="haut", d="cote") + perso(300, 180, 1, O, S2, HN, True, g="cote", d="cote") + barque(245, 330) + mer(455) + f + maille + "</g>" + P(bord, None, 'fill-opacity="0"') + T("M325 325Q430 300 530 318", 8, Y)
def pains():
    pain = lambda x, y, r=0: G(E(0, 0, 62, 36, O) + "".join(L(f"M{a-8}-14Q{a+6} 0 {a-2} 14") for a in (-28, 0, 28)), x, y, 1, r)
    s = "".join(L(f"M{300+a*200:.0f} {210-b*150:.0f}L{300+a*240:.0f} {210-b*185:.0f}") for a, b in ((-1, .1), (-.8, .6), (-.4, .9), (0, 1), (.4, .9), (.8, .6), (1, .1)))
    s += pain(300, 170) + pain(215, 225, -15) + pain(385, 225, 15) + pain(255, 285, 5) + pain(350, 290, -8) + poisson(468, 300, 1.1, PK, -38) + '<g transform="translate(600 0) scale(-1 1)">' + poisson(468, 300, 1.1, B, -38) + "</g>"
    s += P("M90 340Q300 390 510 340L470 520Q300 560 130 520Z", BR) + "".join(L(f"M{100+i*11} {390+i*42}Q300 {436+i*42} {500-i*11} {390+i*42}") for i in range(3)) + "".join(L(f"M{x} {y}L{300+(x-300)*.8:.0f} 535") for x, y in ((160, 356), (230, 364), (300, 367), (370, 364), (440, 356))) + P("M75 325Q300 380 525 325L520 355Q300 410 80 355Z", Y)
    return s + sol(560)
def tempete(): return (cloud(130, 90, 1.4) + cloud(460, 85, 1.4) + P("M120 125L85 195L118 190L95 250L160 175L126 178L150 125Z", Y) + P("M480 120L445 190L478 185L455 245L520 170L486 173L510 120Z", Y) + "".join(L(f"M{x} {y}l-10 26") for x, y in ((210, 130), (250, 165), (370, 140), (400, 190), (40, 180), (560, 170), (190, 210)))
  + R(425, 235, 14, 150, 0, BR) + perso(290, 200, 1.1, "#fff", S1, HB, True, g="cote", d="cote", ceinture=RR) + perso(160, 305, .7, GR, S2, HN, True, g="bas", d="bas") + barque(300, 375) + P("M10 470Q60 380 120 430Q100 440 104 462Q170 500 220 460Q260 420 310 455Q296 466 304 480Q370 510 420 465Q470 420 525 455Q510 466 520 480Q560 490 590 460L590 590L10 590Z", EAU) + waves(540, 60, 4))
def brebis(): return (sun(90, 90, 36) + cloud(480, 90, .9) + sol(470) + baton(432, 180, 540) + perso(300, 180, 1.55, B, S1, HB, True, g=None, d="cote", ceinture=RR) + mouton(305, 372, .8) + T("M238 282Q180 370 226 418Q290 440 348 418", 30, B) + C(362, 412, 19, S1) + mouton(95, 490, 1, -1) + mouton(520, 510, .9) + fleurette(190, 535, PK) + fleurette(420, 545, V) + herbe(40, 575))
def zachee(): return (sun(95, 95, 36) + sol(500) + P("M330 520Q370 420 345 290L425 290Q405 420 450 520Q390 535 330 520Z", BR) + T("M365 330Q290 310 270 260", 22, BR) + bumps(375, 190, 155, 12, 45, GR) + perso(385, 165, .92, O, S2, HB, g="cote", d="bas", ceinture=Y) + bumps(300, 300, 34, 7, 18, GR) + bumps(385, 330, 40, 8, 18, GR) + bumps(470, 300, 38, 8, 18, GR)
  + perso(130, 290, 1.15, "#fff", S1, HB, True, g="bas", d="haut", ceinture=RR) + fleurette(260, 520, PK) + fleurette(530, 500, V) + herbe(500, 575) + herbe(60, 575))
def tombeau(): return (sun(300, 78, 40) + P("M40 510Q50 250 210 190Q330 150 440 220Q560 290 560 510Z", GY) + L("M100 400Q120 330 160 300") + L("M470 290Q500 320 510 370") + sol(505) + P("M190 505L190 370Q195 270 285 270Q375 270 380 370L380 505Z", "#fff7d6") + "".join(L(f"M285 {410}m{70*cos(a):.0f} {70*sin(a):.0f}l{34*cos(a):.0f} {34*sin(a):.0f}") for a in [-pi+i*pi/6 for i in range(1, 6)]) + P("M225 480Q285 455 345 480L345 505L225 505Z", "#fff") + L("M240 492Q285 474 330 492", 5)
  + C(450, 435, 92, TERRE) + L("M400 400Q430 370 470 378") + L("M420 480Q450 500 490 480") + perso(136, 370, .8, "#fff", S1, Y, halo=True, ailes=True, g="bas", d="haut") + fleurette(230, 540, PK) + fleurette(330, 535, RR) + fleurette(540, 530, V) + herbe(400, 578) + herbe(40, 580))

def crayon(x, y, h, c, rot=0): return G(P(f"M-17 0L-17 {-h}L0 {-h-38}L17 {-h}L17 0Z", "#ffe0b8") + P(f"M-17 0L-17 {-h}Q-8 {-h+12} 0 {-h}Q8 {-h+12} 17 {-h}L17 0Z", c) + P(f"M-6 {-h-25}L0 {-h-38}L6 {-h-25}Z", c), x, y, 1, rot)
def heros():
    s = "".join(P(f"M{300-r} 515L{300-r} 400A{r} {r} 0 0 1 {300+r} 400L{300+r} 515Z", c) for r, c in ((280, RR), (254, O), (228, Y), (202, GR), (176, B), (150, V))) + P("M176 515L176 400A124 124 0 0 1 424 400L424 515Z", "#fff3c4")
    s += "".join(crayon(x, 385, h, c, a) for x, h, c, a in ((206, 118, RR, -9), (243, 150, Y, -5), (281, 128, GR, -1), (319, 160, B, 2), (355, 122, V, 7)))
    return s + tgirafe(415, 185, 1) + tlion(125, 315, .95) + televephant(486, 300, .8) + P("M40 350Q55 350 60 365L540 365Q545 350 560 350Q555 480 440 520L160 520Q45 480 40 350Z", BR) + L("M52 408Q300 425 548 408") + L("M76 455Q300 472 524 455") + "".join(L(f"M{x} {y}l0 {h}") for x, y, h in ((150, 370, 42), (290, 370, 48), (430, 370, 42), (220, 418, 46), (370, 418, 46))) + mer(500)

SCENES = [
 ("La création", "Creation", "Dieu a tout créé !", "God made everything!", "Genèse 1", "Genesis 1", creation),
 ("Le jardin d'Éden", "The Garden of Eden", "Un beau jardin plein de fruits.", "A lovely garden full of fruit.", "Genèse 2", "Genesis 2", eden),
 ("L'arche de Noé", "Noah's Ark", "Tous les animaux sont à bord !", "All the animals are on board!", "Genèse 7", "Genesis 7", arche),
 ("L'arc-en-ciel", "The Rainbow", "Dieu tient ses promesses.", "God keeps his promises.", "Genèse 9", "Genesis 9", arcenciel),
 ("Les étoiles d'Abraham", "Abraham's Stars", "Peux-tu compter les étoiles ?", "Can you count the stars?", "Genèse 15", "Genesis 15", abraham),
 ("L'échelle de Jacob", "Jacob's Ladder", "Jacob rêve d'une grande échelle.", "Jacob dreams of a tall ladder.", "Genèse 28", "Genesis 28", echelle),
 ("La tunique de Joseph", "Joseph's Coat", "Un cadeau de son papa.", "A gift from his father.", "Genèse 37", "Genesis 37", joseph),
 ("Bébé Moïse", "Baby Moses", "Bien à l'abri dans son panier.", "Safe and sound in his basket.", "Exode 2", "Exodus 2", moisebebe),
 ("Le buisson en feu", "The Burning Bush", "Le feu ne brûle pas le buisson !", "The fire does not burn it up!", "Exode 3", "Exodus 3", buisson),
 ("La mer Rouge", "The Red Sea", "Dieu ouvre un chemin dans la mer.", "God opens a path through the sea.", "Exode 14", "Exodus 14", merrouge),
 ("Les dix commandements", "The Ten Commandments", "Dix règles pour bien vivre.", "Ten rules for living well.", "Exode 20", "Exodus 20", tables),
 ("Les murs de Jéricho", "The Walls of Jericho", "On sonne du cor, le mur tombe !", "Blow the horns, the wall falls!", "Josué 6", "Joshua 6", jericho),
 ("David le berger", "David the Shepherd", "David joue de la harpe.", "David plays the harp.", "1 Samuel 16", "1 Samuel 16", berger),
 ("David et Goliath", "David and Goliath", "Petit, mais plein de courage !", "Small, but very brave!", "1 Samuel 17", "1 Samuel 17", goliath),
 ("Daniel et les lions", "Daniel and the Lions", "Dieu protège Daniel.", "God keeps Daniel safe.", "Daniel 6", "Daniel 6", daniel),
 ("Jonas et le poisson", "Jonah and the Fish", "Jonas prie dans le grand poisson.", "Jonah prays inside the big fish.", "Jonas 2", "Jonah 2", jonas),
 ("La naissance de Jésus", "Jesus Is Born", "Bienvenue, petit Jésus !", "Welcome, baby Jesus!", "Luc 2", "Luke 2", naissance),
 ("Les mages et l'étoile", "The Wise Men's Star", "Ils suivent l'étoile.", "They follow the star.", "Matthieu 2", "Matthew 2", mages),
 ("La grande pêche", "The Big Catch", "Que de poissons dans le filet !", "So many fish in the net!", "Luc 5", "Luke 5", peche),
 ("La tempête", "The Storm", "Jésus calme le vent et la mer.", "Jesus calms the wind and the sea.", "Marc 4", "Mark 4", tempete),
 ("Les pains et les poissons", "The Loaves and Fish", "Il y en a assez pour tous !", "There is enough for everyone!", "Jean 6", "John 6", pains),
 ("La brebis retrouvée", "The Lost Sheep", "Le berger a retrouvé sa brebis.", "The shepherd found his sheep.", "Luc 15", "Luke 15", brebis),
 ("Zachée dans l'arbre", "Zacchaeus in the Tree", "Zachée grimpe pour voir Jésus.", "Zacchaeus climbs to see Jesus.", "Luc 19", "Luke 19", zachee),
 ("Le tombeau vide", "The Empty Tomb", "Jésus est vivant !", "Jesus is alive!", "Matthieu 28", "Matthew 28", tombeau)]
