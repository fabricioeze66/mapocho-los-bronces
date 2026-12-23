"""PARALELO SUR #07 · El viaje del manganeso.
Arma el recorrido del agua desde la mina Los Bronces hasta el mar (río San Francisco, Mapocho y Maipo),
mide distancias y alturas, y deja las capas para QGIS y el resumen para el diseño.
Uso: python3 scripts/01_datos_recorrido.py RAW   (RAW = carpeta con lo bajado de OSM, Copernicus, geoBoundaries y Kontur)"""
import sys, json, numpy as np, geopandas as gpd, pandas as pd, rasterio
from rasterio.merge import merge
from rasterio.warp import calculate_default_transform, reproject, Resampling
from shapely.geometry import shape, Point, LineString, box, mapping
from shapely.ops import linemerge, substring, unary_union
RAW = sys.argv[1]; CRS = 32719                       # UTM 19 sur
BBOX = (-72.30, -33.90, -69.98, -33.00)               # lon/lat de la zona del mapa (al oeste llega al mar, para el carrusel panorámico)
WGS = 'EPSG:4326'

# ---------- ríos de OpenStreetMap (Nominatim lookup)
js = json.load(open(f'{RAW}/rios_lookup.json'))
geo = {j['name']: shape(j['geojson']) for j in js}
rios = gpd.GeoDataFrame({'nombre': list(geo)}, geometry=list(geo.values()), crs=WGS).to_crs(CRS)
def una_linea(g):
    u = unary_union(g)                                 # saca los tramos repetidos (OSM a veces los trae dos veces)
    m = u if u.geom_type == 'LineString' else linemerge(u)
    return max(m.geoms, key=lambda x: x.length) if m.geom_type == 'MultiLineString' else m
mina = rios[rios.nombre == 'Mina Los Bronces'].geometry.iloc[0]
rios = rios[rios.nombre != 'Mina Los Bronces'].copy()
L = {r.nombre: una_linea(r.geometry) for r in rios.itertuples()}
# el Maipo en OSM viene partido en un tramo alto y uno bajo: el que importa es el bajo, el que llega al mar (el más al oeste)
g_maipo = unary_union(rios[rios.nombre == 'Río Maipo'].geometry.iloc[0]); g_maipo = g_maipo if g_maipo.geom_type == 'LineString' else linemerge(g_maipo)
L['Río Maipo'] = min(g_maipo.geoms, key=lambda x: min(c[0] for c in x.coords)) if g_maipo.geom_type == 'MultiLineString' else g_maipo
L['Río Maipo'] = max([p for p in g_maipo.geoms if min(c[0] for c in p.coords) < min(c[0] for c in L['Río Maipo'].coords) + 1000], key=lambda x: x.length)
sf, mapo, maipo, molina = L['Río San Francisco'], L['Río Mapocho'], L['Río Maipo'], L['Río Molina']

# orientar cada río aguas abajo: el extremo más alto es el inicio
with rasterio.open(f'{RAW}/Copernicus_DSM_COG_10_S34_00_W071_00_DEM.tif') as a, rasterio.open(f'{RAW}/Copernicus_DSM_COG_10_S34_00_W072_00_DEM.tif') as b:
    dem, tr = merge([a, b], bounds=BBOX); src_crs = a.crs
dem = dem[0].astype('float32'); dem[dem < -100] = np.nan
from pyproj import Transformer
a_wgs = Transformer.from_crs(CRS, 4326, always_xy=True)
def altura(x, y):
    lon, lat = a_wgs.transform(x, y); c, r = ~tr * (lon, lat)
    r, c = int(r), int(c)
    return float(dem[r, c]) if 0 <= r < dem.shape[0] and 0 <= c < dem.shape[1] else np.nan
def aguas_abajo(l):
    p0, p1 = l.coords[0], l.coords[-1]
    a0, a1 = altura(*p0), altura(*p1)
    if np.isnan(a0) or np.isnan(a1):                   # un extremo fuera del recorte: el río corre hacia el oeste
        return l if p0[0] > p1[0] else LineString(l.coords[::-1])
    return l if a0 >= a1 else LineString(l.coords[::-1])
sf, mapo, maipo, molina = map(aguas_abajo, (sf, mapo, maipo, molina))

# recorrido: camino más corto por la red de ríos (San Francisco + Mapocho + Maipo) desde la mina hasta el mar.
# OSM trae los ríos partidos en brazos y tramos sueltos: se cortan en los cruces y se unen puntas a menos de 300 m.
import networkx as nx
def partes_de(g):
    return list(g.geoms) if g.geom_type.startswith('Multi') else [g]
