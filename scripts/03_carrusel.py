"""PARALELO SUR #07 · El viaje del manganeso · carrusel de Instagram en tres placas de 1080 x 1350.
Placa 1: el recorrido y el perfil. Placa 2: lo que se midió. Placa 3: qué pasó y a quién le llega. SVG con capas para Inkscape."""
import sys
sys.path.insert(0, 'scripts')
from mapa07 import *
W, H, N = 1080, 1350, 3
mg = hechos['manganeso_mg_l']
def cabecera(o, kicker, n):
    o.append('<g inkscape:groupmode="layer" inkscape:label="Cabecera">' + T(kicker, 42, 60, 19, CP, TINTA, track=0.5))
    o.append(f'<image x="{W-40-250}" y="30" width="250" height="48" xlink:href="{b64("identidad/paralelosur_firma_oscura.png")}"/>')
    o.append(T(f'{n}/{N}', W - 42, 1322, 19, CP, TINTA, 'end', track=1) + '</g>')
def titulo(o, partes, s, y0=104, x0=40):
    yt = y0 + s * 0.80; x = x0
    o.append('<g inkscape:groupmode="layer" inkscape:label="Título">')
    for t, r in partes:
        w = ancho(t, s, AN)
        if r: o.append(f'<rect x="{x - 10:.1f}" y="{yt - s*0.80 - 8:.1f}" width="{w + 20:.1f}" height="{s*0.80 + 16:.1f}" fill="{AMA}" filter="url(#desgaste_suave)"/>')
        x += w
    o.append('<g filter="url(#desgaste)">' + T(''.join(p for p, _ in partes), x0, yt, s, AN, TINTA) + '</g></g>')
    return yt
def sigue(o, txt, y=1322):
    o.append(T(txt, 40, y, 19, FM, TINTA) + f'<path d="M{40 + ancho(txt, 19, FM) + 14:.1f},{y-6} h34 m-12,-9 l12,9 l-12,9" fill="none" stroke="{TINTA}" stroke-width="3"/>')

# ============================================================ PLACA 1: EL RECORRIDO
o = inicio(W, H, 71)
cabecera(o, 'PARALELO SUR #07  ·  SANTIAGO DE CHILE  ·  INFORME', 1)
yt = titulo(o, [('EL VIAJE DEL ', False), ('MANGANESO', True)], s=80, y0=100)
txt, yp = parrafo(f'Desde el 25 de noviembre, la mina Los Bronces volcó agua con metales al río San Francisco. Este es el camino de esa agua: {num(res["km_total"])} km hasta el mar.',
                  40, yt + 48, 25, FM, TINTA, 1000, 33)
