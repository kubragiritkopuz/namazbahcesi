# -*- coding: utf-8 -*-
"""Namaz duruşları için sade, yüzsüz SVG figürleri (kadın / erkek).
Yan görünümlerde figür sağa (kıbleye) bakar. viewBox 0 0 160 160, zemin y=148."""

P = {
    'kadin': dict(hijab='#b8506b', hijab2='#9c3f59', dress='#efc3cd', dress2='#e2a9b7',
                  skin='#f3d4c2', rug='#e3ecdd', rug2='#5f805d'),
    'erkek': dict(shirt='#3f7d5e', shirt2='#2f6b4f', pants='#5b6a61', pants2='#4a574f',
                  cap='#fffdf5', skin='#e8c2a4', rug='#efe7d6', rug2='#8a6a3d'),
}


def rug(c, side=False):
    if side:
        return (f'<rect x="14" y="147" width="132" height="6" rx="3" fill="{c["rug"]}" stroke="{c["rug2"]}" stroke-width="1.5"/>')
    return (f'<rect x="34" y="138" width="92" height="16" rx="4" fill="{c["rug"]}" stroke="{c["rug2"]}" stroke-width="1.5"/>'
            f'<path d="M80 141 L90 146 L80 151 L70 146Z" fill="none" stroke="{c["rug2"]}" stroke-width="1.2"/>')


def L(x1, y1, x2, y2, col, w):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'


def PL(pts, col, w):
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts)
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'


def C(x, y, r, col):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'


def E(x, y, rx, ry, col, rot=0):
    t = f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}"{t}/>'


def oklar(col):
    # Kişinin sağı, önden bakınca resmin solundadır.
    s = f'<path d="M58 18 Q40 22 34 40" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M28 34 L34 42 L40 35" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<path d="M102 18 Q120 22 126 40" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M120 35 L126 42 L132 34" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<text x="30" y="60" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="12" fill="{col}">1 sağ</text>'
    s += f'<text x="130" y="60" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="12" fill="{col}">2 sol</text>'
    return s


# ---------------- ERKEK ----------------
def erkek_ayakta(arms):
    c = P['erkek']
    s = rug(c)
    s += L(74, 98, 73, 140, c['pants'], 12) + L(86, 98, 87, 140, c['pants2'], 12)
    s += E(71, 143, 7, 4, c['skin']) + E(89, 143, 7, 4, c['skin'])
    s += f'<rect x="76" y="40" width="8" height="10" fill="{c["skin"]}"/>'
    s += f'<path d="M62 50 Q80 44 98 50 L100 100 L60 100Z" fill="{c["shirt"]}"/>'
    s += C(80, 30, 13, c['skin'])
    s += f'<path d="M67 27 A13 11 0 0 1 93 27 Z" fill="{c["cap"]}" stroke="#d9d3c2" stroke-width="1"/>'
    if arms == 'yan':
        s += PL([(62, 55), (58, 78), (58, 96)], c['shirt2'], 9) + PL([(98, 55), (102, 78), (102, 96)], c['shirt2'], 9)
        s += C(58, 100, 4.5, c['skin']) + C(102, 100, 4.5, c['skin'])
    elif arms == 'tekbir':
        s += PL([(62, 55), (50, 70), (54, 44)], c['shirt2'], 9) + PL([(98, 55), (110, 70), (106, 44)], c['shirt2'], 9)
        s += f'<rect x="49" y="25" width="9" height="16" rx="4" fill="{c["skin"]}"/>'
        s += f'<rect x="102" y="25" width="9" height="16" rx="4" fill="{c["skin"]}"/>'
    elif arms == 'kiyam':
        s += PL([(62, 55), (58, 76), (76, 86)], c['shirt2'], 9) + PL([(98, 55), (102, 76), (84, 86)], c['shirt2'], 9)
        s += E(78, 87, 7, 4.5, c['skin']) + E(83, 85, 7, 4.5, c['skin'])
        s += L(70, 93, 90, 93, '#2a3a30', 1.5)
    return s


