"""Generate SVG text for the snake attribution and footer link labels.
GitHub controls native README fonts; these outlined labels preserve typography
while the surrounding native anchors preserve keyboard and link behavior.
"""
from pathlib import Path
from html import escape
import math
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
ROOT=Path(__file__).resolve().parents[1]
FONTROOT=Path('/usr/share/fonts/truetype/artifacts/space-grotesk')
FONTS={'regular':FONTROOT/'SpaceGrotesk_400Regular.ttf','bold':FONTROOT/'SpaceGrotesk_700Bold.ttf'}
NS='http://www.w3.org/2000/svg'
def render(name,label,size=15,bold=False,italic=False,link=True):
 path=TextPath((0,0),label,size=size,prop=FontProperties(fname=FONTS['bold' if bold else 'regular']))
 box=path.get_extents();padding=5 if italic else 2
 width=math.ceil(box.x1)+padding*2+(3 if italic else 0)
 height=24;baseline=17.5 if size==15 else 17
 parts=[]
 for v,c in path.iter_segments(curves=True,simplify=False):
  if c==79:parts.append('Z')
  else:parts.append({1:'M',2:'L',3:'Q',4:'C'}[c]+' '.join(f'{n:.2f}' for n in v))
 fg,dark=('#0969da','#58a6ff') if link else ('#59636e','#9ba6b2')
 transform=f'translate({padding} {baseline})'+(' skewX(-10)' if italic else '')+' scale(1 -1)'
 s=f'<svg xmlns="{NS}" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label,quote=True)}"><title>{escape(label)}</title><style>.label{{fill:{fg}}}@media(prefers-color-scheme:dark){{.label{{fill:{dark}}}}}</style><g class="label" transform="{transform}"><path d="{" ".join(parts)}"/></g></svg>'
 p=ROOT/'assets/text'/f'{name}.svg';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
 return width

def render_separator():
 # A narrow canvas keeps four footer links compact without moving the dot baseline.
 s='<svg xmlns="http://www.w3.org/2000/svg" width="12" height="24" viewBox="0 0 12 24" aria-hidden="true"><style>.dot{fill:#59636e}@media(prefers-color-scheme:dark){.dot{fill:#9ba6b2}}</style><circle cx="6" cy="12" r="1.5" class="dot"/></svg>'
 p=ROOT/'assets/text/middle-dot-compact.svg';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
 return 12

if __name__=='__main__':
 for args in [
  ('credit-prefix','generated with',12.5,False,True,False),
  ('credit-link','Platane/snk',12.5,False,True,True),
  ('portfolio','Portfolio',15,True,False,True),
  ('creative','Photos & films',15,True,False,True),
  ('email','Email',15,True,False,True),
  ('resume','Résumé',15,True,False,True),
 ]:
  print(args[0],render(*args))

if __name__=='__main__':
 print('middle-dot-compact',render_separator())
