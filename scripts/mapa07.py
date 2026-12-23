"""Piezas del mapa #07 que comparten el carrusel y las historias: capas, rótulos y perfil."""
import json, os, pandas as pd, geopandas as gpd
from pyproj import Transformer
from comun import *
from texto_svg import ancho
E = json.load(open('capas/extension.json'))['recorrido']
res = json.load(open('datos/resumen.json')); hechos = json.load(open('datos/hechos.json'))
perfil = pd.read_csv('datos/perfil_altura.csv')
pts = gpd.read_file('datos/puntos.geojson')
utm = Transformer.from_crs(4326, 32719, always_xy=True)
MAR = '#C9C1B0'
def km(n): return float(pts[pts.nombre == n].km.iloc[0])
def num(v, d=0): return f'{v:,.{d}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
class Mapa:
    """Mapa de QGIS ubicado en el diseño. d es la carpeta de capas: 'capas' para las historias, 'capas_carrusel' para el carrusel."""
    def __init__(s, x0, y0, ancho, d='capas'):
        s.d = d; s.E = json.load(open(f'{d}/extension.json'))['recorrido']
        s.x0, s.y0, s.w = x0, y0, ancho; s.h = s.E['h'] * ancho / s.E['w']
    def P(s, x, y):
        E = s.E; return s.x0 + (x - E['xmin']) / (E['xmax'] - E['xmin']) * s.w, s.y0 + (E['ymax'] - y) / (E['ymax'] - E['ymin']) * s.h
    def G(s, lon, lat): return s.P(*utm.transform(lon, lat))
    def N(s, n): g = pts[pts.nombre == n].geometry.iloc[0]; return s.P(g.x, g.y)
    def capas(s, clip=None):
        c = f' clip-path="url(#{clip})"' if clip else ''
        o = [f'<g inkscape:groupmode="layer" inkscape:label="Mapa (QGIS)"{c}>',
             f'<rect x="{s.x0:.1f}" y="{s.y0:.1f}" width="{s.w:.1f}" height="{s.h:.1f}" fill="{MAR}"/>']
        for nom in ('tierra', 'relieve', 'ciudad', 'comunas', 'humedales', 'rios', 'recorrido', 'mina'):
            if os.path.exists(f'{s.d}/{nom}.png'):
                o.append(f'<image x="{s.x0:.1f}" y="{s.y0:.1f}" width="{s.w:.1f}" height="{s.h:.1f}" xlink:href="{b64(s.d + "/" + nom + ".png")}"/>')
        return ''.join(o) + '</g>'
def punto(x, y, r=7, fill=CARTA):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{TINTA}" stroke-width="{max(2, r*0.35):.1f}"/>'
def rot(t, x, y, s, f=CP, fill=TINTA, a='start', track=0.5, halo=PAPEL):
    return T(t, x, y, s, f, fill, a, track=track, halo=halo)
def perfil_svg(x0, y0, w, h, s=19, marcas=True):
    """Perfil de altura a lo largo del recorrido: km en x, metros en y."""
    kmax = res['km_total']; amax = 4000
    X = lambda k: x0 + k / kmax * w; Y = lambda a: y0 + h - a / amax * h
    o = ['<g inkscape:groupmode="layer" inkscape:label="Perfil de altura">']
    for a in (1000, 2000, 3000):
        o.append(f'<line x1="{x0}" y1="{Y(a):.1f}" x2="{x0 + w}" y2="{Y(a):.1f}" stroke="{GRAF}" stroke-width="1" stroke-dasharray="4 5"/>')
        if a > 1000: o.append(T(f'{num(a)} m', x0 + w, Y(a) - 6, s - 2 if s > 19 else 19, FR, GRIS, 'end'))
    pp = perfil.dropna()
    d = ' '.join(f'{"M" if i == 0 else "L"}{X(k):.1f},{Y(a):.1f}' for i, (k, a) in enumerate(zip(pp.km, pp.altura)))
    o.append(f'<path d="{d} L{X(kmax):.1f},{Y(0):.1f} L{x0},{Y(0):.1f} Z" fill="{TINTA}" opacity="0.12"/>')
    o.append(f'<path d="{d}" fill="none" stroke="{ROJO}" stroke-width="4" stroke-linejoin="round"/>')
    o.append(f'<line x1="{x0}" y1="{Y(0):.1f}" x2="{x0 + w}" y2="{Y(0):.1f}" stroke="{TINTA}" stroke-width="2.5"/>')
    if marcas:
        sk = s - 2 if s > 19 else 19
        for n, t, al, dy in (('Mina Los Bronces', 'MINA', 'mina', 0), ('Nace el Mapocho', 'NACE EL MAPOCHO', 'start', 86), ('Santiago centro', 'SANTIAGO', 'start', 40),
                             ('Junta con el Maipo', 'JUNTA CON EL MAIPO', 'middle', 40), ('Desembocadura en el mar', 'MAR', 'mar', 0)):
            k = 0 if n == 'Mina Los Bronces' else km(n)
            a = float(pp.altura.iloc[0]) if k == 0 else (0 if n.startswith('Desemb') else float(pts[pts.nombre == n].altura.iloc[0]))
            x, y = X(k), Y(a); dato = f'km {num(k)} · {num(round(a, -1))} m'
            if al == 'mar':
                o.append(rot(t, x - 16, y - 32, s, a='end') + T(dato, x - 16, y - 9, sk, FR, GRIS, 'end', halo=PAPEL))
            elif al == 'mina':
                o.append(rot(t, x + 16, y + 6, s) + T(dato, x + 16, y + 30, sk, FR, GRIS, halo=PAPEL))
            else:
                o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y - dy + 8:.1f}" stroke="{TINTA}" stroke-width="1.5"/>')
                o.append(rot(t, x, y - dy - 22, s, a=al) + T(dato, x, y - dy, sk, FR, GRIS, al, halo=PAPEL))
            o.append(punto(x, y, 6))
    return ''.join(o) + '</g>', X, Y