todo = unary_union([p for n in ('Río San Francisco', 'Río Mapocho', 'Río Maipo') for p in partes_de(rios[rios.nombre == n].geometry.iloc[0])])
segs = partes_de(todo)
G = nx.Graph(); k = lambda c: (round(c[0]), round(c[1]))
for sgm in segs:
    cs = list(sgm.coords)
    for c0, c1 in zip(cs[:-1], cs[1:]):
        G.add_edge(k(c0), k(c1), w=Point(c0).distance(Point(c1)))
ext = [n for n in G.nodes if G.degree(n) == 1]
xy = np.array(ext)
for i, n in enumerate(ext):
    d = np.hypot(*(xy - xy[i]).T); d[i] = 1e9
    j = int(np.argmin(d))
    if d[j] < 300: G.add_edge(n, ext[j], w=float(d[j]))
nodos = np.array(G.nodes)
cerca = lambda p: tuple(nodos[np.argmin(np.hypot(*(nodos - np.array(p)).T))])
inicio = cerca(sf.coords[0])                           # naciente del San Francisco, al pie de la mina
mar = min(G.nodes, key=lambda n: n[0])                 # la desembocadura: el punto más al oeste de la red
camino = nx.shortest_path(G, inicio, mar, weight='w')
recorrido = LineString(camino)
cs_mapo = [c for p in partes_de(rios[rios.nombre == 'Río Mapocho'].geometry.iloc[0]) for c in p.coords]
p_nace, p_junta = Point(max(cs_mapo)), Point(min(cs_mapo))      # el Mapocho nace al este y se junta con el Maipo en su punto más al oeste
d1, d2 = recorrido.project(p_nace), recorrido.project(p_junta)
partes = [('Río San Francisco', substring(recorrido, 0, d1)), ('Río Mapocho', substring(recorrido, d1, d2)), ('Río Maipo', substring(recorrido, d2, recorrido.length))]
d_junta = maipo.project(p_junta)
km = recorrido.length / 1000

# perfil de altura cada 250 m
pasos = np.arange(0, recorrido.length, 250.0)
perfil = pd.DataFrame({'km': pasos / 1000, 'altura': [altura(*recorrido.interpolate(d).coords[0]) for d in pasos]})
perfil['altura'] = perfil.altura.interpolate().rolling(9, center=True, min_periods=1).median()   # quita picos de puentes
perfil.to_csv('datos/perfil_altura.csv', index=False, float_format='%.1f')

# ---------- puntos de interés (escritos a mano, con fuente y precisión)
pts = pd.read_csv('datos/puntos.csv')
g = gpd.GeoDataFrame(pts, geometry=gpd.points_from_xy(pts.lon, pts.lat), crs=WGS).to_crs(CRS)
g['km'] = [recorrido.project(p) / 1000 for p in g.geometry]
g['altura'] = [altura(p.x, p.y) for p in g.geometry]
# puntos calculados sobre la geometría
calc = {'Nace el Mapocho': p_nace, 'Junta con el Maipo': p_junta, 'Desembocadura en el mar': Point(camino[-1])}
for n, p in calc.items():
    g.loc[len(g)] = {'nombre': n, 'tipo': 'rio', 'fuente': 'calculado sobre OSM', 'precision': 'exacta', 'geometry': p,
                     'km': recorrido.project(p) / 1000, 'altura': altura(p.x, p.y)}
g = gpd.GeoDataFrame(g, geometry='geometry').set_crs(CRS, allow_override=True).sort_values('km')
g.drop(columns=['lon', 'lat'], errors='ignore').to_file('datos/puntos.geojson', driver='GeoJSON')

# ---------- capas
gpd.GeoDataFrame({'tramo': [n for n, _ in partes], 'km_desde': [0, d1 / 1000, d2 / 1000]},
                 geometry=[gg for _, gg in partes], crs=CRS).to_file('datos/recorrido.geojson', driver='GeoJSON')
maipo_arriba = [p for p in g_maipo.geoms if p.length > 5000 and not p.equals(L['Río Maipo'])] if g_maipo.geom_type == 'MultiLineString' else []
otros = gpd.GeoDataFrame({'nombre': ['Río Molina', 'Estero Yerba Loca', 'Estero del Arrayán', 'Río Maipo (arriba de la junta)'] + ['Río Maipo (alto)'] * len(maipo_arriba)},
                         geometry=[molina, L['Estero Yerba Loca'], L['Estero del Arrayán'], substring(maipo, 0, d_junta)] + maipo_arriba, crs=CRS)
