"""Wayfarer düz vektör çizimleri. Çalıştır: python3 scripts/illustrations.py
Çıktı: public/img/<şehir>/<id>.svg  (600x400, sitenin renk paleti)."""
import os

N, O, S, T, C, B = '#0B2545', '#C2410C', '#F2A65A', '#0B7F8C', '#FBF7F0', '#B0306B'
SKY, SEA, SEA2, DARK, MID, GRN, STONE = '#A6D8E0', '#5FA8B8', '#3E8A9C', '#07182C', '#0F3158', '#7FB77E', '#E3DAC6'

def svg(body, bg=SKY, title=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400" role="img" aria-label="{title}">'
            f'<rect width="600" height="400" fill="{bg}"/>{body}</svg>')

def sun(x=480, y=90, r=46, c=S): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def sea(y=300, c=SEA): return f'<rect y="{y}" width="600" height="{400-y}" fill="{c}"/><path d="M40 {y+30}h60M200 {y+55}h80M380 {y+25}h70M480 {y+70}h60" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".5"/>'
def ground(y=320, c=STONE): return f'<rect y="{y}" width="600" height="{400-y}" fill="{c}"/>'
def minaret(x, base, h, c=MID, w=12):
    return (f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{c}"/>'
            f'<path d="M{x-2} {base-h}l{w/2+2} -{w*2.6}l{w/2+2} {w*2.6}z" fill="{c}"/>'
            f'<rect x="{x-3}" y="{base-h*0.62}" width="{w+6}" height="5" fill="{c}"/>')
def dome(cx, base, r, c=MID): return f'<path d="M{cx-r} {base}a{r} {r} 0 0 1 {2*r} 0z" fill="{c}"/><rect x="{cx-1.5}" y="{base-r-16}" width="3" height="16" fill="{c}"/>'
def tree(x, y, r=26, c=GRN): return f'<rect x="{x-4}" y="{y}" width="8" height="34" fill="#6B4F3A"/><circle cx="{x}" cy="{y-4}" r="{r}" fill="{c}"/>'
def ferry(x, y, s=1.0, hull=C, top=N):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M0 0h200l-22 34H18z" fill="{hull}"/><rect x="10" y="-6" width="180" height="8" fill="{N}"/>'
            f'<rect x="34" y="-34" width="120" height="28" rx="4" fill="{top}"/>'
            + ''.join(f'<rect x="{44+i*22}" y="-28" width="14" height="12" rx="2" fill="{C}"/>' for i in range(5)) +
            f'<rect x="88" y="-58" width="16" height="24" fill="{O}"/><rect x="88" y="-58" width="16" height="6" fill="{N}"/></g>')

IST = {}
IST['hagia-sophia'] = ('Hagia Sophia', svg(
    sun(470, 80) + ground(318) +
    f'<rect x="150" y="230" width="300" height="90" fill="#D98C6A"/><rect x="190" y="200" width="220" height="40" fill="#C97A58"/>'
    + dome(300, 200, 86, '#8C9AA6') + dome(205, 232, 34, '#8C9AA6') + dome(395, 232, 34, '#8C9AA6')
    + ''.join(f'<rect x="{x}" y="262" width="16" height="30" rx="8" fill="{N}" opacity=".5"/>' for x in range(200, 400, 34))
    + minaret(110, 320, 190, '#D98C6A') + minaret(480, 320, 190, '#D98C6A') + minaret(140, 320, 150, '#D98C6A', 10) + minaret(452, 320, 150, '#D98C6A', 10)))
IST['blue-mosque'] = ('Blue Mosque', svg(
    sun(90, 80, 36) + ground(320) +
    f'<rect x="130" y="250" width="340" height="70" fill="#B9C6D6"/>'
    + dome(300, 230, 70, '#5E7FA3') + dome(210, 252, 36, '#5E7FA3') + dome(390, 252, 36, '#5E7FA3') + dome(250, 236, 24, '#5E7FA3') + dome(350, 236, 24, '#5E7FA3')
    + ''.join(minaret(x, 320, h, '#B9C6D6', 10) for x, h in [(70, 200), (110, 170), (160, 150), (430, 150), (480, 170), (520, 200)])
    + ''.join(f'<rect x="{x}" y="276" width="14" height="28" rx="7" fill="{N}" opacity=".45"/>' for x in range(180, 420, 30))))
