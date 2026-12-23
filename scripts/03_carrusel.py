"""PARALELO SUR #07 · El viaje del manganeso · carrusel de Instagram en cinco placas de 1080 x 1350.
Placas 1 a 3: un solo mapa panorámico que se arma al deslizar, del mar a la mina, con el perfil de altura.
Placa 4: lo que se midió. Placa 5: qué pasó y a quién le llega. SVG con capas para Inkscape."""
import sys
sys.path.insert(0, 'scripts')
from mapa07 import *
W, H, N = 1080, 1350, 5
RAYAS = f'<pattern id="rayas" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="9" height="9" fill="{CARTA}"/><rect width="4" height="9" fill="{AMA}"/></pattern>'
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

# ============================================================ PLACAS 1 A 3: EL MAPA PANORÁMICO
# Un solo mapa de 3240 x 1350 partido en tres placas: al deslizar se arma entero, del mar (oeste) a la mina (este).
def tarjeta(x, y, w, h, fondo=CARTA):
    return (f'<rect x="{x + 8}" y="{y + 10}" width="{w}" height="{h}" fill="{TINTA}" opacity="0.25"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fondo}" stroke="{TINTA}" stroke-width="3"/>')
def nota(x, y, w, titulo, texto, s=23, lh=30):
    """Tarjeta con rótulo y texto; devuelve el svg y el alto."""
    lin = lineas(texto, s, FM, w - 44)
    h = 68 + len(lin) * lh + 6
    g = tarjeta(x, y, w, h) + T(titulo, x + 22, y + 44, 25, ST, TINTA, track=1)
    for i, l in enumerate(lin): g += T(l, x + 22, y + 84 + i * lh, s, FM, TINTA)
    return g, h
def guia(x1, y1, x2, y2):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{TINTA}" stroke-width="2.5"/>'
m = Mapa(0, 0, 3240, 'capas_carrusel')
P = []                                                   # todo en coordenadas del panorama (0 a 3240)
P.append(f'<rect x="0" y="0" width="3240" height="1350" fill="{MAR}"/>' + m.capas())

# --- placa 1: el mar, el título y la leyenda
T1 = ['<g inkscape:groupmode="layer" inkscape:label="Título">']
T1.append(f'<image x="40" y="36" width="250" height="48" xlink:href="{b64("identidad/paralelosur_firma_oscura.png")}"/>')
T1.append(T('PARALELO SUR #07  ·  SANTIAGO DE CHILE  ·  INFORME', 40, 128, 19, CP, TINTA, track=0.5))
s1, s2 = 112, 100
y1 = 150 + s1 * 0.8
T1.append('<g filter="url(#desgaste)">' + T('EL VIAJE', 40, y1, s1, AN, TINTA) + '</g>')
y2 = y1 + 22 + s2 * 0.8
xd = 40 + ancho('DEL ', s2, AN); wm = ancho('MANGANESO', s2, AN)
T1.append(f'<rect x="{xd - 10:.1f}" y="{y2 - s2*0.8 - 8:.1f}" width="{wm + 20:.1f}" height="{s2*0.8 + 16:.1f}" fill="{AMA}" filter="url(#desgaste_suave)"/>')
T1.append('<g filter="url(#desgaste)">' + T('DEL MANGANESO', 40, y2, s2, AN, TINTA) + '</g>')
txt, yp = parrafo(f'Desde el 25 de noviembre, la mina Los Bronces, de la minera Anglo American, volcó agua con metales al estero San Francisco, en la cordillera de Santiago de Chile. Esa agua bajó {num(res["km_total"])} km hasta el mar.',
                  40, y2 + 56, 25, FM, TINTA, 600, 33)
T1.append(txt)
wd = ancho('DESLIZÁ: DEL MAR A LA MINA', 22, ST, 1)
yd = yp + 24
T1.append(tarjeta(40, yd, wd + 96, 54, AMA) + T('DESLIZÁ: DEL MAR A LA MINA', 60, yd + 37, 22, ST, TINTA, track=1)
          + f'<path d="M{wd + 74:.0f},{yd + 27} h40 m-14,-11 l14,11 l-14,11" fill="none" stroke="{TINTA}" stroke-width="4"/>')
