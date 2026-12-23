# El viaje del manganeso · Paralelo Sur #07

Mapa del camino que hizo el agua con metales que salió de la mina Los Bronces, de la minera Anglo American, desde fines de noviembre de 2026: el estero San Francisco, el río Mapocho a través de Santiago y el río Maipo hasta el mar en San Antonio. Carrusel e historias de Instagram de [Paralelo Sur](https://www.instagram.com/paralelosur26/). Las tres primeras placas del carrusel son un solo mapa que se arma al deslizar, del mar a la mina.

![Mapa](salidas/paralelosur_07_panorama.jpg)

## Resultados

- Del pie de la mina, a unos 3.700 metros de altura, hasta el mar hay unos **212 km** de río: 26 km por el estero San Francisco, 98 km por el río Mapocho y 87 km por el río Maipo.
- El recorrido cruza **21 comunas**, entre ellas Lo Barnechea, Vitacura, Las Condes, Santiago, Peñaflor, Talagante, El Monte y San Antonio.
- El manganeso, uno de los metales del agua de la mina, se midió en tres puntos. La norma chilena de riego es 0,2 mg por litro:
  - estero San Francisco: entre 118 y 165 mg por litro, hasta 825 veces la norma;
  - Mapocho en Los Almendros, Lo Barnechea: 38 mg por litro, 190 veces;
  - toma de agua potable de Aguas Andinas: 8,28 mg por litro, 41 veces. Lo normal es menos de 0,6.
- Aguas Andinas detuvo 6 de sus 8 plantas que toman agua del Mapocho, que abastecen a Lo Barnechea, Vitacura y Las Condes. Se cerraron los 19 canales de riego del Mapocho, unas 32.000 hectáreas.

## Datos

- **Ríos**: estero San Francisco (en OpenStreetMap figura como río), río Mapocho, río Maipo y afluentes de OpenStreetMap, bajados con Nominatim.
- **Empresa**: la mina Los Bronces es operada por la minera Anglo American, según la prensa chilena y los comunicados de la propia empresa.
- **Mina** y **humedales** (humedal urbano del Mapocho en Pudahuel, santuario del humedal del río Maipo): OpenStreetMap.
- **Altura**: Copernicus DEM de 30 m, pasado a la grilla de cada mapa en `datos/relieve_mapa.tif` (historias, unos 46 m) y `datos/relieve_carrusel.tif` (carrusel, unos 61 m). El perfil se muestrea cada 250 m y se suaviza con una mediana móvil.
- **Comunas**: geoBoundaries, Chile nivel 3.
- **Ciudad**: Kontur Population para Chile (diciembre 2026), hexágonos H3 de unos 400 m.
- **Mediciones y hechos**: `datos/hechos.json`, cada dato con su fuente: resolución de la SMA (Emol, 9/12), Dra. Elizabeth Lam, CITRAM-UCN (Reporte Minero), Aguas Andinas ante el Senado (Emol, 14/12), La Tercera, BioBioChile y El Desconcierto (21/12).
- **Lugares**: `datos/puntos.csv`, escrito a mano con su fuente y precisión.

## Cómo se hizo

1. `scripts/01_datos_recorrido.py` baja los ríos, arma una red con `networkx` y busca el camino más corto por agua desde la mina hasta la desembocadura del Maipo. Mide el largo de cada tramo, saca el perfil de altura y recorta comunas, población y relieve. Escribe `datos/resumen.json`.
2. `scripts/02_qgis_mapa.py` se corre en la consola de Python de QGIS: arma el proyecto `mapocho_los_bronces.qgz` y exporta cada capa dos veces, con fondo transparente: a `capas/` para las historias (3240 x 1920) y a `capas_carrusel/` para el carrusel (3240 x 1350, un poco más al oeste para que entre el mar).
3. `scripts/03_carrusel.py` y `scripts/04_historias.py` arman los SVG en `diseno/`, con capas para editar en Inkscape. Los textos están convertidos a trazos. En el carrusel, las placas 1 a 3 son un solo mapa partido en tres, de oeste a este; las historias son otro mapa partido en tres, de este a oeste.
4. Los JPG de `salidas/` salen de esos SVG.

`scripts/capas_local.py` dibuja las mismas capas sin QGIS, con cairo, para probar el diseño.

**Límites**: el recorrido sigue los ríos de OpenStreetMap, no el caudal real ni los canales. Las comunas marcadas son las que nombraron Aguas Andinas y el gobierno, no todas las que pueden recibir el agua. Las mediciones son las publicadas hasta el 23 de diciembre de 2026 y salen de puntos y días distintos. No hay datos publicados de metales en el Maipo ni en el mar.

## Licencia

Código MIT. Diseño y mapas CC BY 4.0, citando a Paralelo Sur.