IST['basilica-cistern'] = ('Basilica Cistern', svg(
    f'<rect y="300" width="600" height="100" fill="#3E5C66"/>'
    + ''.join(f'<rect x="{x}" y="60" width="26" height="240" fill="#8A6A4A"/><rect x="{x-6}" y="56" width="38" height="14" fill="#A88563"/>'
              f'<rect x="{x}" y="302" width="26" height="60" fill="#8A6A4A" opacity=".35"/>' for x in range(40, 600, 110))
    + ''.join(f'<path d="M{x+26} 70q42 -50 84 0" fill="none" stroke="#A88563" stroke-width="10"/>' for x in range(40, 520, 110))
    + f'<circle cx="300" cy="280" r="34" fill="#A88563"/><path d="M276 266q8 -8 14 0M310 266q8 -8 14 0M288 292q12 8 24 0" stroke="{DARK}" stroke-width="4" fill="none"/>'
    + ''.join(f'<circle cx="{x}" cy="90" r="6" fill="{S}"/>' for x in range(95, 600, 110)), bg='#1E2F3A'))
IST['grand-bazaar'] = ('Grand Bazaar', svg(
    ''.join(f'<path d="M{x} 400V170q50 -70 100 0V400" fill="{c}"/>' for x, c in [(0, '#D98C6A'), (100, '#C97A58'), (200, '#D98C6A'), (300, '#C97A58'), (400, '#D98C6A'), (500, '#C97A58')])
    + ''.join(f'<path d="M{x+10} 172q40 -56 80 0" fill="none" stroke="{C}" stroke-width="6"/>' for x in range(0, 600, 100))
    + ''.join(f'<line x1="{x}" y1="120" x2="{x}" y2="190" stroke="{N}" stroke-width="2"/><path d="M{x-14} 190h28l-6 26h-16z" fill="{c}"/>'
              for x, c in [(70, O), (170, T), (270, S), (370, B), (470, O), (550, T)])
    + f'<rect y="300" width="600" height="100" fill="#8C5A3C"/>'
    + ''.join(f'<rect x="{x}" y="260" width="70" height="44" rx="6" fill="{c}"/>' for x, c in [(20, B), (120, T), (220, O), (320, S), (420, B), (520, T)]), bg='#6E4B33'))
IST['eminonu-pier'] = ('Eminönü pier', svg(
    sun(500, 70, 40) + dome(250, 220, 60, MID) + dome(180, 228, 26, MID) + dome(320, 228, 26, MID)
    + f'<rect x="150" y="220" width="200" height="40" fill="{MID}"/>' + minaret(120, 260, 140) + minaret(370, 260, 140)
    + sea(260) + ferry(330, 300, 1.0)
    + ''.join(f'<path d="M{x} 120q10 -10 20 0q10 -10 20 0" fill="none" stroke="{N}" stroke-width="3"/>' for x in [60, 420, 470])))
IST['galata-tower'] = ('Galata Tower', svg(
    sun(120, 90, 44) + ground(330, '#D9CBB0') +
    ''.join(f'<rect x="{x}" y="{y}" width="70" height="{330-y}" fill="{c}"/>' for x, y, c in [(0, 250, '#E8B48C'), (60, 270, '#CFA27E'), (420, 260, '#E8B48C'), (500, 240, '#CFA27E')])
    + f'<rect x="250" y="110" width="100" height="220" fill="#D9C2A0"/><rect x="242" y="100" width="116" height="14" fill="{C}"/>'
    + f'<path d="M240 100l60 -70l60 70z" fill="{MID}"/><rect x="298" y="14" width="4" height="20" fill="{MID}"/>'
    + ''.join(f'<rect x="{x}" y="{y}" width="14" height="22" rx="7" fill="{N}" opacity=".6"/>' for y in (140, 200, 260) for x in (270, 293, 316))))
