from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
p=Path(__file__).parent
plt.rcParams['svg.fonttype']='path'
f=plt.figure(figsize=(6,1.55),dpi=150)
a=f.add_axes([0,0,1,1]);a.set_xlim(0,600);a.set_ylim(155,0);a.axis('off')
hand=FontProperties(fname='/usr/share/fonts/truetype/artifacts/caveat/Caveat_700Bold.ttf')
serif=FontProperties(fname='/usr/share/fonts/truetype/artifacts/playfair-display/PlayfairDisplay_400Regular_Italic.ttf')
a.text(8,3,'hello there,',fontproperties=hand,fontsize=23,color='#A77968',va='top',rotation=2)
a.text(6,47,'Jake Cuenca',fontproperties=serif,fontsize=48,color='#AD7864',va='top')
a.plot([12,93,189],[137,140,137],color='#AD7864',lw=.9,alpha=.65)
f.savefig(p/'assets/hello.svg',transparent=True)
f.savefig(p/'assets/hello.png',transparent=True)