o.append(txt)
m = Mapa(0, yp + 22, 1080)
o.append(m.capas())
o.append(f'<rect x="0" y="{m.y0:.1f}" width="1080" height="{m.h:.1f}" fill="none" stroke="{TINTA}" stroke-width="3"/>')
r = []
x, y = m.N('Mina Los Bronces'); r.append(rot('MINA LOS BRONCES', x - 30, y + 6, 20, a='end'))
x, y = m.P(373500, 6318000); r.append(rot('RÍO SAN', x - 12, y, 19, a='end') + rot('FRANCISCO', x - 12, y + 22, 19, a='end'))
x, y = m.P(372000, 6294500); r.append(rot('AGUA POTABLE', x, y, 19, a='middle') + T('Lo Barnechea, Vitacura', x, y + 24, 19, FM, TINTA, 'middle', halo=PAPEL) + T('y Las Condes', x, y + 46, 19, FM, TINTA, 'middle', halo=PAPEL))
x, y = m.N('Santiago centro'); r.append(punto(x, y, 6) + rot('SANTIAGO', x + 4, y + 34, 22, a='middle'))
x, y = m.P(331000, 6296500); r.append(rot('RÍO MAPOCHO', x - 14, y, 19, a='end'))
x, y = m.P(321000, 6261000); r.append(rot('RIEGO', x, y, 19, a='middle') + T('Peñaflor, Talagante', x, y + 24, 19, FM, TINTA, 'middle', halo=PAPEL) + T('y El Monte', x, y + 46, 19, FM, TINTA, 'middle', halo=PAPEL))
x, y = m.P(285000, 6265500); r.append(rot('RÍO MAIPO', x, y, 19, a='middle'))
x, y = m.N('San Antonio'); r.append(punto(x, y, 5) + rot('SAN ANTONIO', x + 12, y + 2, 19))
x, y = m.P(253200, 6300000); r.append(T('PACÍFICO', x, y, 19, CP, TINTA, 'middle', track=2, rot=-90))
o.append('<g inkscape:groupmode="layer" inkscape:label="Rótulos">' + ''.join(r) + '</g>')
# leyenda
yl = m.y0 + m.h + 40
L = ['<g inkscape:groupmode="layer" inkscape:label="Leyenda">']
L.append(f'<path d="M40,{yl-7} h56" stroke="{CARTA}" stroke-width="12" stroke-linecap="round"/><path d="M40,{yl-7} h56" stroke="{ROJO}" stroke-width="7" stroke-linecap="round"/>')
L.append(T('metales sobre la norma', 108, yl, 20, FM, TINTA))
L.append(f'<path d="M40,{yl+29} h56" stroke="{CARTA}" stroke-width="12" stroke-linecap="round"/><path d="M40,{yl+29} h56" stroke="{ROJO}" stroke-width="7" stroke-dasharray="14 8"/>')
L.append(T('río abajo, en alerta', 108, yl + 36, 20, FM, TINTA))
L.append(f'<rect x="420" y="{yl-19}" width="44" height="22" fill="{AMA}" opacity="0.6" stroke="{TINTA}" stroke-width="2"/>' + T('sin agua del Mapocho', 476, yl, 20, FM, TINTA))
L.append(f'<rect x="420" y="{yl+17}" width="44" height="22" fill="url(#rayas)" stroke="{TINTA}" stroke-width="2"/>' + T('riego cortado', 476, yl + 36, 20, FM, TINTA))
L.append(f'<rect x="760" y="{yl-19}" width="44" height="22" fill="{GRAF}" opacity="0.6"/>' + T('ciudad', 816, yl, 20, FM, TINTA))
L.append(f'<rect x="760" y="{yl+17}" width="44" height="22" fill="{TINTA}"/>' + T('mina', 816, yl + 36, 20, FM, TINTA))
L.append('</g>')
o.append(''.join(L))
o[0] = o[0].replace('</defs>', f'<pattern id="rayas" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="9" height="9" fill="{CARTA}"/><rect width="4" height="9" fill="{AMA}"/></pattern></defs>')
# perfil
yq = yl + 74
o.append(f'<rect x="40" y="{yq}" width="1000" height="5" fill="{TINTA}"/>' + T(f'CASI {num(round(res["altura_mina"], -2))} METROS DE BAJADA', 40, yq + 38, 24, ST, TINTA, track=1))
g, X, Y = perfil_svg(60, yq + 74, 960, 1290 - (yq + 74) - 42, 19)
o.append(g)
sigue(o, 'Lo que se midió, en la siguiente')
o.append('</svg>')
open('diseno/paralelosur_07_1_mapa.svg', 'w').write('\n'.join(o))
print('placa 1: mapa', round(m.y0), round(m.y0 + m.h), '· leyenda', round(yl), '· perfil', round(yq))

# ============================================================ PLACA 2: LO QUE SE MIDIÓ
import math
o = inicio(W, H, 83)
cabecera(o, 'PARALELO SUR #07  ·  EL VIAJE DEL MANGANESO', 2)
yt = titulo(o, [('LO QUE SE ', False), ('MIDIÓ', True)], s=96)
norma = mg['norma_riego']['valor']
txt, y = parrafo(f'El manganeso es uno de los metales que llegaron al río. Para regar, la norma chilena permite hasta {num(norma, 1)} miligramos por litro. Esto se midió en tres puntos del recorrido:',
                 40, yt + 52, 26, FM, TINTA, 1000, 34)
