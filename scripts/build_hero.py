"""Generate the profile hero only. Python + matplotlib, no network services.
Font paths are local build inputs; all lettering is converted to vector paths.
"""
from pathlib import Path
from html import escape
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
ROOT=Path(__file__).resolve().parents[1]
FONTS={
 'name':'/usr/share/fonts/truetype/artifacts/space-grotesk/SpaceGrotesk_700Bold.ttf',
 'body':'/usr/share/fonts/truetype/artifacts/space-grotesk/SpaceGrotesk_400Regular.ttf',
 'mono':'/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',
}
def path_for(s,size,font):
 return TextPath((0,0),s,size=size,prop=FontProperties(fname=FONTS[font]))
def width(s,size,font='mono'):
 return path_for(s,size,font).get_extents().width

def label(s,x,y,size,font='mono',cls='ink'):
 p=path_for(s,size,font);parts=[]
 for v,c in p.iter_segments(curves=True,simplify=False):
  if c==79:parts.append('Z')
  else:parts.append({1:'M',2:'L',3:'Q',4:'C'}[c]+' '.join(f'{n:.2f}' for n in v))
 return f'<g class="{cls}" aria-label="{escape(s,quote=True)}" transform="translate({x:.2f} {y}) scale(1 -1)"><path d="{" ".join(parts)}"/></g>'

def build(w,h,mobile=False):
 pad=20 if mobile else 32
 name_size=48 if mobile else 78
 role_size=17 if mobile else 25
 name_y=122 if mobile else 145
 role_y=264 if mobile else 259
 footer_y=316 if mobile else 324
 meta_size=10 if mobile else 13
 css='''
.paper{fill:#ffffff}.ink{fill:#1f2328}.muted{fill:#59636e}.line{fill:none;stroke:#d1d9e0}.caret{fill:#0969da}
@media(prefers-color-scheme:dark){.paper{fill:#0d1117}.ink{fill:#f0f3f6}.muted{fill:#9ba6b2}.line{stroke:#30363d}.caret{fill:#58a6ff}}
.role{opacity:0}.role0{opacity:1}
@keyframes cycle{0%,30%{opacity:1}33.334%,100%{opacity:0}}
@keyframes reveal{0%{clip-path:inset(0 100% 0 0)}8%,28%{clip-path:inset(0 0 0 0)}33.334%,100%{clip-path:inset(0 100% 0 0)}}
@keyframes blink{0%,40%,100%{opacity:1}60%,80%{opacity:0}}
'''
 body=f'<rect width="{w}" height="{h}" class="paper"/>'
 body+=label('@jlcuenca00',pad,28,meta_size,cls='muted')
 place='DUMAGUETE, PH'
 body+=label(place,w-pad-width(place,meta_size),28,meta_size,cls='muted')
 body+=f'<path d="M{pad} 47H{w-pad}" class="line"/>'
 title='Jake Cuenca'
 body+=label(title,(w-width(title,name_size,'name'))/2,name_y,name_size,'name')
 intro=[
  "I’m an IT student building web systems, mobile apps, and game prototypes.",
  "I’m interested in making everyday tools simpler and interactions feel better.",
 ]
 intro_size=14 if mobile else 18
 intro_y=158 if mobile else 186
 for sentence in intro:
  current=''
  lines=[]
  for word in sentence.split():
   candidate=(current+' '+word).strip()
   if current and width(candidate,intro_size,'body')>w-2*pad:
    lines.append(current)
    current=word
   else:current=candidate
  if current:lines.append(current)
  for line in lines:
   body+=label(line,(w-width(line,intro_size,'body'))/2,intro_y,intro_size,'body',cls='muted')
   intro_y+=20 if mobile else 25
 roles=['web & mobile development','game development','photography & filmmaking']
 for i,s in enumerate(roles):
  delay=i*7
  tw=width(s,role_size);x=(w-tw)/2
  css+=f'.role{i}{{animation:cycle 21s linear {delay}s infinite}}.type{i}{{animation:reveal 21s steps({len(s)},end) {delay}s infinite}}'
  css+=f'@keyframes follow{i}{{0%{{transform:translateX(0)}}8%,28%{{transform:translateX({tw+5:.2f}px)}}33.334%,100%{{transform:translateX(0)}}}}'
  css+=f'.caret{i}{{animation:follow{i} 21s steps({len(s)},end) {delay}s infinite,blink 1.2s ease-in-out infinite}}'
  body+=f'<g class="role role{i}"><g class="type{i}">'+label(s,x,role_y,role_size,cls='muted')+'</g>'
  body+=f'<rect x="{x:.2f}" y="{role_y-role_size+3}" width="2" height="{role_size}" class="caret caret{i}"/></g>'
 footer='BS Information Technology / Asian College'
 fsize=10 if mobile else 13
 body+=f'<path d="M{pad} {footer_y-23}H{w-pad}" class="line"/>'
 body+=label(footer,(w-width(footer,fsize))/2,footer_y,fsize,cls='muted')
 css+='''@media(prefers-reduced-motion:reduce){.role,[class^="type"],.caret{animation:none!important}.role0{opacity:1}.role1,.role2{opacity:0}[class^="type"]{clip-path:none}.caret{display:none}}'''
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">Jake Cuenca</title><desc id="desc">I’m an IT student building web systems, mobile apps, and game prototypes. I’m interested in making everyday tools simpler and interactions feel better. Studying at Asian College in Dumaguete, Philippines.</desc><style>{css}</style>{body}</svg>'
if __name__=='__main__':
 (ROOT/'assets').mkdir(exist_ok=True)
 (ROOT/'assets/hero-intro.svg').write_text(build(960,348))
 (ROOT/'assets/hero-intro-mobile.svg').write_text(build(440,340,True))
 print('Built desktop and mobile hero SVGs.')