def erkek_ruku():
    c = P['erkek']
    s = rug(c, True)
    s += L(70, 94, 70, 142, c['pants'], 13)
    s += E(78, 145, 10, 3.5, c['skin'])
    s += f'<rect x="60" y="80" width="56" height="22" rx="10" fill="{c["shirt"]}"/>'
    s += C(126, 91, 12, c['skin'])
    s += f'<path d="M128 79 A12 12 0 0 1 128 103 Z" fill="{c["cap"]}" stroke="#d9d3c2" stroke-width="1"/>'
    s += PL([(106, 96), (90, 112), (74, 116)], c['shirt2'], 8) + C(72, 117, 4.5, c['skin'])
    return s


def erkek_secde():
    c = P['erkek']
    s = rug(c, True)
    s += PL([(30, 144), (62, 144)], c['pants2'], 11)
    s += f'<rect x="24" y="130" width="7" height="15" rx="3" fill="{c["skin"]}"/>'
    s += PL([(62, 142), (60, 112)], c['pants'], 14)
    s += f'<path d="M50 100 Q60 94 72 100 L114 128 Q116 142 104 142 L54 120Z" fill="{c["shirt"]}"/>'
    s += C(118, 136, 11, c['skin'])
    s += f'<path d="M110 128 A11 11 0 0 1 128 140 Z" fill="{c["cap"]}" stroke="#d9d3c2" stroke-width="1"/>'
    s += PL([(102, 132), (96, 138), (112, 145)], c['shirt2'], 7) + E(117, 145.5, 6, 2.5, c['skin'])
    return s


def erkek_oturus(bas='on'):
    c = P['erkek']
    s = rug(c, True)
    s += f'<rect x="44" y="128" width="7" height="18" rx="3" fill="{c["skin"]}"/>'
    s += PL([(54, 142), (104, 142)], c['pants2'], 12)
    s += PL([(62, 128), (104, 136)], c['pants'], 14)
    s += f'<path d="M50 126 L52 74 Q64 66 76 74 L76 130Z" fill="{c["shirt"]}"/>'
    s += f'<rect x="60" y="58" width="8" height="10" fill="{c["skin"]}"/>'
    s += C(64, 50, 12, c['skin'])
    s += f'<path d="M52 47 A12 10 0 0 1 76 47 Z" fill="{c["cap"]}" stroke="#d9d3c2" stroke-width="1"/>'
    s += PL([(66, 80), (74, 104), (92, 128)], c['shirt2'], 8) + E(95, 129, 6, 3.5, c['skin'])
    return s


def erkek_selam():
    c = P['erkek']
    s = rug(c)
    s += f'<path d="M44 128 Q80 112 116 128 L120 142 L40 142Z" fill="{c["pants"]}"/>'
    s += f'<rect x="76" y="40" width="8" height="10" fill="{c["skin"]}"/>'
    s += f'<path d="M60 52 Q80 44 100 52 L102 124 L58 124Z" fill="{c["shirt"]}"/>'
    s += PL([(62, 56), (56, 96), (62, 122)], c['shirt2'], 9) + PL([(98, 56), (104, 96), (98, 122)], c['shirt2'], 9)
    s += E(64, 124, 7, 4, c['skin']) + E(96, 124, 7, 4, c['skin'])
    s += C(80, 30, 13, c['skin'])
    s += f'<path d="M67 27 A13 11 0 0 1 93 27 Z" fill="{c["cap"]}" stroke="#d9d3c2" stroke-width="1"/>'
    s += oklar(c['shirt2'])
    return s