o.append(txt)
filas = [('ESTERO SAN FRANCISCO', mg['estero_san_francisco']['max'], f'Al lado de la mina. Las muestras dieron entre {mg["estero_san_francisco"]["min"]} y {mg["estero_san_francisco"]["max"]} mg por litro.'),
         ('MAPOCHO EN LOS ALMENDROS', mg['mapocho_los_almendros']['valor'], f'Ya en Lo Barnechea, donde nace el Mapocho: {num(mg["mapocho_los_almendros"]["valor"])} mg por litro.'),
         ('TOMA DE AGUA POTABLE', mg['captacion_aguas_andinas']['valor'], f'Donde Aguas Andinas toma agua del Mapocho: {num(mg["captacion_aguas_andinas"]["valor"], 2)} mg por litro. Lo normal es menos de {num(mg["captacion_aguas_andinas"]["habitual_menos_de"], 1)}.')]
BX, BW = 40, 1000
LX = lambda v: BX + math.log10(v) / 3 * BW            # 1 vez a 1000 veces la norma
o.append('<g inkscape:groupmode="layer" inkscape:label="Barras">')
y += 40
for rotulo, v, texto in filas:
    veces = v / norma
    o.append(f'<rect x="40" y="{y}" width="1000" height="5" fill="{TINTA}"/>' + T(rotulo, 40, y + 40, 24, ST, TINTA, track=1))
    yb = y + 62; hb = 70
    o.append(f'<rect x="{BX}" y="{yb}" width="{LX(veces) - BX:.1f}" height="{hb}" fill="{ROJO}" filter="url(#desgaste_suave)"/>')
    cif = ('HASTA ' if rotulo.startswith('ESTERO') else '') + f'{num(veces)} VECES'
    wc = ancho(cif, 58, AN)
    xc = LX(veces) - wc - 18 if LX(veces) - BX > wc + 40 else LX(veces) + 16
    o.append(T(cif, xc, yb + hb / 2 + 22, 58, AN, CARTA if xc < LX(veces) else TINTA))
    txt, y = parrafo(texto, 40, yb + hb + 36, 23, FR, TINTA, 1000, 30)
    o.append(txt); y += 52
# escala
o.append(f'<line x1="{BX}" y1="{y}" x2="{BX + BW}" y2="{y}" stroke="{TINTA}" stroke-width="2"/>')
for v, t in ((1, 'la norma'), (10, '10 veces'), (100, '100 veces'), (1000, '1.000 veces')):
    o.append(f'<line x1="{LX(v):.1f}" y1="{y - 8}" x2="{LX(v):.1f}" y2="{y + 8}" stroke="{TINTA}" stroke-width="2"/>')
    o.append(T(t, LX(v), y + 34, 20, FM, TINTA, 'start' if v == 1 else ('end' if v == 1000 else 'middle')))
o.append(T('Escala logarítmica: cada marca es 10 veces la anterior.', 40, y + 66, 19, FR, GRIS))
o.append('</g>')
yn = y + 112
o.append(f'<g inkscape:groupmode="layer" inkscape:label="Nota"><rect x="40" y="{yn}" width="1000" height="5" fill="{TINTA}"/>')
txt, yf = parrafo('También midieron cobre y cadmio por encima de la norma de riego, y agua ácida. El gobierno y Aguas Andinas dicen que el agua de la canilla es segura porque se dejó de tomar agua del Mapocho.',
                  40, yn + 42, 23, FM, TINTA, 1000, 30)