IST['karakoy'] = ('Karaköy cafés', svg(
    sea(270, SEA) + f'<rect y="250" width="600" height="30" fill="{STONE}"/>'
    + ''.join(f'<rect x="{x}" y="120" width="110" height="130" fill="{c}"/><rect x="{x+15}" y="150" width="30" height="40" fill="{C}"/><rect x="{x+60}" y="150" width="30" height="40" fill="{C}"/>'
              f'<path d="M{x+10} 210h90l-10 -18h-70z" fill="{a}"/>' for x, c, a in [(10, '#E8B48C', O), (130, '#F0D7B0', T), (250, '#D98C6A', B), (370, '#F0D7B0', O), (490, '#E8B48C', T)])
    + ''.join(f'<circle cx="{x}" cy="240" r="10" fill="{N}"/><rect x="{x-2}" y="240" width="4" height="12" fill="{N}"/>' for x in (60, 180, 300, 420, 540)), bg=SKY))
IST['istiklal'] = ('Istiklal Avenue', svg(
    ''.join(f'<rect x="{x}" y="{y}" width="80" height="{320-y}" fill="{c}"/>' + ''.join(f'<rect x="{x+12+i*24}" y="{y+20+j*40}" width="14" height="22" fill="{C}"/>' for i in range(3) for j in range((300-y)//40))
            for x, y, c in [(0, 80, '#D9C2A0'), (80, 120, '#E8B48C'), (440, 100, '#E8B48C'), (520, 70, '#D9C2A0')])
    + ground(320, '#BFB4A0') + f'<path d="M160 330h280M160 350h280" stroke="{N}" stroke-width="4"/>'
    + f'<rect x="200" y="200" width="200" height="120" rx="14" fill="#B3261E"/><rect x="200" y="290" width="200" height="12" fill="{C}"/>'
    + ''.join(f'<rect x="{x}" y="220" width="34" height="40" rx="4" fill="{C}"/>' for x in (214, 258, 302, 346))
    + f'<line x1="300" y1="200" x2="300" y2="160" stroke="{N}" stroke-width="4"/><line x1="160" y1="160" x2="440" y2="160" stroke="{N}" stroke-width="2"/>'
    + ''.join(f'<circle cx="{x}" cy="335" r="12" fill="{N}"/>' for x in (230, 370))))
IST['bosphorus-ferry'] = ('Bosphorus ferry', svg(
    sun(110, 90, 40) + f'<path d="M0 240q150 -40 300 -10t300 -20v40H0z" fill="{GRN}"/>'
    + f'<path d="M0 200h600" stroke="{N}" stroke-width="8"/><rect x="140" y="110" width="12" height="130" fill="{N}"/><rect x="450" y="110" width="12" height="130" fill="{N}"/>'
    + f'<path d="M0 190Q146 120 146 112Q300 210 456 112Q456 120 600 190" fill="none" stroke="{N}" stroke-width="4"/>'
    + sea(250) + ferry(180, 310, 1.15) + ''.join(f'<path d="M{x} 300q10 -10 20 0q10 -10 20 0" fill="none" stroke="#fff" stroke-width="3"/>' for x in (420, 470))))
IST['kadikoy-market'] = ('Kadıköy market', svg(
    f'<rect y="0" width="600" height="400" fill="#F0E8D6"/>'
    + ''.join(f'<path d="M{x} 70h150l-12 50H{x+12}z" fill="{c}"/><path d="M{x} 70h150" stroke="{C}" stroke-width="6" stroke-dasharray="20 20"/>' for x, c in [(0, O), (150, T), (300, B), (450, O)])
    + f'<rect y="230" width="600" height="170" fill="#8C5A3C"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/>' for x, y, c in
              [(40, 220, '#D93A2B'), (70, 226, '#D93A2B'), (100, 220, '#E8A33A'), (190, 222, GRN), (220, 228, GRN), (250, 222, '#5A8A3A'), (360, 220, '#E8A33A'), (390, 226, '#E8A33A'), (420, 220, '#D93A2B')])
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="12" fill="#9FB3C2"/><path d="M{x+30} {y}l14 -10v20z" fill="#9FB3C2"/>' for x, y in [(500, 214), (520, 238)])
    + ''.join(f'<rect x="{x}" y="140" width="60" height="70" rx="8" fill="{C}"/>' for x in (40, 200, 360)), bg='#F0E8D6'))
IST['moda'] = ('Moda seaside', svg(
    f'<rect width="600" height="260" fill="#F2C28A"/>' + sun(300, 250, 70, O) + sea(250, '#2F6F86')
    + f'<path d="M0 330q200 -40 600 0v70H0z" fill="#3D6B45"/>'
    + f'<path d="M420 280h70l-8 70h-54z" fill="#FFFFFF" opacity=".85"/><path d="M426 300h58l-6 48h-46z" fill="#B3261E"/><ellipse cx="455" cy="352" rx="50" ry="8" fill="{C}"/>'
    + ''.join(f'<path d="M{x} 150q10 -10 20 0q10 -10 20 0" fill="none" stroke="{N}" stroke-width="3"/>' for x in (100, 160)), bg='#F2C28A'))
IST['kabatas-pier'] = ('Kabataş pier', svg(
    sun(480, 80, 40) + f'<rect x="60" y="170" width="260" height="90" fill="{C}"/><path d="M40 170h300l-30 -40H70z" fill="{T}"/>'
    + ''.join(f'<rect x="{x}" y="196" width="26" height="40" fill="{N}" opacity=".7"/>' for x in range(80, 300, 44))
    + f'<rect x="170" y="100" width="40" height="30" fill="{O}"/><text x="190" y="121" font-family="sans-serif" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">⚓</text>'
    + sea(260) + ferry(330, 300, 0.95)))
IST['buyukada'] = ('Büyükada', svg(
    sea(290, '#3E8A9C') + f'<path d="M0 300q200 -60 600 -20v120H0z" fill="{GRN}"/>'
    + f'<rect x="200" y="150" width="200" height="130" fill="#F4F1EA"/><path d="M188 150l112 -70l112 70z" fill="{O}"/>'
    + ''.join(f'<rect x="{x}" y="{y}" width="26" height="34" fill="#7A9E7E"/>' for y in (170, 226) for x in (220, 262, 312, 354))
    + f'<rect x="200" y="214" width="200" height="6" fill="#C9C1AE"/>' + tree(120, 230, 34) + tree(480, 240, 30) + tree(540, 250, 24)
    + f'<g transform="translate(60 300)" stroke="{N}" stroke-width="5" fill="none"><circle cx="0" cy="30" r="22"/><circle cx="80" cy="30" r="22"/><path d="M0 30l28 -36h34l18 36M28 -6l12 36h22"/></g>'))

FOOD_BG = '#F0E8D6'
def plate(cx=300, cy=210, r=150, c='#FFFFFF'): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/><circle cx="{cx}" cy="{cy}" r="{r-22}" fill="none" stroke="{STONE}" stroke-width="4"/>'
def table(c='#C9A27A'): return f'<rect width="600" height="400" fill="{c}"/>' + ''.join(f'<path d="M0 {y}h600" stroke="#B48C65" stroke-width="3"/>' for y in range(40, 400, 80))
def tea(x, y): return (f'<path d="M{x} {y}h40l-6 56h-28z" fill="#B3261E" opacity=".9"/><path d="M{x-2} {y}h44" stroke="#fff" stroke-width="3"/>'
                       f'<ellipse cx="{x+20}" cy="{y+60}" rx="34" ry="9" fill="{C}"/>')

IST_FOOD = {}
IST_FOOD['simit'] = ('Simit', svg(table() + plate() +
    '<circle cx="300" cy="210" r="96" fill="none" stroke="#B86A2C" stroke-width="54"/>'
    '<circle cx="300" cy="210" r="96" fill="none" stroke="#9A5420" stroke-width="54" stroke-dasharray="6 14" opacity=".45"/>'
    + ''.join(f'<ellipse cx="{300+90*__import__("math").cos(a/9*6.283)}" cy="{210+90*__import__("math").sin(a/9*6.283)}" rx="5" ry="3" fill="#F7E7C6"/>' for a in range(9))
    + tea(500, 260)))
IST_FOOD['turkish-breakfast'] = ('Turkish breakfast', svg(table() +
    ''.join(f'<circle cx="{x}" cy="{y}" r="58" fill="#fff"/>' for x, y in [(120, 120), (300, 110), (480, 130), (170, 290), (360, 290)])
    + '<circle cx="120" cy="120" r="34" fill="#F2D06B"/><circle cx="120" cy="120" r="14" fill="#E89A2B"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#2B2B2B"/>' for x, y in [(285, 100), (305, 118), (318, 98), (292, 124)])
    + '<rect x="440" y="104" width="80" height="50" rx="8" fill="#F7F3E8"/>'
    + '<circle cx="155" cy="280" r="18" fill="#D93A2B"/><circle cx="185" cy="300" r="18" fill="#D93A2B"/><ellipse cx="170" cy="262" rx="20" ry="8" fill="#5A8A3A"/>'
    + '<path d="M330 290q30 -30 60 0" fill="#E8A33A"/><circle cx="360" cy="290" r="30" fill="none" stroke="#C9A27A" stroke-width="4"/>'
    + tea(520, 260)))
