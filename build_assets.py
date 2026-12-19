from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Polygon
from matplotlib.font_manager import FontProperties
from PIL import Image
import xml.etree.ElementTree as ET
root=Path(__file__).parent
assets=root/'assets'
regular=FontProperties(fname='/usr/share/fonts/truetype/artifacts/space-grotesk/SpaceGrotesk_400Regular.ttf')
bold=FontProperties(fname='/usr/share/fonts/truetype/artifacts/space-grotesk/SpaceGrotesk_700Bold.ttf')
BG='#141713'; FG='#F3F0E7'; MUT='#B5BCAD'; GREEN='#CAEF79'; LINE='#373E32'
plt.rcParams['svg.fonttype']='path'
previews=[]
def canvas(h):
 f=plt.figure(figsize=(10,h/100),dpi=140,facecolor=BG); a=f.add_axes([0,0,1,1]);a.set_xlim(0,1000);a.set_ylim(h,0);a.axis('off');return f,a

def text(a,x,y,s,size=15,color=FG,weight=False,**kw):
 a.text(x,y,s,fontsize=size*.72,fontproperties=bold if weight else regular,color=color,va='top',**kw)
def save(f,n):
 f.savefig(assets/(n+'.svg'),facecolor=BG);f.savefig(assets/(n+'.png'),facecolor=BG,dpi=140);previews.append(assets/(n+'.png'));plt.close(f)
f,a=canvas(420)
text(a,42,28,'JL / CUENCA',16,GREEN,True);text(a,690,28,'DEVELOPMENT  ×  VISUAL ARTS',13,MUT)
a.plot([42,958],[65,65],color=LINE,lw=1)
text(a,36,80,'JAKE CUENCA',99,FG,True)
text(a,42,213,'Code with purpose.',39,FG,True)
text(a,42,263,'Create with an eye for detail.',29,GREEN)
text(a,42,355,'IT STUDENT  /  DUMAGUETE, PH',14,MUT)
text(a,690,355,'SOFTWARE · DESIGN · FILM',14,MUT)
# A small original lens / crosshair emblem.
for radius in [68,47,25]:a.add_patch(Circle((861,260),radius,fill=False,edgecolor=GREEN,lw=1.2))
for dx,dy in [(0,85),(0,-85),(85,0),(-85,0)]:a.plot([861+dx*.78,861+dx],[260+dy*.78,260+dy],color=GREEN,lw=1.2)
a.add_patch(Circle((861,260),4,color=GREEN))
save(f,'header')
projects=[('01','DAR-LTCMS','WORKFLOWS / CAPSTONE','Laravel · PostgreSQL · Leaflet','dar'),('02','Budget Tracker','PERSONAL FINANCE / ANDROID','Flutter · Dart · Drift · Riverpod','budget'),('03','COTW Live Tracker','GAME COMPANION / FORK','C# · .NET · WPF','cotw')]
for num,title,label,stack,n in projects:
 f,a=canvas(210)
 a.add_patch(Rectangle((0,0),7,210,color=GREEN));text(a,38,25,num,15,GREEN,True);text(a,85,25,label,13,MUT)
 text(a,37,69,title,43,FG,True);text(a,40,151,stack,17,GREEN)
 a.plot([660,660],[25,184],color=LINE,lw=1)
 if n=='dar':
  for xy in [[(716,50),(795,35),(819,99),(740,119)],[(795,35),(899,62),(882,125),(819,99)],[(740,119),(819,99),(847,173),(752,176)],[(819,99),(882,125),(921,171),(847,173)]]:
   a.add_patch(Polygon(xy,fill=False,edgecolor=GREEN,lw=1.2))
  a.add_patch(Circle((819,99),7,color=GREEN))
 elif n=='budget':
  a.add_patch(FancyBboxPatch((715,31),208,148,boxstyle='round,pad=0,rounding_size=14',fill=False,edgecolor=LINE,lw=1.4))
  for x,h in [(746,31),(787,54),(828,73),(869,100)]:a.add_patch(Rectangle((x,150-h),20,h,color=GREEN,alpha=.5+(x-746)/250))
  a.plot([735,902],[151,151],color=MUT,lw=1)
 else:
  for r in [30,59,86]:a.add_patch(Circle((817,105),r,fill=False,edgecolor=LINE,lw=1))
  a.plot([723,911],[105,105],color=LINE);a.plot([817,817],[13,197],color=LINE)
  for x,y in [(791,76),(858,112),(789,151),(838,59)]:a.add_patch(Circle((x,y),4,color=GREEN))
  a.add_patch(Circle((817,105),6,color=FG))
 save(f,n)
f,a=canvas(130)
text(a,40,23,'ALSO BEHIND A CAMERA.',29,FG,True)
text(a,40,78,'Photography  /  Filmmaking  /  Graphic design',18,MUT)
text(a,860,35,'[ JC ]',29,GREEN,True)
save(f,'footer')
# A static design proof of the exact assets, not a claimed GitHub screenshot.
ims=[Image.open(p).convert('RGB') for p in previews]
out=Image.new('RGB',(ims[0].width,sum(i.height for i in ims)+24*(len(ims)-1)),BG)
y=0
for im in ims:out.paste(im,(0,y));y+=im.height+24
out.save(root/'design-preview.png')
for p in assets.glob('*.svg'):
 ET.parse(p)
 assert '<script' not in p.read_text()
print('Generated and parsed 5 SVG assets; custom letters are vector paths.')
