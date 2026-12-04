"""Paris çizimleri (illustrations.py tarafından çağrılır)."""
import math
from illustrations import svg, sun, sea, ground, tree, table, plate, N, O, S, T, C, B, SKY, SEA, DARK, MID, GRN, STONE

CREAM_STONE, ROOF, GOLD = '#E8DCC4', '#6F7F8F', '#D9A93A'

def hauss(x, y, w, h, c=CREAM_STONE):
    """Haussmann binası: krem taş, gri mansard çatı, balkon."""
    win = ''.join(f'<rect x="{x+10+i*((w-20)//4)}" y="{y+20+j*36}" width="{(w-20)//4-10}" height="22" fill="{N}" opacity=".55"/>'
                  for i in range(4) for j in range(max(1, (h-40)//36)))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/><path d="M{x-4} {y}l10 -26h{w-12}l10 26z" fill="{ROOF}"/>'
            f'<rect x="{x}" y="{y+48}" width="{w}" height="4" fill="{N}" opacity=".4"/>{win}')

def eiffel(cx, base, h, c=N):
    w = h * 0.42
    return (f'<path d="M{cx-w/2} {base}Q{cx-w*0.12} {base-h*0.45} {cx-4} {base-h}h8Q{cx+w*0.12} {base-h*0.45} {cx+w/2} {base}h-{w*0.18}'
            f'Q{cx} {base-h*0.3} {cx-w/2+w*0.18} {base}z" fill="{c}"/>'
            f'<rect x="{cx-w*0.32}" y="{base-h*0.3}" width="{w*0.64}" height="{h*0.03}" fill="{c}"/>'
            f'<rect x="{cx-w*0.18}" y="{base-h*0.6}" width="{w*0.36}" height="{h*0.025}" fill="{c}"/>'
            f'<rect x="{cx-1.5}" y="{base-h-h*0.08}" width="3" height="{h*0.08}" fill="{c}"/>')

P = {}
P['notre-dame'] = ('Notre-Dame', svg(sun(500, 80, 36) + sea(300, SEA) +
    f'<rect x="130" y="110" width="90" height="200" fill="{CREAM_STONE}"/><rect x="300" y="110" width="90" height="200" fill="{CREAM_STONE}"/>'
    f'<rect x="220" y="160" width="80" height="150" fill="#DCCFB4"/><circle cx="260" cy="200" r="30" fill="{B}" opacity=".7"/><circle cx="260" cy="200" r="30" fill="none" stroke="{N}" stroke-width="4"/>'
    f'<path d="M232 310v-50q28 -36 56 0v50" fill="{N}" opacity=".6"/>'
    + ''.join(f'<path d="M{x} 310v-40q14 -20 28 0v40" fill="{N}" opacity=".5"/><rect x="{x}" y="140" width="28" height="60" rx="14" fill="{N}" opacity=".5"/>' for x in (161, 331))
    + f'<rect x="390" y="190" width="140" height="120" fill="#DCCFB4"/><path d="M455 190l6 -110l6 110z" fill="{ROOF}"/>'))
P['sainte-chapelle'] = ('Sainte-Chapelle', svg(
    ''.join(f'<path d="M{x} 400V130q40 -90 80 0V400z" fill="{c}" opacity=".95"/>' for x, c in [(20, '#1F4FB8'), (120, '#B3261E'), (220, '#1F4FB8'), (320, '#B3261E'), (420, '#1F4FB8'), (520, '#B3261E')])
    + ''.join(f'<rect x="{x+18}" y="{y}" width="44" height="44" fill="{c}"/>' for x in range(20, 600, 100) for y, c in [(160, GOLD), (230, '#2F8F6A'), (300, '#7A3BA8')])
    + ''.join(f'<rect x="{x-6}" y="0" width="12" height="400" fill="#2B1E3A"/>' for x in range(20, 620, 100))
    + ''.join(f'<path d="M{x+18} 160h44M{x+40} 140v200" stroke="#2B1E3A" stroke-width="3"/>' for x in range(20, 600, 100)), bg='#2B1E3A'))
P['louvre'] = ('Louvre', svg(sun(90, 80, 34) + ground(300, '#D9CDB4') +
    hauss(0, 170, 220, 130) + hauss(380, 170, 220, 130)
    + '<path d="M180 300L300 150L420 300z" fill="#9CC7D9" opacity=".9"/><path d="M180 300L300 150L420 300" fill="none" stroke="#5B7C8C" stroke-width="4"/>'
    + ''.join(f'<path d="M{300-i*24} {150+i*30}h{i*48}" stroke="#5B7C8C" stroke-width="2"/>' for i in range(1, 5))
    + '<path d="M300 150L300 300M240 225L300 300L360 225" stroke="#5B7C8C" stroke-width="2" fill="none"/>'
    + ''.join(f'<path d="M{x} 340l16 -26l16 26z" fill="#9CC7D9"/>' for x in (80, 490))))
P['tuileries'] = ('Tuileries Garden', svg(sun(480, 80, 36) + ground(260, '#E2D3B5') +
    '<ellipse cx="300" cy="320" rx="150" ry="40" fill="#5FA8B8"/><rect x="295" y="270" width="10" height="50" fill="#C9C1AE"/><circle cx="300" cy="266" r="12" fill="#fff" opacity=".8"/>'
    + ''.join(tree(x, 200, 30, '#5E9A55') for x in (40, 110, 180, 420, 490, 560))
    + ''.join(f'<g transform="translate({x} 340)" fill="#2F6B3A"><rect x="0" y="0" width="30" height="6"/><rect x="0" y="-26" width="6" height="26"/><rect x="0" y="6" width="4" height="20"/><rect x="26" y="6" width="4" height="20"/></g>' for x in (60, 120, 480, 540))))
P['arc-de-triomphe'] = ('Arc de Triomphe', svg(sun(110, 80, 36) + ground(310, '#BFB4A0') +
    f'<rect x="170" y="90" width="260" height="220" fill="{CREAM_STONE}"/><rect x="160" y="80" width="280" height="30" fill="#DCCFB4"/>'
    f'<path d="M250 310V200q50 -70 100 0v110z" fill="{SKY}"/>'
    f'<rect x="190" y="140" width="50" height="40" fill="#CDBF9F"/><rect x="360" y="140" width="50" height="40" fill="#CDBF9F"/>'
    f'<path d="M300 80v-20" stroke="{N}" stroke-width="2"/><path d="M300 60h18v12h-18z" fill="#1F4FB8"/><path d="M318 60h18v12h-18z" fill="#fff"/><path d="M336 60h18v12h-18z" fill="#B3261E"/>'
    + ''.join(f'<rect x="{x}" y="335" width="44" height="18" rx="8" fill="{c}"/>' for x, c in [(40, O), (480, T)])))
P['trocadero'] = ('Trocadéro', svg(sun(500, 70, 30) + eiffel(300, 300, 240) + ground(300, '#D9CDB4') +
    '<rect x="0" y="330" width="600" height="70" fill="#5FA8B8"/>'
    + ''.join(f'<rect x="{x}" y="280" width="18" height="50" fill="{GOLD}"/><circle cx="{x+9}" cy="274" r="9" fill="{GOLD}"/>' for x in (60, 120, 460, 520))
    + ''.join(f'<path d="M{x} 360q8 -30 16 0" stroke="#fff" stroke-width="4" fill="none"/>' for x in (200, 260, 320, 380))))
P['eiffel-tower'] = ('Eiffel Tower', svg(sun(130, 100, 50, '#F7C97E') + eiffel(320, 340, 300) + ground(340, '#6FA36A') +
    ''.join(tree(x, 300, 24, '#4E8A4A') for x in (60, 120, 500, 560)), bg='#F2D6B8'))
P['musee-orsay'] = ('Musée d\'Orsay', svg(sea(320, SEA) +
    f'<rect x="60" y="130" width="480" height="190" fill="{CREAM_STONE}"/><path d="M60 130q240 -90 480 0" fill="#DCCFB4"/>'
    f'<circle cx="300" cy="150" r="46" fill="#fff" stroke="{GOLD}" stroke-width="8"/><path d="M300 150v-30M300 150l22 12" stroke="{N}" stroke-width="5" stroke-linecap="round"/>'
    + ''.join(f'<path d="M{x} 320v-70q24 -30 48 0v70" fill="{N}" opacity=".5"/>' for x in (90, 170, 250, 330, 410, 470))
    + f'<rect x="40" y="110" width="40" height="40" fill="#DCCFB4"/><rect x="520" y="110" width="40" height="40" fill="#DCCFB4"/>'))
P['sacre-coeur'] = ('Sacré-Cœur', svg(sun(480, 70, 32) + '<path d="M0 330q300 -120 600 0v70H0z" fill="#6FA36A"/>' +
    f'<rect x="200" y="200" width="200" height="110" fill="#F7F4EC"/>'
    + ''.join(f'<path d="M{cx-r} {b}a{r} {r*1.2} 0 0 1 {2*r} 0z" fill="#F7F4EC"/><rect x="{cx-2}" y="{b-r*1.2-18}" width="4" height="18" fill="#F7F4EC"/>' for cx, b, r in [(300, 200, 62), (225, 214, 26), (375, 214, 26)])
    + f'<rect x="420" y="140" width="34" height="170" fill="#F7F4EC"/><path d="M416 140l21 -40l21 40z" fill="#F7F4EC"/>'
    + ''.join(f'<path d="M{x} 310v-40q16 -22 32 0v40" fill="{N}" opacity=".35"/>' for x in (230, 284, 338))
    + '<path d="M120 400l120 -90h120l120 90" fill="#E8DCC4"/>', bg='#9FD0E0'))
P['place-du-tertre'] = ('Place du Tertre', svg(f'<rect width="600" height="400" fill="#F0E8D6"/>' +
    ''.join(f'<path d="M{x} 70h150l-12 40H{x+12}z" fill="{c}"/>' for x, c in [(0, '#B3261E'), (150, '#2F6B3A'), (300, '#B3261E'), (450, '#2F6B3A')])
    + ground(300, '#BFB4A0')
    + ''.join(f'<g transform="translate({x} 150)"><path d="M10 160L40 0M70 160L40 0M40 0v170" stroke="#6B4F3A" stroke-width="6"/>'
              f'<rect x="0" y="30" width="80" height="70" fill="#fff"/><rect x="6" y="36" width="68" height="58" fill="{c}"/><circle cx="{30}" cy="{56}" r="10" fill="{S}"/></g>'
              for x, c in [(70, '#7FB7D6'), (260, '#F2A6B8'), (450, '#9ED39A')])
    + '<circle cx="200" cy="230" r="16" fill="#2B2B2B"/><rect x="186" y="246" width="28" height="56" rx="10" fill="#2B2B2B"/><ellipse cx="200" cy="216" rx="20" ry="6" fill="#B3261E"/>', bg='#F0E8D6'))
P['moulin-rouge'] = ('Moulin Rouge', svg('<rect width="600" height="400" fill="#1B1E3A"/>' +
    ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff"/>' for x, y in [(40, 40), (120, 80), (520, 50), (560, 120), (300, 30)])
    + '<rect x="80" y="230" width="440" height="110" fill="#B3261E"/><rect x="80" y="230" width="440" height="22" fill="#F2D06B"/>'
    + '<rect x="250" y="120" width="100" height="120" fill="#B3261E"/><circle cx="300" cy="130" r="10" fill="#F2D06B"/>'
    + ''.join(f'<rect x="296" y="40" width="8" height="90" rx="4" fill="#E85C4A" transform="rotate({a} 300 130)"/>' for a in (45, 135, 225, 315))
    + ''.join(f'<circle cx="{x}" cy="241" r="5" fill="#fff"/>' for x in range(96, 520, 24))
    + ground(340, '#2B2E4A'), bg='#1B1E3A'))
P['place-des-vosges'] = ('Place des Vosges', svg(sun(300, 60, 30) +
    ''.join(f'<rect x="{x}" y="110" width="150" height="200" fill="#C0645A"/><path d="M{x-4} 110l14 -30h122l14 30z" fill="{ROOF}"/>'
            + ''.join(f'<rect x="{x+16+i*44}" y="{y}" width="24" height="30" fill="{C}"/>' for i in range(3) for y in (130, 180))
            + ''.join(f'<path d="M{x+6+i*48} 310v-50q20 -28 40 0v50" fill="{N}" opacity=".45"/>' for i in range(3)) for x in (0, 150, 300, 450))
    + ground(310, '#9DC88D') + ''.join(tree(x, 300, 26, '#4E8A4A') for x in (90, 300, 510))))
P['pantheon'] = ('Panthéon', svg(sun(480, 80, 32) + ground(320, '#D9CDB4') +
    f'<rect x="150" y="200" width="300" height="120" fill="{CREAM_STONE}"/><path d="M140 200L300 140L460 200z" fill="#DCCFB4"/>'
    + ''.join(f'<rect x="{x}" y="210" width="16" height="110" fill="#F4ECDA"/>' for x in range(166, 440, 34))
    + f'<rect x="250" y="80" width="100" height="60" fill="{CREAM_STONE}"/><path d="M240 80a60 70 0 0 1 120 0z" fill="#C9BEA4"/><rect x="296" y="-2" width="8" height="14" fill="#C9BEA4"/>'))
P['luxembourg'] = ('Luxembourg Gardens', svg(sun(120, 70, 30) +
    hauss(160, 120, 280, 120, '#E8DCC4') + ground(240, '#D9CDB4') +
    '<ellipse cx="300" cy="320" rx="200" ry="50" fill="#5FA8B8"/>'
    + ''.join(f'<g transform="translate({x} {y})"><path d="M0 0h40l-6 10h-28z" fill="#6B4F3A"/><path d="M20 0v-34l18 26z" fill="{c}"/></g>' for x, y, c in [(200, 320, O), (320, 300, '#fff'), (380, 334, T)])
    + ''.join(f'<g transform="translate({x} 260)" fill="#2F6B3A"><rect width="26" height="5"/><rect y="-22" width="5" height="22"/><rect y="5" width="4" height="18"/><rect x="22" y="5" width="4" height="18"/></g>' for x in (40, 80, 520, 556))))

F = {}
F['croissant'] = ('Croissant', svg(table('#B48C65') + plate() +
    '<path d="M180 240q120 -150 240 0q-30 10 -40 -10q-80 -70 -160 0q-10 20 -40 10z" fill="#D9973A"/>'
    + ''.join(f'<path d="M{x} {y}q10 -30 30 -40" stroke="#A8651E" stroke-width="5" fill="none"/>' for x, y in [(240, 210), (290, 196), (340, 206)])
    + '<g transform="translate(480 250)"><ellipse cx="0" cy="40" rx="50" ry="10" fill="#fff"/><path d="M-30 -10h60l-6 50h-48z" fill="#fff"/><ellipse cx="0" cy="-10" rx="30" ry="6" fill="#4A2A1A"/></g>'))
F['crepe'] = ('Crêpe', svg(table('#9C7452') + plate(300, 210, 160) +
    '<path d="M170 260L300 120L430 260z" fill="#E8B060"/><path d="M170 260L300 120L430 260" fill="none" stroke="#C98A3A" stroke-width="6"/>'
    '<path d="M250 230q50 -40 100 0" stroke="#5A2E1A" stroke-width="10" fill="none" stroke-linecap="round"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff"/>' for x, y in [(260, 200), (300, 180), (340, 210), (290, 230)])))
F['steak-frites'] = ('Steak-frites', svg(table('#7A5236') + plate(300, 210, 165) +
    '<ellipse cx="250" cy="210" rx="90" ry="60" fill="#6B2E1E"/><path d="M190 200l120 -20M200 230l110 -20" stroke="#3E1A10" stroke-width="6"/>'
    + ''.join(f'<rect x="{360+i*12}" y="{150+(i%3)*10}" width="12" height="100" rx="4" fill="#F2C14E" transform="rotate({-15+i*6} {366+i*12} 200)"/>' for i in range(7))
    + '<circle cx="250" cy="200" r="14" fill="#5A8A3A"/>'))
F['macarons'] = ('Macarons', svg(f'<rect width="600" height="400" fill="#F7E4EA"/>' +
    ''.join(f'<g transform="translate({x} {y})"><ellipse cx="0" cy="12" rx="52" ry="18" fill="{c}"/><rect x="-46" y="-6" width="92" height="14" fill="#F7F3E8"/><ellipse cx="0" cy="-10" rx="52" ry="18" fill="{c}"/></g>'
            for x, y, c in [(150, 140, '#F2A6B8'), (300, 120, '#9ED39A'), (450, 140, '#C9A0DC'), (220, 270, '#F7E3A0'), (380, 270, '#8BC6E8')]), bg='#F7E4EA'))
F['baguette'] = ('Jambon-beurre baguette', svg(table('#C9A27A') +
    '<rect x="80" y="160" width="440" height="90" rx="45" fill="#D9973A"/>'
    + ''.join(f'<path d="M{x} 175q20 30 40 60" stroke="#A8651E" stroke-width="6" fill="none"/>' for x in (130, 210, 290, 370, 450))
    + '<path d="M100 250h400" stroke="#F2A6B8" stroke-width="14"/><path d="M110 262h380" stroke="#F7E3A0" stroke-width="8"/>'))

BUY = {}
BUY['cheese'] = ('French cheese', svg(table('#B48C65') +
    '<path d="M100 300l160 -120v120z" fill="#F7D774"/><path d="M100 300h160" stroke="#E0B84A" stroke-width="10"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E0B84A"/>' for x, y, r in [(200, 270, 10), (230, 240, 7), (175, 288, 6)])
    + '<ellipse cx="420" cy="270" rx="110" ry="40" fill="#F4F1EA"/><rect x="310" y="210" width="220" height="60" fill="#F4F1EA"/><ellipse cx="420" cy="210" rx="110" ry="40" fill="#FBF9F3"/>'
    + '<path d="M420 210l90 20v40l-90 -20z" fill="#F7E7A8"/>'))