IST_FOOD['baklava'] = ('Baklava', svg(table('#9C7452') + plate(300, 210, 160) +
    ''.join(f'<path d="M{x} {y}l40 -30l40 30l-40 30z" fill="#E0A852"/><path d="M{x+10} {y}l30 -22l30 22" fill="none" stroke="#B9782E" stroke-width="3"/><circle cx="{x+40}" cy="{y}" r="6" fill="#6C9A3B"/>'
            for x, y in [(180, 170), (260, 170), (340, 170), (220, 240), (300, 240)])
    + tea(500, 250)))
IST_FOOD['balik-ekmek'] = ('Fish sandwich', svg(f'<rect width="600" height="400" fill="{SEA}"/>' + ferry(380, 110, 0.8, C, O) +
    '<path d="M100 300q200 40 400 0v20q-200 40 -400 0z" fill="#D99A48"/>'
    '<path d="M110 292q190 30 380 0" stroke="#5A8A3A" stroke-width="16" fill="none" stroke-linecap="round"/>'
    '<path d="M60 262q120 -40 380 -6q60 8 80 0l40 -26v70l-40 -24q-20 -8 -80 0q-260 30 -380 -14z" fill="#9FB3C2"/>'
    '<path d="M60 262q140 20 380 4" stroke="#7C8F9E" stroke-width="5" fill="none"/>'
    '<circle cx="200" cy="270" r="14" fill="none" stroke="#F4F1EA" stroke-width="5"/><circle cx="300" cy="268" r="14" fill="none" stroke="#F4F1EA" stroke-width="5"/>'
    '<path d="M100 250q200 -120 400 0z" fill="#E8B060"/><path d="M150 210q40 -20 80 -26M280 186q40 0 80 10" stroke="#C98A3A" stroke-width="6" fill="none" stroke-linecap="round"/>', bg=SEA))