T1.append(T('OCÉANO PACÍFICO', 40, yd + 140, 20, CP, GRIS, track=4))
T1.append('</g>')
P.append(''.join(T1))
# leyenda
yl = 1066
L = ['<g inkscape:groupmode="layer" inkscape:label="Leyenda">' + tarjeta(40, yl, 640, 190)]
c1, c2 = 64, 360
def item(x, y, muestra, t): return muestra.format(x=x, y=y) + T(t, x + 70, y + 8, 20, FM, TINTA)
L.append(item(c1, yl + 46, '<path d="M{x},{y} h52" stroke="' + CARTA + '" stroke-width="12" stroke-linecap="round"/><path d="M{x},{y} h52" stroke="' + ROJO + '" stroke-width="7" stroke-linecap="round"/>', 'metales sobre la norma'))
L.append(item(c1, yl + 96, '<path d="M{x},{y} h52" stroke="' + CARTA + '" stroke-width="12" stroke-linecap="round"/><path d="M{x},{y} h52" stroke="' + ROJO + '" stroke-width="7" stroke-dasharray="14 8"/>', 'río abajo, en alerta'))
L.append(item(c1, yl + 146, '<rect x="{x}" y="' + str(yl + 135) + '" width="52" height="22" fill="' + TINTA + '"/>', 'mina'))
L.append(item(c2, yl + 46, '<rect x="{x}" y="' + str(yl + 35) + '" width="52" height="22" fill="' + AMA + '" opacity="0.6" stroke="' + TINTA + '" stroke-width="2"/>', 'sin agua del Mapocho'))
L.append(item(c2, yl + 96, '<rect x="{x}" y="' + str(yl + 85) + '" width="52" height="22" fill="url(#rayas)" stroke="' + TINTA + '" stroke-width="2"/>', 'riego cortado'))
L.append(item(c2, yl + 146, '<rect x="{x}" y="' + str(yl + 135) + '" width="52" height="22" fill="' + GRAF + '" opacity="0.6"/>', 'ciudad'))
L.append('</g>')
P.append(''.join(L))
# el mar y río abajo
R = ['<g inkscape:groupmode="layer" inkscape:label="Rótulos">']
xm, ym = m.N('Desembocadura en el mar')
g, hn = nota(712, 600, 340, '¿Y RÍO ABAJO?', 'Valparaíso anunció muestras en San Antonio y Santo Domingo, donde el Maipo llega al mar.')
R.append(guia(xm, ym, xm, 600 + hn) + g)
R.append(punto(xm, ym, 9, ROJO) + rot('EL MAR', xm - 18, ym + 2, 26, a='end') + T(f'km {num(res["km_total"])} · 0 m', xm - 18, ym + 32, 21, FM, TINTA, 'end', halo=MAR))
x, y = m.N('San Antonio'); R.append(punto(x, y, 6) + rot('SAN ANTONIO', x + 16, y + 8, 21))

# --- placa 2: el Maipo, el riego y el perfil
x0p, y0p, wp = 1120, 40, 1000
g = tarjeta(x0p, y0p, wp, 330) + T(f'CASI {num(round(res["altura_mina"], -2))} METROS DE BAJADA', x0p + 24, y0p + 46, 25, ST, TINTA, track=1)
g += T('Altura del agua a lo largo del recorrido, del mar a la mina', x0p + 24, y0p + 78, 20, FR, GRIS)
kmax = res['km_total']; amax = 4000
px0, pw, py0, ph = x0p + 40, wp - 80, y0p + 120, 175
X = lambda k: px0 + (kmax - k) / kmax * pw; Y = lambda a: py0 + ph - a / amax * ph
for a in (1000, 2000, 3000):
    g += f'<line x1="{px0}" y1="{Y(a):.1f}" x2="{px0 + pw}" y2="{Y(a):.1f}" stroke="{GRAF}" stroke-width="1" stroke-dasharray="4 5"/>'
    if a > 1000: g += T(f'{num(a)} m', px0, Y(a) - 6, 19, FR, GRIS)