BUY['perfume'] = ('Perfume', svg(f'<rect width="600" height="400" fill="#EFE3F2"/>' +
    '<rect x="200" y="160" width="200" height="190" rx="30" fill="#C9A0DC" opacity=".85"/><rect x="220" y="230" width="160" height="100" rx="20" fill="#A870C8" opacity=".6"/>'
    '<rect x="268" y="120" width="64" height="44" rx="8" fill="#D9A93A"/><rect x="250" y="80" width="100" height="44" rx="10" fill="#2B2B2B"/>'
    '<rect x="240" y="200" width="120" height="30" rx="4" fill="#fff"/>', bg='#EFE3F2'))
BUY['prints'] = ('Prints from the bouquinistes', svg(sea(300, SEA) +
    '<rect x="60" y="200" width="480" height="100" fill="#2F6B3A"/><path d="M50 200h500l-20 -50H70z" fill="#2F6B3A"/>'
    + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff"/><rect x="{x+6}" y="{y+6}" width="{w-12}" height="{h-12}" fill="{c}"/>'
              for x, y, w, h, c in [(90, 210, 90, 70, '#7FB7D6'), (200, 205, 70, 85, '#F2A6B8'), (290, 210, 110, 70, '#F7E3A0'), (420, 205, 90, 85, '#9ED39A')])
    + eiffel(320, 270, 50, '#2B2B2B')))
