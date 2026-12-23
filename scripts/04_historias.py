"""PARALELO SUR #07 · tres historias en cadena (1080 x 1920): el mapa a lo ancho, partido en tres.
Se leen de la mina (este) al mar (oeste): la 1 muestra el tercio derecho, la 2 el del medio y la 3 el izquierdo."""
import sys
sys.path.insert(0, 'scripts')
from mapa07 import *
W, H = 1080, 1920
mg = hechos['manganeso_mg_l']; norma = mg['norma_riego']['valor']
def tarjeta(x, y, w, h, fondo=CARTA):
    return (f'<rect x="{x + 8}" y="{y + 10}" width="{w}" height="{h}" fill="{TINTA}" opacity="0.25"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fondo}" stroke="{TINTA}" stroke-width="3"/>')
def nota(x, y, w, titulo, texto, s=25):
    """Tarjeta con rótulo y texto; devuelve el svg y el alto."""
    lin = lineas(texto, s, FM, w - 48)
    h = 74 + len(lin) * (s + 8) + 14
    g = tarjeta(x, y, w, h) + T(titulo, x + 24, y + 48, 26, ST, TINTA, track=1)
    for i, l in enumerate(lin): g += T(l, x + 24, y + 92 + i * (s + 8), s, FM, TINTA)
    return g, h
def flecha_sigue(y, txt='EL AGUA SIGUE'):
    w = ancho(txt, 24, ST, 1)
    return (tarjeta(40, y - 44, w + 110, 64, AMA) + f'<path d="M64,{y - 12} h52 m-38,-16 l-16,16 l16,16" fill="none" stroke="{TINTA}" stroke-width="5" transform="translate(0,0)"/>'
            + T(txt, 132, y - 2, 24, ST, TINTA, track=1))
def nueva(n, seed):
    o = inicio(W, H, seed)
    o[0] = o[0].replace('</defs>', f'<clipPath id="pag{n}"><rect x="0" y="0" width="{W}" height="{H}"/></clipPath></defs>')
    return o
def guardar(o, nombre, guia=False):
    t = '\n'.join(o) + '</svg>'
    open(f'diseno/{nombre}.svg', 'w').write(t)
    if guia: open(f'diseno/{nombre}_GUIA.svg', 'w').write(t.replace('style="display:none" id="guia"', 'id="guia"'))
def firma(cx=W / 2, y=1624):
    return f'<g inkscape:groupmode="layer" inkscape:label="Firma">{tarjeta(cx - 175, y, 350, 86)}<image x="{cx-150:.0f}" y="{y + 14}" width="300" height="58" xlink:href="{b64("identidad/paralelosur_firma_oscura.png")}"/></g>'

# ===================================================== HISTORIA 1: LA MINA (tercio este)
o = nueva(1, 701); m = Mapa(-2160, 0, 3240); o.append(m.capas('pag1'))
r = ['<g inkscape:groupmode="layer" inkscape:label="Rótulos">']
x, y = m.N('Mina Los Bronces')
wt = max(ancho('MINA LOS BRONCES', 22, CP, 1), ancho('ANGLO AMERICAN', 44, AN)) + 40; xt = x - 40 - wt
r.append(punto(x, y + 40, 9, ROJO) + tarjeta(xt, y - 20, wt, 110, TINTA) + T('MINA LOS BRONCES', xt + 20, y + 18, 22, CP, AMA, track=1)
         + T('ANGLO AMERICAN', xt + 20, y + 68, 44, AN, CARTA) + T('km 0 · 3.700 m de altura', xt + wt, y + 128, 23, FM, TINTA, 'end', halo=PAPEL))
xn, yn = m.P(*utm.transform(-70.3972, -33.3737)); r.append(punto(xn, yn, 8) + rot('NACE EL MAPOCHO', xn + 18, yn + 44, 23) + T('km 26', xn + 18, yn + 74, 22, FM, TINTA, halo=PAPEL))
r.append('</g>'); o.append(''.join(r))
g1, h1 = nota(40, 470, 430, 'ESTERO SAN FRANCISCO', f'Le llegaron las descargas de la mina de Anglo American. El manganeso llegó hasta {num(mg["estero_san_francisco"]["max"] / norma)} veces la norma de riego.')
g2, h2 = nota(40, 1010, 560, 'AGUA POTABLE', f'Aguas Andinas frenó {hechos["agua_potable"]["plantas_detenidas"]} de las {hechos["agua_potable"]["plantas_total"]} plantas que toman agua del Mapocho para Lo Barnechea, Vitacura y Las Condes.')
o.append('<g inkscape:groupmode="layer" inkscape:label="Notas">' + g1 + g2 + '</g>')
yt = 1300
s = 104
o.append('<g inkscape:groupmode="layer" inkscape:label="Título">' + tarjeta(40, yt, 1000, 300)
         + T('PARALELO SUR #07  ·  NUEVO POSTEO', 70, yt + 52, 22, CP, ROJO, track=1)
         + '<g filter="url(#desgaste)">' + T('EL VIAJE DEL', 70, yt + 60 + s * 0.8, s, AN, TINTA) + '</g>')