IST_FOOD['turkish-coffee'] = ('Turkish coffee', svg(table('#7A5236') +
    '<ellipse cx="260" cy="300" rx="130" ry="30" fill="#F4F1EA"/><path d="M190 170h140l-12 120h-116z" fill="#F4F1EA"/>'
    '<path d="M190 170h140" stroke="#C2410C" stroke-width="8"/><ellipse cx="260" cy="172" rx="66" ry="10" fill="#3B2416"/>'
    '<path d="M330 196q40 0 34 40q-4 26 -40 26" fill="none" stroke="#F4F1EA" stroke-width="12"/>'
    '<rect x="430" y="230" width="60" height="60" rx="8" fill="#F0E8D6"/><rect x="438" y="238" width="44" height="44" rx="4" fill="#E9A8B8"/>'
    '<path d="M240 140q10 -20 0 -40M280 140q10 -20 0 -40" stroke="#fff" stroke-width="4" fill="none" opacity=".7"/>'))

IST_BUY = {}
IST_BUY['lokum'] = ('Turkish delight', svg(table('#E9C9A8') +
    '<rect x="110" y="110" width="380" height="200" rx="14" fill="#B0306B"/><rect x="126" y="126" width="348" height="168" rx="8" fill="#F7EFE4"/>'
    + ''.join(f'<rect x="{x}" y="{y}" width="58" height="58" rx="8" fill="{c}"/><rect x="{x+6}" y="{y+6}" width="46" height="10" rx="4" fill="#fff" opacity=".7"/>'
              for (x, y), c in zip([(146, 142), (214, 142), (282, 142), (350, 142), (418, 142), (146, 220), (214, 220), (282, 220), (350, 220), (418, 220)],
                                   ['#F2A6B8', '#9ED39A', '#F7E3A0', '#F2A6B8', '#C9A0DC', '#9ED39A', '#F7E3A0', '#C9A0DC', '#F2A6B8', '#9ED39A'])), bg='#E9C9A8'))