pp = perfil.dropna()
d = ' '.join(f'{"M" if i == 0 else "L"}{X(k):.1f},{Y(a):.1f}' for i, (k, a) in enumerate(zip(pp.km, pp.altura)))
g += f'<path d="{d} L{X(kmax):.1f},{Y(0):.1f} L{X(0):.1f},{Y(0):.1f} Z" fill="{TINTA}" opacity="0.12"/>'
g += f'<path d="{d}" fill="none" stroke="{ROJO}" stroke-width="4" stroke-linejoin="round"/>'
g += f'<line x1="{px0}" y1="{Y(0):.1f}" x2="{px0 + pw}" y2="{Y(0):.1f}" stroke="{TINTA}" stroke-width="2.5"/>'
for n, t, al in (('Desembocadura en el mar', 'MAR', 'start'), ('Junta con el Maipo', 'JUNTA CON EL MAIPO', 'middle'), ('Santiago centro', 'SANTIAGO', 'middle'),
                 ('Nace el Mapocho', 'NACE EL MAPOCHO', 'end'), ('Mina Los Bronces', 'MINA', 'end')):
    k = 0 if n.startswith('Mina') else km(n)
    a = float(pp.altura.iloc[0]) if k == 0 else (0 if n.startswith('Desemb') else float(pts[pts.nombre == n].altura.iloc[0]))
    x, y = X(k), Y(a); dato = f'km {num(k)} · {num(round(a, -1))} m'
    if n.startswith('Mina'):
        g += rot(t, x - 14, y + 8, 19, a='end', halo=CARTA) + T(dato, x - 14, y + 31, 19, FR, GRIS, 'end', halo=CARTA)
    elif n.startswith('Nace'):
        g += guia(x, y, x, y - 30) + rot(t, x + 8, y - 56, 19, a='end', halo=CARTA) + T(dato, x + 8, y - 34, 19, FR, GRIS, 'end', halo=CARTA)
    else:
        g += rot(t, x + (6 if al == 'start' else 0), y - 34, 19, a=al, halo=CARTA) + T(dato, x + (6 if al == 'start' else 0), y - 12, 19, FR, GRIS, al, halo=CARTA)
    g += punto(x, y, 6)
P.append('<g inkscape:groupmode="layer" inkscape:label="Perfil de altura">' + g + '</g>')
xr, yr = 1860, 990                                      # centro de las comunas con el riego cortado
g, hn = nota(1130, 470, 560, 'RIEGO CORTADO', f'Cerraron los {hechos["riego"]["canales"]} canales de riego del Mapocho: cerca de {num(hechos["riego"]["hectareas"])} hectáreas de cultivos en Peñaflor, Talagante, El Monte y más.')
R.append(guia(1600, 470 + hn, xr, yr) + g)
xj, yj = m.N('Junta con el Maipo'); R.append(punto(xj, yj, 7) + rot('JUNTA CON EL MAIPO', xj - 14, yj + 40, 21, a='end') + T('km 124', xj - 14, yj + 66, 20, FM, TINTA, 'end', halo=PAPEL))
x, y = m.P(275000, 6262200); R.append(rot('RÍO MAIPO', x, y, 23, a='middle'))