# ---------------- KADIN ----------------
def kadin_ayakta(arms):
    c = P['kadin']
    s = rug(c)
    s += f'<path d="M64 60 L56 142 L104 142 L96 60Z" fill="{c["dress"]}"/>'
    s += E(72, 143, 7, 3.5, c['skin']) + E(88, 143, 7, 3.5, c['skin'])
    s += f'<path d="M80 13 C64 13 59 26 59 38 C55 50 53 66 55 86 L105 86 C107 66 105 50 101 38 C101 26 96 13 80 13Z" fill="{c["hijab"]}"/>'
    s += E(80, 33, 9, 11, c['skin'])
    if arms == 'yan':
        s += f'<path d="M56 84 L55 104 L61 104 L62 84Z" fill="{c["dress2"]}"/><path d="M104 84 L105 104 L99 104 L98 84Z" fill="{c["dress2"]}"/>'
        s += E(58, 107, 4, 5, c['skin']) + E(102, 107, 4, 5, c['skin'])
    elif arms == 'tekbir':
        s += PL([(60, 74), (50, 66), (50, 56)], c['hijab2'], 9) + PL([(100, 74), (110, 66), (110, 56)], c['hijab2'], 9)
        s += f'<rect x="45.5" y="42" width="9" height="15" rx="4" fill="{c["skin"]}"/>'
        s += f'<rect x="105.5" y="42" width="9" height="15" rx="4" fill="{c["skin"]}"/>'
    elif arms == 'kiyam':
        s += PL([(58, 80), (66, 70), (76, 66)], c['hijab2'], 9) + PL([(102, 80), (94, 70), (84, 66)], c['hijab2'], 9)
        s += E(78, 65, 7, 4.5, c['skin']) + E(83, 63, 7, 4.5, c['skin'])
    return s


def kadin_ruku():
    c = P['kadin']
    s = rug(c, True)
    s += f'<path d="M58 88 L84 96 L86 118 L82 144 L58 144 L64 116Z" fill="{c["dress"]}"/>'
    s += E(84, 145, 9, 3, c['skin'])
    s += f'<path d="M58 96 Q58 84 72 80 L106 70 Q117 68 119 77 Q119 85 108 86 L80 99 Q64 106 58 96Z" fill="{c["hijab"]}"/>'
    s += C(116, 76, 11, c['hijab'])
    s += E(123, 82, 3.5, 7, c['skin'], -35)
    s += PL([(100, 84), (92, 100), (84, 114)], c['hijab2'], 8) + E(84, 116, 4, 5, c['skin'])
    return s


def kadin_secde():
    c = P['kadin']
    s = rug(c, True)
    s += f'<path d="M30 146 L36 132 L68 128 L72 146Z" fill="{c["dress"]}"/>'
    s += E(28, 143, 4, 6, c['skin'])
    s += f'<path d="M48 126 Q52 110 66 112 L104 128 Q112 134 106 144 L60 144 Q48 140 48 126Z" fill="{c["hijab"]}"/>'
    s += C(114, 137, 10, c['hijab'])
    s += E(121, 143, 3, 5, c['skin'], -40)
    s += PL([(98, 138), (106, 145.5)], c['hijab2'], 6) + E(112, 146, 6, 2.5, c['skin'])
    return s


def kadin_oturus():
    c = P['kadin']
    s = rug(c, True)
    s += E(40, 143, 9, 3.5, c['skin']) + E(48, 145, 8, 3, c['skin'])
    s += f'<path d="M46 146 Q50 124 70 122 L104 132 Q110 140 104 146Z" fill="{c["dress"]}"/>'
    s += f'<path d="M48 100 L46 132 L84 132 L82 100Z" fill="{c["dress"]}"/><path d="M64 37 C51 37 47 48 47 58 C44 72 44 92 47 108 L82 108 C85 92 84 72 81 58 C81 48 77 37 64 37Z" fill="{c["hijab"]}"/>'
    s += E(72, 55, 5, 9, c['skin'])
    s += PL([(70, 86), (80, 110), (94, 128)], c['hijab2'], 8) + E(97, 129, 6, 3.5, c['skin'])
    return s


