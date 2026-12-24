"""Replace fallback-font badge labels with outlined Space Grotesk Bold lettering.
Run on freshly generated/source badges containing a text element. Existing outlined
badges are left intact, making repeated runs safe.
"""
from pathlib import Path
import math
import xml.etree.ElementTree as ET
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
ROOT=Path(__file__).resolve().parents[1]
FONT='/usr/share/fonts/truetype/artifacts/space-grotesk/SpaceGrotesk_700Bold.ttf'
NS='http://www.w3.org/2000/svg'
ET.register_namespace('',NS)
for f in sorted((ROOT/'assets/stack').glob('*.svg')):
 tree=ET.parse(f);root=tree.getroot();label=root.find(f'{{{NS}}}text')
 if label is None:continue
 name=label.text
 p=TextPath((0,0),name,size=12.5,prop=FontProperties(fname=FONT))
 parts=[]
 for v,c in p.iter_segments(curves=True,simplify=False):
  if c==79:parts.append('Z')
  else:parts.append({1:'M',2:'L',3:'Q',4:'C'}[c]+' '.join(f'{n:.2f}' for n in v))
 width=max(68,math.ceil(36+p.get_extents().x1+12))
 root.set('width',str(width));root.set('viewBox',f'0 0 {width} 32')
 root.find(f'{{{NS}}}rect').set('width',str(width-1))
 group=ET.SubElement(root,f'{{{NS}}}g',{'transform':'translate(36 21) scale(1 -1)','fill':label.attrib['fill'],'aria-label':name})
 ET.SubElement(group,f'{{{NS}}}path',{'d':' '.join(parts)})
 root.remove(label)
 tree.write(f,encoding='unicode')
 print(f.name,width)