otros.to_file('datos/otros_rios.geojson', driver='GeoJSON')
gpd.GeoDataFrame({'nombre': ['Mina Los Bronces']}, geometry=[mina], crs=CRS).to_file('datos/mina.geojson', driver='GeoJSON')

zona = gpd.GeoDataFrame(geometry=[box(*BBOX)], crs=WGS).to_crs(CRS)
com = gpd.read_file(f'{RAW}/chl_adm3.geojson').to_crs(CRS)
com = gpd.clip(com, zona.buffer(20000))
com = com[['shapeName', 'geometry']].rename(columns={'shapeName': 'comuna'})
agua_potable = ['Lo Barnechea', 'Vitacura', 'Las Condes']
riego = ['El Monte', 'Talagante', 'Peñaflor']
com['grupo'] = np.where(com.comuna.isin(agua_potable), 'agua potable', np.where(com.comuna.isin(riego), 'riego', ''))
com.to_file('datos/comunas.geojson', driver='GeoJSON')
assert set(agua_potable + riego) <= set(com.comuna), set(agua_potable + riego) - set(com.comuna)
cruza = sorted(set(com[com.intersects(recorrido.buffer(30))].comuna))

humedales = []
for f, n in (('q_Humedal_Urbano_Río_M.json', 'Humedal urbano Río Mapocho'), ('q_Santuario_de_la_Natu.json', 'Santuario Humedal Río Maipo')):
    j = json.load(open(f'{RAW}/{f}'))[0]; humedales.append((n, shape(j['geojson'])))
gpd.GeoDataFrame({'nombre': [n for n, _ in humedales]}, geometry=[h for _, h in humedales], crs=WGS).to_crs(CRS).to_file('datos/humedales.geojson', driver='GeoJSON')

# población (Kontur, hexágonos H3 400 m) para ver dónde está la ciudad
kp = gpd.read_file(f'{RAW}/kontur.gpkg', bbox=tuple(gpd.GeoSeries([box(*BBOX)], crs=WGS).to_crs(3857).total_bounds)).to_crs(CRS)
kp = kp[kp.population >= 200][['population', 'geometry']]
kp.to_file('datos/poblacion.geojson', driver='GeoJSON')

# relieve: a UTM 19S en la misma grilla de cada mapa, para que QGIS sombree sin remuestrear
# - historias: 3240 x 1920 píxeles de unos 46 m
# - carrusel panorámico: 3240 x 1350 píxeles de unos 61 m, tres placas que se unen al deslizar
from rasterio.transform import from_bounds
GRILLAS = {'relieve_mapa.tif': ((251000, 6251556, 401000, 6340444), 3240, 1920),
           'relieve_carrusel.tif': ((401000 - 3240 * 60.92, 6338615 - 1350 * 60.92, 401000, 6338615), 3240, 1350)}
for nombre, (ext, W_, H_) in GRILLAS.items():
    t = from_bounds(*ext, W_, H_)
    out = np.full((H_, W_), np.nan, 'float32')
    reproject(dem.astype('float32'), out, src_transform=tr, src_crs=src_crs, dst_transform=t, dst_crs=f'EPSG:{CRS}',
              resampling=Resampling.bilinear, src_nodata=np.nan, dst_nodata=np.nan)
    out = np.nan_to_num(out, nan=0.0)                       # fuera del modelo es mar: altura 0
    with rasterio.open(f'datos/{nombre}', 'w', driver='GTiff', height=H_, width=W_, count=1, dtype='float32', crs=f'EPSG:{CRS}',
                       transform=t, compress='deflate', predictor=3) as o:
        o.write(out, 1)

km_de = lambda n: float(g[g.nombre == n].km.iloc[0])
res = {
    'km_total': round(km, 1),
    'altura_mina': round(float(perfil.altura.iloc[0])),
    'altura_mar': 0,
    'km_hasta_mapocho': round(km_de('Nace el Mapocho'), 1),
    'km_hasta_santiago': round(km_de('Santiago centro'), 1),
    'km_hasta_maipo': round(km_de('Junta con el Maipo'), 1),
    'km_tramo': {n: round(gg.length / 1000, 1) for n, gg in partes},
    'comunas_que_cruza': cruza, 'n_comunas_que_cruza': len(cruza),
    'poblacion_zona': int(kp.population.sum()),
}
json.dump(res, open('datos/resumen.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
print(g[['nombre', 'km', 'altura', 'precision']].to_string())