def kadin_selam():
    c = P['kadin']
    s = rug(c)
    s += f'<path d="M42 128 Q80 112 118 128 L122 142 L38 142Z" fill="{c["dress"]}"/>'
    s += f'<path d="M57 92 L51 128 L109 128 L103 92Z" fill="{c["dress"]}"/><path d="M80 13 C64 13 59 26 59 38 C55 54 53 76 55 100 L105 100 C107 76 105 54 101 38 C101 26 96 13 80 13Z" fill="{c["hijab"]}"/>'
    s += E(76, 33, 7, 11, c['skin'])
    s += E(62, 128, 7, 4, c['skin']) + E(98, 128, 7, 4, c['skin'])
    s += oklar(c['hijab2'])
    return s


def erkek_dua():
    c = P['erkek']
    s = rug(c)
    s += f'<path d="M44 128 Q80 112 116 128 L120 142 L40 142Z" fill="{c["pants"]}"/>'
    s += f'<rect x="76" y="40" width="8" height="10" fill="{c["skin"]}"/>'
    s += f'<path d="M60 52 Q80 44 100 52 L102 124 L58 124Z" fill="{c["shirt"]}"/>'
    s += PL([(62, 56), (56, 84), (68, 76)], c['shirt2'], 9) + PL([(98, 56), (104, 84), (92, 76)], c['shirt2'], 9)
    s += E(71, 72, 8, 4.5, c['skin'], -20) + E(89, 72, 8, 4.5, c['skin'], 20)
    s += C(80, 30, 13, c['skin'])
    s += f'<path d="M67 27 A13 11 0 0 1 93 27 Z" fill="{c["cap"]}" stroke="#d9d3c2" stroke-width="1"/>'
    return s


def kadin_dua():
    c = P['kadin']
    s = rug(c)
    s += f'<path d="M42 128 Q80 112 118 128 L122 142 L38 142Z" fill="{c["dress"]}"/>'
    s += f'<path d="M57 92 L51 128 L109 128 L103 92Z" fill="{c["dress"]}"/><path d="M80 13 C64 13 59 26 59 38 C55 54 53 76 55 100 L105 100 C107 76 105 54 101 38 C101 26 96 13 80 13Z" fill="{c["hijab"]}"/>'
    s += E(80, 33, 9, 11, c['skin'])
    s += PL([(58, 92), (62, 84), (70, 80)], c['hijab2'], 9) + PL([(102, 92), (98, 84), (90, 80)], c['hijab2'], 9)
    s += E(72, 76, 8, 4.5, c['skin'], -20) + E(88, 76, 8, 4.5, c['skin'], 20)
    return s


def figur(cins, poz):
    if cins == 'erkek':
        m = {'niyet': lambda: erkek_ayakta('yan'), 'tekbir': lambda: erkek_ayakta('tekbir'),
             'kiyam': lambda: erkek_ayakta('kiyam'), 'ruku': erkek_ruku, 'kavme': lambda: erkek_ayakta('yan'),
             'secde': erkek_secde, 'oturus': erkek_oturus, 'selam': erkek_selam, 'dua': erkek_dua}
    else:
        m = {'niyet': lambda: kadin_ayakta('yan'), 'tekbir': lambda: kadin_ayakta('tekbir'),
             'kiyam': lambda: kadin_ayakta('kiyam'), 'ruku': kadin_ruku, 'kavme': lambda: kadin_ayakta('yan'),
             'secde': kadin_secde, 'oturus': kadin_oturus, 'selam': kadin_selam, 'dua': kadin_dua}
    return f'<svg viewBox="0 0 160 160" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{m[poz]()}</svg>'


if __name__ == '__main__':
    import sys
    out = ['<html><body style="margin:0;background:#fff;display:flex;flex-wrap:wrap;width:1280px">']
    for g in ('kadin', 'erkek'):
        for p in ('niyet', 'tekbir', 'kiyam', 'ruku', 'secde', 'oturus', 'selam'):
            out.append(f'<div style="width:180px;height:180px;border:1px solid #eee">{figur(g, p)}</div>')
    out.append('</body></html>')
    open(sys.argv[1], 'w').write(''.join(out))