# --- placa 3: Santiago, el agua potable y la mina
x, y = m.N('Santiago centro'); R.append(punto(x, y, 8) + rot('SANTIAGO', x, y + 42, 27, a='middle') + T('km 56', x, y + 70, 20, FM, TINTA, 'middle', halo=PAPEL))
R.append(rot('RÍO MAPOCHO', 2400, 505, 21, a='start'))
xn, yn = m.N('Nace el Mapocho'); R.append(punto(xn, yn, 7) + rot('NACE EL MAPOCHO', xn - 16, yn + 40, 20, a='end') + T('km 26', xn - 16, yn + 66, 20, FM, TINTA, 'end', halo=PAPEL))
x, y = 2885, 628; R.append(rot('AGUA POTABLE', x, y, 21, a='middle') + T('Lo Barnechea, Vitacura', x, y + 26, 20, FM, TINTA, 'middle', halo=PAPEL) + T('y Las Condes', x, y + 50, 20, FM, TINTA, 'middle', halo=PAPEL))
g, hn = nota(2190, 40, 400, 'ESTERO SAN FRANCISCO', f'Le llegaron las descargas de la mina. El manganeso llegó hasta {num(mg["estero_san_francisco"]["max"] / mg["norma_riego"]["valor"])} veces la norma de riego.')
sf = gpd.read_file('datos/recorrido.geojson'); sf = sf[sf.tramo == 'Río San Francisco'].geometry.union_all()
xs, ys = m.P(*sf.interpolate(0.45, normalized=True).coords[0])
R.append(guia(2590, 40 + hn * 0.6, xs, ys) + g)
# la mina y la empresa
xmi, ymi = m.N('Mina Los Bronces')
wt = max(ancho('MINA LOS BRONCES', 21, CP, 1), ancho('ANGLO AMERICAN', 40, AN)) + 40
xt, yt = 3240 - 30 - wt, 300
R.append(guia(xmi, ymi + 40, xt + wt / 2, yt) + tarjeta(xt, yt, wt, 104, TINTA)
         + T('MINA LOS BRONCES', xt + 20, yt + 36, 21, CP, AMA, track=1) + T('ANGLO AMERICAN', xt + 20, yt + 84, 40, AN, CARTA))
cap = mg['captacion_aguas_andinas']['valor']; ap = hechos['agua_potable']
g, hn = nota(2190, 990, 620, 'TOMA DE AGUA POTABLE', f'Donde Aguas Andinas toma agua del Mapocho, el manganeso llegó a {num(cap, 2)} mg por litro: {num(cap / mg["norma_riego"]["valor"])} veces la norma de riego. Por eso frenó {ap["plantas_detenidas"]} de sus {ap["plantas_total"]} plantas en la zona.')
R.append(g)
R.append('</g>')
P.append(''.join(R))
# números de placa y pie
F = ['<g inkscape:groupmode="layer" inkscape:label="Pie">']
for k in range(3): F.append(T(f'{k + 1}/{N}', 1080 * (k + 1) - 40, 1322, 19, CP, TINTA, 'end', track=1, halo=PAPEL))
wf = ancho('Lo que se midió, en la siguiente', 21, FM)
F.append(tarjeta(3240 - 40 - wf - 90, 1250, wf + 80, 46) + T('Lo que se midió, en la siguiente', 3240 - 40 - wf - 70, 1281, 21, FM, TINTA)
         + f'<path d="M{3240 - 40 - 50:.0f},1274 h28 m-10,-8 l10,8 l-10,8" fill="none" stroke="{TINTA}" stroke-width="3"/>')
F.append('</g>')
P.append(''.join(F))
pan = ''.join(P)
open('/tmp/panorama.svg', 'w').write('\n'.join(inicio(3240, 1350, 71)).replace('</defs>', RAYAS + '</defs>') + pan + '</svg>')
for k, nom in enumerate(('1_mar', '2_maipo', '3_mina')):
    o = inicio(W, H, 71)
    o[0] = o[0].replace('</defs>', RAYAS + f'<clipPath id="pag"><rect width="{W}" height="{H}"/></clipPath></defs>')
    o.append(f'<g clip-path="url(#pag)"><g transform="translate({-1080 * k},0)">' + pan + '</g></g></svg>')
    open(f'diseno/paralelosur_07_{nom}.svg', 'w').write('\n'.join(o))
print('panorama listo')

# ============================================================ PLACA 2: LO QUE SE MIDIÓ
import math
o = inicio(W, H, 83)
cabecera(o, 'PARALELO SUR #07  ·  EL VIAJE DEL MANGANESO', 4)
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
open('diseno/paralelosur_07_4_mediciones.svg', 'w').write('\n'.join(o))
print('placa 4: hasta', round(yf))

# ============================================================ PLACA 3: QUÉ PASÓ Y A QUIÉN LE LLEGA
o = inicio(W, H, 97)
cabecera(o, 'PARALELO SUR #07  ·  EL VIAJE DEL MANGANESO', 5)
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
open('diseno/paralelosur_07_5_que_paso.svg', 'w').write('\n'.join(o))
print('placa 5: cronología hasta', round(y), '· columnas hasta', round(ymax), '· método hasta', round(yf))
