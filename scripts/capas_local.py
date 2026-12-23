"""Capas de prueba hechas con cairo, con la misma extensión y colores que 02_qgis_mapa.py.
Sirven para diseñar mientras la PC con QGIS no está conectada."""
import json, numpy as np, geopandas as gpd, rasterio, cairocffi as cairo
from rasterio.warp import reproject, Resampling
from rasterio.transform import from_bounds
from PIL import Image
EXT = dict(xmin=251000, xmax=401000, ymin=6251556, ymax=6340444, w=3240, h=1920)
W, H = EXT['w'], EXT['h']; k = W / (EXT['xmax'] - EXT['xmin'])
P = lambda x, y: ((x - EXT['xmin']) * k, (EXT['ymax'] - y) * k)
def rgb(h, a=1):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4)) + (a,)
def lienzo():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); return s, c
def camino(c, g):
    if g.geom_type.startswith('Multi') or g.geom_type == 'GeometryCollection':
        for p in g.geoms: camino(c, p); return
    if g.geom_type == 'Polygon':
        for anillo in [g.exterior, *g.interiors]:
            cs = list(anillo.coords); c.move_to(*P(*cs[0])); [c.line_to(*P(*q)) for q in cs[1:]]; c.close_path()
    elif g.geom_type == 'LineString':
        cs = list(g.coords); c.move_to(*P(*cs[0])); [c.line_to(*P(*q)) for q in cs[1:]]
mm = 300 / 25.4 * (W / 2160) * 0.5          # misma escala que en QGIS (300 dpi, ancho 2160 → acá 3240)
info = {'crs': 'EPSG:32719'}

# relieve: sombreado gris sobre transparente
with rasterio.open('datos/relieve_mapa.tif') as r:
    a = np.full((H, W), np.nan, 'float32')
    reproject(r.read(1).astype('float32'), a, src_transform=r.transform, src_crs=r.crs, src_nodata=-32768, dst_nodata=np.nan,
              dst_transform=from_bounds(EXT['xmin'], EXT['ymin'], EXT['xmax'], EXT['ymax'], W, H), dst_crs=r.crs, resampling=Resampling.bilinear)
px = (EXT['xmax'] - EXT['xmin']) / W
gy, gx = np.gradient(np.nan_to_num(a, nan=0) * 2.0, px)      # exagerado x2
az, alt = np.radians(315), np.radians(40)
pend = np.arctan(np.hypot(gx, gy)); asp = np.arctan2(-gx, gy)
hs = np.sin(alt) * np.cos(pend) + np.cos(alt) * np.sin(pend) * np.cos(az - asp)
sombra = np.clip((0.82 - hs) / 0.82, 0, 1) ** 1.2                # 0 = plano iluminado, 1 = ladera en sombra
alto = np.clip((np.nan_to_num(a) - 600) / 3500, 0, 1) * 0.18    # la cordillera un poco más gris
alfa = np.clip(sombra * 0.55 + alto, 0, 0.75); alfa[np.isnan(a)] = 0
img = np.zeros((H, W, 4), 'uint8'); img[..., :3] = (20, 20, 20); img[..., 3] = (alfa * 255).astype('uint8')
Image.fromarray(img, 'RGBA').save('capas/relieve.png'); info['relieve'] = EXT

