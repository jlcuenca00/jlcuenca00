"""Original responsive project panels for the profile README.
Requires matplotlib and the fonts listed below; SVG lettering is outlined.
"""
from pathlib import Path
from html import escape
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
ROOT=Path(__file__).resolve().parents[1]
FONTS={'bold':'/usr/share/fonts/truetype/artifacts/space-grotesk/SpaceGrotesk_700Bold.ttf','regular':'/usr/share/fonts/truetype/artifacts/space-grotesk/SpaceGrotesk_400Regular.ttf','mono':'/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'}
def text(s,x,y,size,font='regular',cls='ink'):
 p=TextPath((0,0),s,size=size,prop=FontProperties(fname=FONTS[font]));d=[]
 for v,c in p.iter_segments(curves=True,simplify=False):
  d.append('Z' if c==79 else {1:'M',2:'L',3:'Q',4:'C'}[c]+' '.join(f'{n:.2f}' for n in v))
 return f'<g class="{cls}" aria-label="{escape(s,quote=True)}" transform="translate({x} {y}) scale(1 -1)"><path d="{" ".join(d)}"/></g>'
STYLE='''.surface{fill:#f6f8fa;stroke:#d1d9e0}.ink{fill:#1f2328}.muted{fill:#59636e}.link{fill:#0969da}.line{stroke:#d1d9e0;fill:none}@media(prefers-color-scheme:dark){.surface{fill:#161b22;stroke:#30363d}.ink{fill:#f0f3f6}.muted{fill:#9ba6b2}.link{fill:#58a6ff}.line{stroke:#30363d}}'''
def svg(w,h,body,title):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title,quote=True)}"><title>{escape(title)}</title><style>{STYLE}</style>{body}</svg>'
def panel(slug,name,category,status,description,mobile_description,stack):
 for mobile in [False,True]:
  w,h=(400,232) if mobile else (880,190);pad=22 if mobile else 28
  b=f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="9" class="surface"/>'
  b+=text(category,pad,31,11,'mono','muted')
  b+=text(status,w-(95 if status=='PROTOTYPE' else 60),31,11,'mono','muted')
  b+=text(name,pad,76,28 if mobile else 32,'bold')
  b+=f'<path d="M{w-43} 70l12 -12m-12 0h12v12" stroke-width="1.5" class="line"/>'
  lines=mobile_description if mobile else description
  for i,line in enumerate(lines):b+=text(line,pad,(110 if mobile else 111)+i*24,16.5 if mobile else 18)
  y=h-42;b+=f'<path d="M{pad} {y}H{w-pad}" class="line"/>'
  b+=text(stack,pad,h-20,10.5 if mobile else 12,'mono','muted')
  target=ROOT/'assets/building'/f'{slug}{"-mobile" if mobile else ""}.svg';target.write_text(svg(w,h,b,name+' — '+status.lower()))
panel('money-tracker','Money Tracker','ANDROID APP','BETA',['Offline-first expense tracking, quick shortcuts, and daily budgets.'],['Quick expenses, multiple wallets,','and daily budgets. Stored locally.'],'FLUTTER / DART / DRIFT / RIVERPOD')
panel('typing-roguelite','Typing Roguelite','GAME EXPERIMENT','PROTOTYPE',['Words power combat. Working on weapon builds, reactions, and readable chaos.'],['Words power combat. Experimenting','with weapons, elemental reactions,','and readable chaos.'],'GODOT / GDSCRIPT')
for mobile in [False,True]:
 w,h=(400,68) if mobile else (880,72)
 b=text('Currently building',2,30,24 if mobile else 28,'bold')
 if not mobile:b+=text('WORK IN PROGRESS',728,28,11,'mono','muted')
 b+=f'<path d="M2 53H{w-2}" class="line"/>'
 (ROOT/'assets/building'/f'heading{"-mobile" if mobile else ""}.svg').write_text(svg(w,h,b,'Currently building'))
print('Generated six responsive section assets.')