w2 = ancho('MANGANESO', s, AN)
o.append(f'<rect x="60" y="{yt + 60 + s*0.8 + 14}" width="{w2 + 22:.0f}" height="{s*0.8 + 20:.0f}" fill="{AMA}" filter="url(#desgaste_suave)"/>'
         + '<g filter="url(#desgaste)">' + T('MANGANESO', 70, yt + 60 + s * 1.6 + 24, s, AN, TINTA) + '</g></g>')
o.append(flecha_sigue(1240, f'{num(res["km_total"])} KM HASTA EL MAR'))
o.append(firma())
guardar(o, 'historia_07_1_mina')

# ===================================================== HISTORIA 2: SANTIAGO (tercio del medio)
o = nueva(2, 702); m = Mapa(-1080, 0, 3240); o.append(m.capas('pag2'))
r = ['<g inkscape:groupmode="layer" inkscape:label="Rótulos">']
x, y = m.N('Santiago centro'); r.append(punto(x, y, 9) + rot('SANTIAGO', x - 20, y + 54, 30, a='end') + T('km 56', x - 20, y + 86, 22, FM, TINTA, 'end', halo=PAPEL))
x, y = m.P(334500, 6297500); r.append(rot('RÍO MAPOCHO', x - 18, y - 30, 25, a='end'))
xj, yj = m.N('Junta con el Maipo'); r.append(punto(xj, yj, 8) + rot('JUNTA CON EL MAIPO', xj + 10, yj + 52, 23) + T('km 124', xj + 10, yj + 82, 22, FM, TINTA, halo=PAPEL))
r.append('</g>'); o.append(''.join(r))
g1, h1 = nota(40, 240, 640, 'TOMA DE AGUA POTABLE', f'Donde Aguas Andinas toma agua del Mapocho, el manganeso llegó a {num(mg["captacion_aguas_andinas"]["valor"], 2)} mg por litro: {num(mg["captacion_aguas_andinas"]["valor"] / norma)} veces la norma de riego.')
g2, h2 = nota(430, 1180, 610, 'RIEGO CORTADO', f'Cerraron los {hechos["riego"]["canales"]} canales de riego del Mapocho: cerca de {num(hechos["riego"]["hectareas"] / 1000)} mil hectáreas de cultivos en Peñaflor, Talagante, El Monte y más.')
o.append('<g inkscape:groupmode="layer" inkscape:label="Notas">' + g1 + g2 + '</g>')
o.append(flecha_sigue(1500))
o.append(firma(W - 40 - 175))
guardar(o, 'historia_07_2_santiago')

# ===================================================== HISTORIA 3: EL MAR (tercio oeste) + encuesta
o = nueva(3, 703); m = Mapa(0, 0, 3240); o.append(m.capas('pag3'))
r = ['<g inkscape:groupmode="layer" inkscape:label="Rótulos">']
x, y = m.P(286000, 6259000); r.append(rot('RÍO MAIPO', x, y + 70, 26, a='middle'))
xm, ym = m.N('Desembocadura en el mar'); r.append(punto(xm, ym, 9, ROJO) + rot('EL MAR', xm + 24, ym + 4, 30) + T(f'km {num(res["km_total"])} · 0 m', xm + 24, ym + 36, 22, FM, TINTA, halo=PAPEL))
xp, yp_ = m.P(253300, 6310000); r.append(T('PACÍFICO', xp, yp_, 22, CP, TINTA, 'middle', track=3, rot=-90))
x, y = m.N('San Antonio'); r.append(punto(x, y, 7) + rot('SAN ANTONIO', x + 18, y + 8, 23))
r.append('</g>'); o.append(''.join(r))
g1, h1 = nota(40, 240, 700, '¿Y RÍO ABAJO?', hechos['rio_abajo']['texto'])
o.append('<g inkscape:groupmode="layer" inkscape:label="Notas">' + g1 + '</g>')
yg = 240 + h1 + 60
o.append(f'<g inkscape:groupmode="layer" inkscape:label="Guía sticker" style="display:none" id="guia"><rect x="240" y="{yg}" width="600" height="260" rx="22" fill="none" stroke="{ROJO}" stroke-width="5" stroke-dasharray="16 10"/>'
         + T('ACÁ VA LA ENCUESTA', 540, yg + 110, 28, ST, ROJO, 'middle', track=1) + T('¿Sabías lo que pasa en el Mapocho? · SÍ / NO', 540, yg + 160, 25, FM, ROJO, 'middle') + '</g>')
yp = yg + 300
g3, h3 = nota(240, yp, 800, 'NUEVO POSTEO', 'El mapa completo, lo que se midió y qué pasó, en el carrusel del perfil.')
o.append('<g inkscape:groupmode="layer" inkscape:label="Al perfil">' + g3 + '</g>')
o.append(firma(640, yp + h3 + 30))
print('historia 3: nota hasta', yp + h3, 'firma hasta', yp + h3 + 116, 'mar en', round(ym))
guardar(o, 'historia_07_3_mar', guia=True)
print('historias listas')
