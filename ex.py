import os, time
import shapefile
print("pyshp", shapefile.__version__)

def make_polygon(n: int, disjoint: bool=False) -> shapefile.Polygon:
    rings = []
    for i in range(n):
        s = 10.0 + i * 0.001
        ox = i * 100.0 if disjoint else 0.0
        rings.append([(ox,0),(ox,s),(ox+s,s),(ox+s,0),(ox,0)])
        rings.append([(ox+4,4),(ox+6,4),(ox+6,6),(ox+4,6),(ox+4,4)])
    return shapefile.Polygon(lines=rings)

for j in (500,1000):
    for disjoint in (False,True):
        polygon = make_polygon(j,disjoint)
        t0=time.time()
        multipolygon = polygon.__geo_interface__
        print(f"j={j} disjoint={disjoint} geojson={time.time()-t0:.3f}s {len(multipolygon['coordinates'])=}")