o.append(txt + '</g>')
fx = ['Fuentes: resolución de la SMA (Emol, 9/12), Dra. Elizabeth Lam, CITRAM-UCN (Reporte Minero), Aguas Andinas ante el Senado (Emol, 14/12).']
txt, _ = parrafo(fx[0], 40, 1250, 19, FR, GRIS, 1000, 24); o.append(txt)
sigue(o, 'Qué pasó y a quién le llega', 1322)
o.append('</svg>')
open('diseno/paralelosur_07_2_mediciones.svg', 'w').write('\n'.join(o))
print('placa 2: hasta', round(yf))

# ============================================================ PLACA 3: QUÉ PASÓ Y A QUIÉN LE LLEGA
o = inicio(W, H, 97)
cabecera(o, 'PARALELO SUR #07  ·  EL VIAJE DEL MANGANESO', 3)
yt = titulo(o, [('QUÉ ', False), ('PASÓ', True)], s=96)
o.append('<g inkscape:groupmode="layer" inkscape:label="Cronología">')
y = yt + 50
xs = 40; xt = 190
y_ini = y
for f, t in hechos['cronologia']:
    wf = ancho(f, 24, ST, 1) + 20
    o.append(f'<rect x="{xs}" y="{y}" width="{wf:.0f}" height="38" fill="{TINTA}"/>' + T(f, xs + 10, y + 28, 24, ST, AMA, track=1))
    txt, yy = parrafo(t, xt, y + 27, 23, FM, TINTA, 1040 - xt, 30)
    o.append(txt); y = yy + 26
o.append('</g>')
o.append('<g inkscape:groupmode="layer" inkscape:label="A quién le llega">')
ya = y + 18
o.append(f'<rect x="40" y="{ya}" width="1000" height="5" fill="{TINTA}"/>' + T('A QUIÉN LE LLEGA', 40, ya + 42, 28, ST, TINTA, track=1))
ap, rg = hechos['agua_potable'], hechos['riego']
cols = [(f'{ap["plantas_detenidas"]} DE {ap["plantas_total"]}', f'plantas de agua potable detenidas. Abastecen a Lo Barnechea, Vitacura y Las Condes, que ahora reciben agua del Maipo y de pozos.'),
        (f'{rg["canales"]}', f'canales de riego cerrados en el Mapocho. Cerca de {num(rg["hectareas"])} hectáreas, sobre todo en El Monte, Talagante y Peñaflor.'),
        ('EL MAR', 'Valparaíso anunció muestras en San Antonio y Santo Domingo, donde el Maipo llega al mar y hay humedales con miles de aves.')]
cw = 310; yb = ya + 80; ymax = yb
for i, (cif, t) in enumerate(cols):
    x = 40 + i * (cw + 35)
    o.append(f'<rect x="{x - 6}" y="{yb - 4}" width="{ancho(cif, 70, AN) + 12:.0f}" height="66" fill="{AMA}" filter="url(#desgaste_suave)"/>')
    o.append('<g filter="url(#desgaste_suave)">' + T(cif, x, yb + 56, 70, AN, TINTA) + '</g>')
    txt, yy = parrafo(t, x, yb + 100, 22, FM, TINTA, cw, 29); o.append(txt); ymax = max(ymax, yy)
o.append('</g>')
txt, yf = parrafo('Cómo se hizo: el recorrido sigue los ríos de OpenStreetMap; la altura sale del modelo Copernicus de 30 m; las comunas, de la BCN (geoBoundaries); la ciudad, de Kontur. Los números y fechas son de la SMA, Aguas Andinas, el gobierno y la prensa chilena (Emol, La Tercera, BioBioChile, El Desconcierto), al 23 de diciembre de 2026.',
                  40, max(ymax + 60, 1160), 19, FR, GRIS, 1000, 24)
o.append(txt)
o.append(T('Mapa en QGIS, diseño en Inkscape.', 40, 1322, 19, FM, TINTA))
o.append('</svg>')
open('diseno/paralelosur_07_3_que_paso.svg', 'w').write('\n'.join(o))
print('placa 3: cronología hasta', round(y), '· columnas hasta', round(ymax), '· método hasta', round(yf))