BUY['wine'] = ('French wine', svg(table('#7A5236') +
    '<rect x="170" y="140" width="70" height="220" rx="18" fill="#3A1020"/><rect x="190" y="70" width="30" height="80" fill="#3A1020"/><rect x="180" y="220" width="50" height="70" fill="#F4F1EA"/>'
    '<path d="M330 150h100q0 90 -50 100q-50 -10 -50 -100z" fill="#F4F1EA" opacity=".8"/><path d="M336 200h88q-6 46 -44 50q-38 -4 -44 -50z" fill="#8E1B3A"/>'
    '<rect x="376" y="250" width="8" height="90" fill="#F4F1EA"/><ellipse cx="380" cy="344" rx="40" ry="8" fill="#F4F1EA"/>'))

SKY_P = ('Paris skyline at sunset', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 420" role="img" aria-label="Paris skyline at sunset">'
    f'<rect width="560" height="420" fill="{N}"/><circle cx="150" cy="150" r="70" fill="{S}"/>'
    + eiffel(380, 320, 260, DARK)
    + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{320-y}" fill="{MID}"/><path d="M{x-3} {y}l8 -18h{w-10}l8 18z" fill="{MID}"/>' for x, y, w in [(0, 250, 90), (90, 270, 80), (180, 240, 100), (470, 260, 90)])
    + f'<rect y="320" width="560" height="100" fill="#0F3158"/><path d="M40 350h70M200 372h90M380 345h80" stroke="{S}" stroke-width="4" opacity=".6"/></svg>')

ALL = {**{k: v for k, v in P.items()}, **F, **BUY}
ALL = {k: (t, s) for k, (t, s) in ALL.items()}