IST_BUY['ceramics'] = ('Ceramics', svg(f'<rect width="600" height="400" fill="#F4F1EA"/>' +
    '<circle cx="190" cy="200" r="130" fill="#fff" stroke="#1F5FA8" stroke-width="10"/><circle cx="190" cy="200" r="70" fill="none" stroke="#1F5FA8" stroke-width="6"/>'
    + ''.join(f'<path d="M190 200l{60*__import__("math").cos(a)} {60*__import__("math").sin(a)}" stroke="#2F8F6A" stroke-width="8" stroke-linecap="round"/>' for a in [i*0.785 for i in range(8)])
    + '<circle cx="190" cy="200" r="20" fill="#B3261E"/>'
    + '<path d="M380 300q-20 -90 20 -150h100q40 60 20 150z" fill="#1F5FA8"/><path d="M400 210h120" stroke="#fff" stroke-width="10"/><path d="M396 250h128" stroke="#B3261E" stroke-width="8"/>'
    + '<rect x="420" y="120" width="80" height="34" rx="6" fill="#1F5FA8"/>', bg='#F4F1EA'))
IST_BUY['evil-eye'] = ('Evil eye charms', svg(f'<rect width="600" height="400" fill="{C}"/>' +
    ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{y-r}" stroke="{N}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r}" fill="#1F4FB8"/>'
            f'<circle cx="{x}" cy="{y}" r="{r*0.66}" fill="#fff"/><circle cx="{x}" cy="{y}" r="{r*0.42}" fill="#7FC8F0"/><circle cx="{x}" cy="{y}" r="{r*0.2}" fill="{DARK}"/>'
            for x, y, r in [(110, 160, 60), (250, 250, 80), (400, 150, 56), (520, 270, 50)])))
IST_BUY['spices'] = ('Spices', svg(f'<rect width="600" height="400" fill="#6E4B33"/>' +
    ''.join(f'<path d="M{x} 400V250h120V400z" fill="#C9A27A"/><path d="M{x-6} 250q66 -{h} 132 0z" fill="{c}"/>'
            for x, h, c in [(20, 110, '#C0392B'), (160, 90, '#E8A33A'), (300, 120, '#5A8A3A'), (440, 100, '#8E3B2E')])
    + ''.join(f'<rect x="{x}" y="200" width="70" height="26" rx="4" fill="#fff"/>' for x in (45, 185, 325, 465)), bg='#6E4B33'))
IST_BUY['coffee-beans'] = ('Turkish coffee to take home', svg(table('#E9C9A8') +
    '<rect x="200" y="90" width="200" height="240" rx="10" fill="#6B3E2A"/><rect x="200" y="150" width="200" height="100" fill="#F2D06B"/>'
    '<text x="300" y="212" text-anchor="middle" font-family="sans-serif" font-weight="700" font-size="30" fill="#6B3E2A">KAHVE</text>'
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="11" fill="#4A2A1A" transform="rotate(30 {x} {y})"/><path d="M{x-8} {y-4}q8 4 16 8" stroke="#2B160D" stroke-width="2" fill="none"/>'
              for x, y in [(120, 300), (150, 330), (460, 310), (490, 280), (440, 340)]), bg='#E9C9A8'))

def write(city, items):
    d = f'public/img/{city}'
    os.makedirs(d, exist_ok=True)
    for k, (title, s) in items.items():
        open(f'{d}/{k}.svg', 'w').write(s.replace('aria-label=""', f'aria-label="{title}"'))

if __name__ == '__main__':
    import paris
    write('istanbul', {**{k: (t, s.replace('aria-label=""', f'aria-label="{t}"')) for k, (t, s) in IST.items()},
                       **IST_FOOD, **IST_BUY})
    write("paris", paris.ALL)
    open("public/img/paris/skyline.svg", "w").write(paris.SKY_P[1])
    print('ok')
