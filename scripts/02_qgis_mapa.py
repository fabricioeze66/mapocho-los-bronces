# -*- coding: utf-8 -*-
"""PARALELO SUR #07 · El viaje del manganeso. Simboliza en QGIS el recorrido del agua desde la mina Los Bronces
hasta el mar y renderiza capas transparentes con la misma extensión para el diseño. Correr en la consola de Python de QGIS."""
import os, json
from qgis.core import (QgsProject, QgsVectorLayer, QgsRasterLayer, QgsFillSymbol, QgsLineSymbol, QgsRendererCategory,
    QgsCategorizedSymbolRenderer, QgsSingleSymbolRenderer, QgsHillshadeRenderer, QgsMapSettings, QgsMapRendererParallelJob,
    QgsRectangle, QgsCoordinateReferenceSystem, QgsLinePatternFillSymbolLayer, QgsRasterDataProvider)
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QColor

B = r'C:\Users\pc\geopython\mapocho-los-bronces'
D = os.path.join(B, 'datos'); OUT = os.path.join(B, 'capas'); os.makedirs(OUT, exist_ok=True)
CRS = QgsCoordinateReferenceSystem('EPSG:32719')
capa = lambda f, n: QgsVectorLayer(os.path.join(D, f), n, 'ogr')

relieve = QgsRasterLayer(os.path.join(D, 'relieve_mapa.tif'), 'Relieve')
prov = relieve.dataProvider()                          # suavizar el modelo antes de sombrear: sin esto salen escalones
prov.enableProviderResampling(True)
prov.setZoomedInResamplingMethod(QgsRasterDataProvider.ResamplingMethod.Cubic)
prov.setZoomedOutResamplingMethod(QgsRasterDataProvider.ResamplingMethod.Cubic)
hs = QgsHillshadeRenderer(prov, 1, 315, 40); hs.setZFactor(1.5); hs.setMultiDirectional(True)
relieve.setRenderer(hs); relieve.renderer().setOpacity(0.45)

com = capa('comunas.geojson', 'Comunas')
base = QgsFillSymbol.createSimple({'color': '0,0,0,0', 'outline_color': '110,104,95,200', 'outline_width': '0.18', 'outline_style': 'dash'})
potable = QgsFillSymbol.createSimple({'color': '242,183,5,115', 'outline_color': '20,20,20,230', 'outline_width': '0.3'})
riego = QgsFillSymbol.createSimple({'color': '0,0,0,0', 'outline_color': '20,20,20,230', 'outline_width': '0.3'})
rayas = QgsLinePatternFillSymbolLayer(); rayas.setLineAngle(45); rayas.setDistance(1.2); rayas.setLineWidth(0.4); rayas.setColor(QColor('#F2B705'))
riego.appendSymbolLayer(rayas)
r = QgsCategorizedSymbolRenderer('grupo', [QgsRendererCategory('agua potable', potable, 'Agua potable: plantas detenidas'),
                                          QgsRendererCategory('riego', riego, 'Riego: bocatomas cerradas'),
                                          QgsRendererCategory('', base, 'Otras comunas')])
com.setRenderer(r)

pob = capa('poblacion.geojson', 'Ciudad (Kontur)'); pob.setSubsetString('"population" >= 1500')
pob.setRenderer(QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({'color': '138,132,122,128', 'outline_style': 'no'})))
mar = capa('comunas.geojson', 'Tierra')            # el mar es el fondo: se pinta la tierra con papel
mar.setRenderer(QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({'color': '237,230,214,255', 'outline_style': 'no'})))
rios = capa('otros_rios.geojson', 'Otros ríos')
rios.setRenderer(QgsSingleSymbolRenderer(QgsLineSymbol.createSimple({'color': '20,20,20,205', 'width': '0.35'})))
hum = capa('humedales.geojson', 'Humedales')
hum.setRenderer(QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({'color': '247,242,231,230', 'outline_color': '20,20,20,255', 'outline_width': '0.35', 'outline_style': 'dot'})))
rec = capa('recorrido.geojson', 'Recorrido del agua')
def linea(cortada):
    s = QgsLineSymbol.createSimple({'color': '247,242,231,255', 'width': '2.4', 'capstyle': 'round'})
    s2 = QgsLineSymbol.createSimple({'color': '215,38,46,255', 'width': '1.5', 'capstyle': 'round', 'line_style': 'dash' if cortada else 'solid', 'customdash': '4;2', 'use_custom_dash': '1' if cortada else '0'})
    s.appendSymbolLayer(s2.symbolLayer(0).clone()); return s
rec.setRenderer(QgsCategorizedSymbolRenderer('tramo', [QgsRendererCategory('Río San Francisco', linea(False), 'Río San Francisco'),
    QgsRendererCategory('Río Mapocho', linea(False), 'Río Mapocho'), QgsRendererCategory('Río Maipo', linea(True), 'Río Maipo (en alerta)')]))
mina = capa('mina.geojson', 'Mina Los Bronces')
mina.setRenderer(QgsSingleSymbolRenderer(QgsFillSymbol.createSimple({'color': '20,20,20,235', 'outline_style': 'no'})))

pr = QgsProject(); pr.setCrs(CRS)
for l in (relieve, mar, pob, com, hum, rios, rec, mina): pr.addMapLayer(l)
pr.write(os.path.join(B, 'mapocho_los_bronces.qgz'))

EXT = QgsRectangle(251000, 6251556, 401000, 6340444)
W, H = 3240, 1920
def render(capas, nombre, fondo=QColor(0, 0, 0, 0)):
    ms = QgsMapSettings(); ms.setLayers(capas); ms.setDestinationCrs(CRS); ms.setOutputSize(QSize(W, H))
    ms.setOutputDpi(225); ms.setBackgroundColor(fondo); ms.setExtent(EXT)   # 225 dpi: mismo grosor que las capas de prueba
    j = QgsMapRendererParallelJob(ms); j.start(); j.waitForFinished(); j.renderedImage().save(os.path.join(OUT, nombre), 'PNG')
    v = ms.visibleExtent(); return {'xmin': v.xMinimum(), 'ymin': v.yMinimum(), 'xmax': v.xMaximum(), 'ymax': v.yMaximum(), 'w': W, 'h': H}
info = {'crs': 'EPSG:32719', 'tierra': render([mar], 'tierra.png'), 'relieve': render([relieve], 'relieve.png'), 'ciudad': render([pob], 'ciudad.png'),
        'comunas': render([com], 'comunas.png'), 'humedales': render([hum], 'humedales.png'), 'rios': render([rios], 'rios.png'),
        'recorrido': render([rec], 'recorrido.png'), 'mina': render([mina], 'mina.png')}
render([mina, rec, rios, hum, com, pob, relieve, mar], 'mapa_qgis.png', QColor('#C9C1B0'))
json.dump(info, open(os.path.join(OUT, 'extension.json'), 'w'), indent=1)
print('PARALELO SUR #07 · capas listas en', OUT)
