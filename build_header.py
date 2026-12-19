from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
p=Path(__file__).parent
plt.rcParams['svg.fonttype']='path'
f=plt.figure(figsize=(6,1.4),dpi=150)
a=f.add_axes([0,0,1,1]);a.set_xlim(0,600);a.set_ylim(140,0);a.axis('off')
font=FontProperties(fname='/usr/share/fonts/truetype/artifacts/caveat/Caveat_700Bold.ttf')
a.text(6,16,"hey, i'm jake.",fontproperties=font,fontsize=56,color='#C07865',va='top',rotation=1)
a.plot([18,95,198,285,364],[117,120,116,119,115],color='#C07865',lw=1.4,alpha=.7)
f.savefig(p/'assets/hello.svg',transparent=True)
f.savefig(p/'assets/hello.png',transparent=True)
