import tempfile
from pathlib import Path

import shapefile

with tempfile.TemporaryDirectory() as d:
    with shapefile.Writer(Path(d) / "test") as w:
        w.field("n", "C", size=1)
        w.poly([[[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 0.0]]])
        w.record("t")
    data = (Path(d) / "test.dbf").read_bytes()
    print(len(data), data[-40:])
    with shapefile.Reader(Path(d) / "test") as r:
        print(r.records())