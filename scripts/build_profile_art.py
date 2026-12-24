"""Build original self-contained SVG artwork for Jake's GitHub profile.
Requires matplotlib and the installed fonts below. No network requests.
"""
from pathlib import Path
from html import escape
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets'
FONTS = {
 'name': '/usr/share/fonts/truetype/artifacts/playfair-display/PlayfairDisplay_400Regular_Italic.ttf',
 'hand': '/usr/share/fonts/truetype/artifacts/caveat/Caveat_700Bold.ttf',
 'sans': '/usr/share/fonts/truetype/artifacts/space-grotesk/SpaceGrotesk_400Regular.ttf',
 'bold': '/usr/share/fonts/truetype/artifacts/space-grotesk/SpaceGrotesk_700Bold.ttf',
 'mono': '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',
}
def lettering(s, x, y, size, font='sans', cls='ink'):
 p=TextPath((0,0),s,size=size,prop=FontProperties(fname=FONTS[font]))
 parts=[]
 for v,c in p.iter_segments(curves=True,simplify=False):
  if c==1: parts.append('M'+' '.join(f'{n:.2f}' for n in v))
  elif c==2: parts.append('L'+' '.join(f'{n:.2f}' for n in v))
  elif c==3: parts.append('Q'+' '.join(f'{n:.2f}' for n in v))
  elif c==4: parts.append('C'+' '.join(f'{n:.2f}' for n in v))
  elif c==79: parts.append('Z')
 return f'<g class="{cls}" aria-label="{escape(s,quote=True)}" transform="translate({x} {y}) scale(1 -1)"><path d="{" ".join(parts)}"/></g>'
