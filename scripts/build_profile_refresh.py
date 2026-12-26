"""Build local brand badges and original, unboxed project lettering.
Run from the repository root. Requires matplotlib; no runtime font requests.
Badges use a bold rectangular icon-and-name format, inspired by whatastickleydude.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen
from urllib.parse import quote
from html import escape
import json,xml.etree.ElementTree as ET
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
ROOT=Path(__file__).resolve().parents[1]
STACK=[
('html','HTML5','E34F26','html5','https://developer.mozilla.org/en-US/docs/Web/HTML'),
('css','CSS','663399','css','https://developer.mozilla.org/en-US/docs/Web/CSS'),
('javascript','JavaScript','323330','javascript','https://developer.mozilla.org/en-US/docs/Web/JavaScript'),
('php','PHP','777BB4','php','https://www.php.net/whatisphp'),
('python','Python','3776AB','python','https://www.python.org/about/'),
('dart','Dart','0175C2','dart','https://dart.dev/overview'),
('csharp','C#','512BD4','csharp','https://learn.microsoft.com/en-us/dotnet/csharp/tour-of-csharp/overview'),
('gdscript','GDScript','478CBF','godotengine','https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/gdscript_basics.html'),
('laravel','Laravel','FF2D20','laravel','https://laravel.com/php'),
('react','React','20232A','react','https://react.dev/learn'),
('tailwind','Tailwind CSS','06B6D4','tailwindcss','https://tailwindcss.com/docs'),
('alpine','Alpine.js','2D3441','alpinedotjs','https://alpinejs.dev/start-here'),
('flask','Flask','24292E','flask','https://flask.palletsprojects.com/en/stable/'),
('vite','Vite','646CFF','vite','https://vite.dev/guide/'),
('flutter','Flutter','02569B','flutter','https://flutter.dev/'),

('dotnet','.NET','512BD4','dotnet','https://learn.microsoft.com/en-us/dotnet/core/introduction'),
('godot','Godot','478CBF','godotengine','https://docs.godotengine.org/en/stable/about/introduction.html'),
('postgresql','PostgreSQL','4169E1','postgresql','https://www.postgresql.org/about/'),
('sqlite','SQLite','07405E','sqlite','https://www.sqlite.org/about.html'),
('git','Git','F05032','git','https://git-scm.com/about'),
('githubactions','GitHub Actions','2088FF','githubactions','https://docs.github.com/en/actions/get-started/understand-github-actions'),
]
def badge(row):
 slug,name,color,logo,url=row
 label=name.upper()
 font=FontProperties(fname='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
 glyphs=[];cursor=0.0
 for char in label:
  if char==' ':
   cursor+=4.5;continue
  p=TextPath((0,0),char,size=10,prop=font)
  d=[]
  for v,c in p.iter_segments(curves=True,simplify=False):
   d.append('Z' if c==79 else {1:'M',2:'L',3:'Q',4:'C'}[c]+' '.join(f'{n:.2f}' for n in v))
  glyphs.append(f'<path transform="translate({cursor:.2f} 0)" d="{" ".join(d)}"/>')
  cursor+=TextPath((0,0),char,size=10,prop=font).get_extents().width+1.8
 width=round(cursor+43)
 try:
  icon=ET.fromstring(urlopen(f'https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/{logo}.svg',timeout=30).read())
  icon.set('x','9');icon.set('y','6');icon.set('width','16');icon.set('height','16')
  icon.set('fill','white')
 except Exception:
  old=json.loads((ROOT/'scripts/stack-icon-fallbacks.json').read_text())
  if slug not in old: raise ValueError('Missing logo: '+slug)
  icon=ET.fromstring(old[slug]).find('{http://www.w3.org/2000/svg}svg')
  for rect in list(icon.findall('{http://www.w3.org/2000/svg}rect')):icon.remove(rect)
  icon.set('x','8');icon.set('y','5');icon.set('width','18');icon.set('height','18')
 body=f'<rect width="{width}" height="28" fill="#{color}"/>'+ET.tostring(icon,encoding='unicode')
 textcolor='#F7DF1E' if slug=='javascript' else '#61DAFB' if slug=='react' else '#fff'
 body+=f'<g transform="translate(33 18) scale(1 -1)" fill="{textcolor}">'+''.join(glyphs)+'</g>'
 data=f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="28" viewBox="0 0 {width} 28" role="img"><title>{escape(name)}</title>{body}</svg>'
 (ROOT/'assets/stack-badges'/f'{slug}.svg').write_text(data)
 return slug
FONTROOT=Path('/usr/share/fonts/truetype/artifacts/space-grotesk')
FONTS={'bold':FONTROOT/'SpaceGrotesk_700Bold.ttf','regular':FONTROOT/'SpaceGrotesk_400Regular.ttf','mono':Path('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf')}
def letter(s,x,y,size,font='regular',cls='ink'):
 p=TextPath((0,0),s,size=size,prop=FontProperties(fname=str(FONTS[font])));d=[]
 for v,c in p.iter_segments(curves=True,simplify=False):
  d.append('Z' if c==79 else {1:'M',2:'L',3:'Q',4:'C'}[c]+' '.join(f'{n:.2f}' for n in v))
 return f'<g class="{cls}" aria-label="{escape(s,quote=True)}" transform="translate({x} {y}) scale(1 -1)"><path d="{" ".join(d)}"/></g>'
STYLE='.ink{fill:#1f2328}.muted{fill:#59636e}.rule{stroke:#d1d9e0}.accent{fill:#d76528}@media(prefers-color-scheme:dark){.ink{fill:#f0f3f6}.muted{fill:#9ba6b2}.rule{stroke:#30363d}.accent{fill:#ffad66}}'
def svg(w,h,body,title):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title><style>{STYLE}</style>{body}</svg>'
def art():
 for slug,title,num in [('money-title','Money Tracker','01'),('typing-title','Typing Roguelite','02')]:
  b=letter(num,2,17,11,'mono','muted')+letter(title,2,63,36,'bold')
  (ROOT/'assets/building'/f'{slug}.svg').write_text(svg(430,79,b,title))
 for mobile in (False,True):
  w=400 if mobile else 880
  b=letter('Currently building',2,35,27 if mobile else 29,'bold')+f'<path d="M2 59H{w-2}" class="rule"/>'
  (ROOT/'assets/building'/f'section-title{"-mobile" if mobile else ""}.svg').write_text(svg(w,72,b,'Currently building'))
 # This is an explanatory sketch of the actual shotgun definition, not footage.
 for mobile in (False,True):
  w,h=(400,130) if mobile else (880,112)
  x=180 if mobile else 465
  b=letter('word_complete',4,40 if mobile else 44,17 if mobile else 21,'mono')
  b+=letter('SHOTGUN / 5 PROJECTILES',4,106 if mobile else 81,10 if mobile else 12,'mono','muted')
  b+=f'<path d="M{x} 40H{x+48}" class="rule" stroke-width="2"/>'
  for i in range(5):
   y=12+i*15
   b+=f'<path d="M{x+48} 40L{x+139} {y}" class="rule"/>'
   b+=f'<rect x="{x+139}" y="{y-2}" width="{9+i}" height="4" rx="1" class="accent"/>'
  (ROOT/'assets/building'/f'shotgun-sketch{"-mobile" if mobile else ""}.svg').write_text(svg(w,h,b,'Mechanic sketch: completing a word fires five shotgun projectiles.'))
if __name__=='__main__':
 for folder in ['assets/stack-badges','assets/building']:(ROOT/folder).mkdir(parents=True,exist_ok=True)
 # Sequential generation keeps font-outline fallback deterministic.
 print('Badges:',list(ThreadPoolExecutor(max_workers=6).map(badge,STACK)));art()
 (ROOT/'scripts/stack-manifest.json').write_text(json.dumps(STACK,indent=2)+'\n')
 for file in (ROOT/'assets').rglob('*.svg'):ET.parse(file)
 print('SVG XML valid')
