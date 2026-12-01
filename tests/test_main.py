import tempfile,unittest
from pathlib import Path
from main import analyze,haversine
class Tests(unittest.TestCase):
 def test_zero_distance(self):self.assertAlmostEqual(haversine((0,0),(0,0)),0)
 def test_gpx(self):
  xml='<gpx><trk><trkseg><trkpt lat="0" lon="0"><ele>10</ele></trkpt><trkpt lat="0" lon="0.01"><ele>15</ele></trkpt></trkseg></trk></gpx>'
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"x.gpx";p.write_text(xml);r=analyze(p)
  self.assertEqual(r["points"],2);self.assertEqual(r["elevation_gain_m"],5);self.assertGreater(r["distance_km"],1)
 def test_empty(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"x.gpx";p.write_text("<gpx/>")
   with self.assertRaises(ValueError):analyze(p)
