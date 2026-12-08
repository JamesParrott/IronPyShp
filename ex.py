import io
import shapefile

stream = io.BytesIO()

with shapefile.DbfWriter(stream) as w:
    w.field("n", "C", size=1)
    w.record("t")

stream.seek(0)
data = stream.read()

print(f"{len(data)=}, {data[-40:]=}")

with shapefile.DbfReader(stream) as r:
    print(r.records())