STYLE='''
.paper{fill:#F5F2EC}.panel{fill:#EDE9E0}.ink{fill:#292E2B}.muted{fill:#626B63}.accent{fill:#AF654D}.soft{fill:#D6B6A5}.line{stroke:#C9CFC5;fill:none}.trace{stroke:#AF654D;fill:none}.green{fill:#4C7667}.greenline{stroke:#4C7667;fill:none}
@media(prefers-color-scheme:dark){.paper{fill:#171D1B}.panel{fill:#202825}.ink{fill:#F1EBE0}.muted{fill:#B1BEB4}.accent{fill:#E6A58A}.soft{fill:#655047}.line{stroke:#42504A}.trace{stroke:#E6A58A}.green{fill:#9CC6B3}.greenline{stroke:#9CC6B3}}
'''
def svg(name,w,h,body,extra=''):
 s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(name)}</title><desc id="desc">Original animated profile artwork for Jake Cuenca. Software development, photography, and filmmaking.</desc><style>{STYLE}{extra}</style>{body}</svg>'''
 return s
# One coherent 15-second sequence. All labels have a complete static base state.
ANIM='''
.scene{opacity:0}.scene-code{opacity:1;animation:code 15s linear infinite}.scene-photo{animation:photo 15s linear infinite}.scene-film{animation:film 15s linear infinite}
@keyframes code{0%,29%{opacity:1}32%,96%{opacity:0}100%{opacity:1}}
@keyframes photo{0%,30%{opacity:0}34%,62%{opacity:1}65%,100%{opacity:0}}
@keyframes film{0%,63%{opacity:0}67%,95%{opacity:1}98%,100%{opacity:0}}
.typing{clip-path:inset(0 0 0 0);animation:type 15s steps(23,end) infinite}
@keyframes type{0%{clip-path:inset(0 100% 0 0)}14%,95%{clip-path:inset(0 0 0 0)}100%{clip-path:inset(0 100% 0 0)}}
.cursor{animation:cursor 1.2s steps(1,end) infinite,caret 15s steps(23,end) infinite}@keyframes caret{0%{transform:translateX(0)}14%,95%{transform:translateX(343px)}100%{transform:translateX(0)}}@keyframes cursor{0%,55%{opacity:1}56%,100%{opacity:0}}
.focus{transform-origin:778px 175px;animation:focus 15s ease-in-out infinite}@keyframes focus{0%,33%,64%,100%{transform:scale(1)}44%{transform:scale(.86)}53%{transform:scale(1)}}
.playhead{animation:play 15s linear infinite}@keyframes play{0%,65%{transform:translateX(0)}95%,100%{transform:translateX(165px)}}
.reduced{display:none}
@media(prefers-reduced-motion:reduce){.scene,.typing,.cursor,.focus,.playhead{animation:none!important}.scene-code{opacity:1}.scene-photo,.scene-film{opacity:0}.typing{clip-path:none}.cursor{opacity:0}.moving{display:none}.reduced{display:inline}}
'''
b='<rect width="960" height="350" rx="14" class="paper"/>'
b+='<path d="M32 54H928" class="line"/>'
b+=lettering('jake / cuenca',32,32,13,'mono','muted')
b+=lettering('DUMAGUETE, PH',780,32,12,'mono','muted')
b+=lettering('hey, i\'m',32,103,27,'hand','accent')
b+=lettering('Jake Cuenca.',29,183,69,'name')
b+='<g class="typing">'+lettering('building things i want to use.',34,228,19,'mono','accent')+'</g>'
b+='<rect x="34" y="211" width="2" height="21" class="accent cursor"/>'
b+=lettering('software, photographs & the occasional film.',34,274,18,'sans','muted')
b+='<path d="M34 306H570" class="line"/>'
b+=lettering('Asian College',34,329,12,'mono','muted')
b+=lettering('one project at a time.',371,329,12,'mono','muted')
# Original miniature desktop panel, not a screenshot or live status readout.
b+='<rect x="635" y="79" width="293" height="241" rx="10" class="panel"/><path d="M635 112H928" class="line"/>'
for x in [652,666,680]:b+=f'<circle cx="{x}" cy="96" r="3" class="soft"/>'
b+=lettering('on my desk',781,100,11,'mono','muted')
# CODE
b+='<g class="scene scene-code">'+lettering('01 / BUILD',656,145,11,'mono','muted')
b+=lettering('const jake = {',657,185,15,'mono','accent')
b+=lettering('  makes: "apps",',657,214,15,'mono')
b+=lettering('  caresAbout: "UX"',657,243,15,'mono')
b+=lettering('};',657,272,15,'mono','accent')
b+='<path d="M657 294H891" class="line"/></g>'
# PHOTO
b+='<g class="scene scene-photo">'+lettering('02 / SHOOT',656,145,11,'mono','muted')
b+='<g class="focus" stroke-width="2"><path d="M692 184V172H707 M850 172H865V184 M865 258V270H850 M707 270H692V258" class="trace"/></g>'
b+='<circle cx="778" cy="220" r="34" class="greenline" stroke-width="1.5"/><path d="M772 220H784M778 214V226" class="greenline"/>'
b+=lettering('look a little closer.',679,297,12,'mono','muted')+'</g>'
# FILM
b+='<g class="scene scene-film">'+lettering('03 / EDIT',656,145,11,'mono','muted')
for x,y,w,cl in [(658,183,58,'soft'),(723,183,93,'green'),(822,183,72,'soft'),(658,220,102,'green'),(768,220,126,'soft')]:b+=f'<rect x="{x}" y="{y}" width="{w}" height="25" rx="3" class="{cl}"/>'
for x in range(658,895,18):b+=f'<path d="M{x} 165V170" class="line"/>'
b+='<g class="playhead"><path d="M675 171V259" class="trace" stroke-width="2"/><path d="M670 167H680L675 173Z" class="accent"/></g>'
b+=lettering('finding the right cut.',671,297,12,'mono','muted')+'</g>'
(OUT/'intro-animated.svg').write_text(svg('Jake Cuenca — build, shoot, edit',960,350,b,ANIM))
# Companion divider: a tiny timeline playhead, with a full label at every point.
b='<path d="M0 37H960" class="line"/>'+lettering('SELECTED WORK',0,20,12,'mono','muted')+lettering('web / mobile / desktop',772,20,12,'mono','muted')
b+='<rect x="0" y="35" width="40" height="3" rx="1.5" class="accent moving"/><rect x="0" y="35" width="40" height="3" rx="1.5" class="accent reduced"/>'
extra='''.moving{animation:scan 10s ease-in-out infinite}.reduced{display:none}@keyframes scan{0%,100%{transform:translateX(0)}50%{transform:translateX(920px)}}@media(prefers-reduced-motion:reduce){.moving{display:none}.reduced{display:inline}}'''
(OUT/'work-animated.svg').write_text(svg('Selected work — web, mobile, desktop',960,49,b,extra))
print('Built intro-animated.svg and work-animated.svg')
