#!/usr/bin/env python3
"""Local GPX track statistics."""
import argparse,json,math,sys
from xml.etree import ElementTree as ET
def local(tag): return tag.rsplit("}",1)[-1]
def haversine(a,b):
 r=6371008.8;p1,p2=math.radians(a[0]),math.radians(b[0]);dp=math.radians(b[0]-a[0]);dl=math.radians(b[1]-a[1]);h=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
 return 2*r*math.asin(min(1,math.sqrt(h)))
def analyze(path):
 root=ET.parse(path).getroot();segs=[]
 for node in root.iter():
  kind=local(node.tag)
  if kind not in ("trkseg","rte"):continue
  want="trkpt" if kind=="trkseg" else "rtept";pts=[]
  for x in node:
   if local(x.tag)!=want:continue
   try:lat,lon=float(x.attrib["lat"]),float(x.attrib["lon"])
   except (KeyError,ValueError):continue
   e=next((y.text for y in x if local(y.tag)=="ele"),None)
   try:e=float(e) if e is not None else None
   except ValueError:e=None
   pts.append((lat,lon,e))
  if pts:segs.append(pts)
 if not segs:raise ValueError("No usable track or route points found")
 dist=gain=loss=0.;count=0
 for pts in segs:
  count+=len(pts)
  for a,b in zip(pts,pts[1:]):
   dist+=haversine(a[:2],b[:2])
   if a[2] is not None and b[2] is not None:
    delta=b[2]-a[2]
    if delta>0:gain+=delta
    else:loss-=delta
 return {"segments":len(segs),"points":count,"distance_km":round(dist/1000,3),"elevation_gain_m":round(gain,1),"elevation_loss_m":round(loss,1)}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("gpx");ap.add_argument("--json",action="store_true");a=ap.parse_args()
 try:r=analyze(a.gpx)
 except (OSError,ET.ParseError,ValueError) as e:print(f"gpx-metrics: {e}",file=sys.stderr);return 2
 if a.json:print(json.dumps(r,indent=2))
 else:
  for k,v in r.items():print(f"{k.replace('_',' ').title()}: {v}")
 return 0
if __name__=="__main__":raise SystemExit(main())