com = gpd.read_file('datos/comunas.geojson')
# tierra en papel (el mar queda del color de fondo)
s, c = lienzo(); camino(c, com.union_all()); c.set_source_rgba(*rgb('#EDE6D6')); c.fill()
s.write_to_png('capas/tierra.png'); info['tierra'] = EXT
# ciudad (población Kontur)
pob = gpd.read_file('datos/poblacion.geojson'); pob = pob[pob.population >= 1500]
s, c = lienzo()
for g in pob.geometry: camino(c, g)
c.set_source_rgba(*rgb('#8A847A', 0.5)); c.fill()
s.write_to_png('capas/ciudad.png'); info['ciudad'] = EXT
# comunas: límites finos y las afectadas en amarillo (agua potable lleno, riego rayado)
s, c = lienzo()
for _, f in com[com.grupo == 'agua potable'].iterrows(): camino(c, f.geometry); c.set_source_rgba(*rgb('#F2B705', 0.45)); c.fill()
rayas = cairo.ImageSurface(cairo.FORMAT_ARGB32, 14, 14); cr = cairo.Context(rayas); cr.set_source_rgba(*rgb('#F2B705', 0.95)); cr.set_line_width(4.5)
cr.move_to(-2, 16); cr.line_to(16, -2); cr.stroke(); cr.move_to(-9, 9); cr.line_to(9, -9); cr.stroke(); cr.move_to(5, 23); cr.line_to(23, 5); cr.stroke()
pat = cairo.SurfacePattern(rayas); pat.set_extend(cairo.EXTEND_REPEAT)
for _, f in com[com.grupo == 'riego'].iterrows(): camino(c, f.geometry); c.set_source(pat); c.fill()
for _, f in com.iterrows(): camino(c, f.geometry)
c.set_source_rgba(*rgb('#6E685F', 0.8)); c.set_line_width(0.18 * mm); c.set_dash([1.2 * mm, 0.8 * mm]); c.stroke(); c.set_dash([])
for _, f in com[com.grupo != ''].iterrows(): camino(c, f.geometry)
c.set_source_rgba(*rgb('#141414', 0.9)); c.set_line_width(0.3 * mm); c.stroke()
s.write_to_png('capas/comunas.png'); info['comunas'] = EXT
# otros ríos
s, c = lienzo(); otros = gpd.read_file('datos/otros_rios.geojson')
for g in otros.geometry: camino(c, g)
c.set_source_rgba(*rgb('#141414', 0.8)); c.set_line_width(0.35 * mm); c.stroke()
s.write_to_png('capas/rios.png'); info['rios'] = EXT
# humedales
s, c = lienzo()
for g in gpd.read_file('datos/humedales.geojson').geometry: camino(c, g)
c.set_source_rgba(*rgb('#F7F2E7', 0.9)); c.fill_preserve(); c.set_source_rgba(*rgb('#141414')); c.set_line_width(0.35 * mm); c.set_dash([0.6 * mm, 0.5 * mm]); c.stroke()
s.write_to_png('capas/humedales.png'); info['humedales'] = EXT
# recorrido: San Francisco y Mapocho en rojo lleno; el Maipo en rojo cortado (en alerta, con muestreos)
s, c = lienzo(); rec = gpd.read_file('datos/recorrido.geojson')
for _, f in rec.iterrows():
    camino(c, f.geometry); c.set_source_rgba(*rgb('#F7F2E7')); c.set_line_width(2.4 * mm); c.stroke()
for _, f in rec.iterrows():
    camino(c, f.geometry); c.set_source_rgba(*rgb('#D7262E')); c.set_line_width(1.5 * mm)
    if f.tramo == 'Río Maipo': c.set_dash([6 * mm, 3 * mm])
    c.stroke(); c.set_dash([])
s.write_to_png('capas/recorrido.png'); info['recorrido'] = EXT
# mina
s, c = lienzo()
for g in gpd.read_file('datos/mina.geojson').geometry: camino(c, g)
c.set_source_rgba(*rgb('#141414', 0.92)); c.fill()
s.write_to_png('capas/mina.png'); info['mina'] = EXT
json.dump(info, open('capas/extension.json', 'w'), indent=1)
# vista de prueba
base = Image.new('RGBA', (W, H), '#C9C1B0')
for n in ('tierra', 'relieve', 'ciudad', 'comunas', 'humedales', 'rios', 'recorrido', 'mina'):
    base.alpha_composite(Image.open(f'capas/{n}.png'))
base.convert('RGB').save('capas/mapa_local.jpg', quality=88); print('capas locales listas')
