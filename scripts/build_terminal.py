"""Regenerate the compact terminal section. Python standard library only."""
from pathlib import Path
from html import escape
ROOT = Path(__file__).resolve().parents[1]
STYLE = """
.panel{fill:#f6f8fa;stroke:#d1d9e0}.ink{fill:#1f2328}.muted{fill:#59636e}.name{fill:#0969da}.prompt{fill:#1a7f37}.rule{stroke:#d1d9e0}.cursor{animation:blink 1.2s steps(1,end) infinite}
@keyframes blink{0%,55%{opacity:1}56%,100%{opacity:0}}
@media(prefers-color-scheme:dark){.panel{fill:#161b22;stroke:#30363d}.ink{fill:#e6edf3}.muted{fill:#9ba6b2}.name{fill:#79c0ff}.prompt{fill:#3fb950}.rule{stroke:#30363d}}
@media(prefers-reduced-motion:reduce){.cursor{animation:none}}
text{font-family:ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace}
"""
def line(value,x,y,size=16,cls="ink",bold=False):
    weight=' font-weight="600"' if bold else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}"{weight}>{escape(value)}</text>'
def terminal(mobile=False):
    w,h=(400,278) if mobile else (880,238)
    pad=20 if mobile else 28
    body=f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="8" class="panel"/>'
    body+=line('$',pad,35,16,'prompt')+line('currently building',pad+23,35,16,'ink')
    body+=f'<path d="M1 54H{w-1}" class="rule"/>'
    body+=line('budget-tracker',pad,88,18,'name',True)
    body+=line('[beta]',w-(90 if mobile else 105),88,13,'muted')
    if mobile:
        body+=line('Quick expenses. Multiple wallets.',pad,115,14,'muted')
        body+=line('Offline, on Android.',pad,137,14,'muted')
        y=181
    else:
        body+=line('Quick expenses, multiple wallets. Offline, on Android.',pad,116,17,'muted')
        y=157
    body+=line('typing-roguelite',pad,y,18,'name',True)
    body+=line('[prototype]',w-(114 if mobile else 143),y,11 if mobile else 13,'muted')
    body+=line('Type words. Fight hordes.',pad,y+27,14 if mobile else 17,'muted')
    cursor_y=h-22
    body+=line('$',pad,cursor_y,16,'prompt')
    body+=f'<rect x="{pad+22}" y="{cursor_y-13}" width="9" height="16" class="ink cursor"/>'
    desc='Currently building: budget-tracker, an offline Android expense tracker in beta; and typing-roguelite, a typing-powered combat prototype.'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>Currently building</title><desc>{desc}</desc><style>{STYLE}</style>{body}</svg>'

def terminal_segment(kind,mobile=False):
    import xml.etree.ElementTree as ET
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    root=ET.fromstring(terminal(mobile))
    # Native README anchors wrap separate images, making each visible project
    # row clickable. Transparent crops sit inside one native terminal table.
    for rect in list(root.findall("{http://www.w3.org/2000/svg}rect")):
        if rect.get("class")=="panel":
            root.remove(rect)
    if mobile:
        cuts={"header":(0,54),"money":(54,100),"typing":(154,124)}
        width=400
    else:
        cuts={"header":(0,54),"money":(54,82),"typing":(136,102)}
        width=880
    top,height=cuts[kind]
    root.set("height",str(height))
    root.set("viewBox",f"0 {top} {width} {height}")
    root.find("{http://www.w3.org/2000/svg}title").text={
        "header":"Currently building",
        "money":"budget-tracker — Android beta",
        "typing":"typing-roguelite — prototype"
    }[kind]
    return ET.tostring(root,encoding="unicode")
if __name__=="__main__":
    target=ROOT/'assets/building'
    target.mkdir(parents=True,exist_ok=True)
    for mobile in (False,True):
        suffix="-mobile" if mobile else ""
        for kind in ("header","money","typing"):
            slug={"header":"header","money":"budget-tracker","typing":"typing-roguelite"}[kind]
            (target/f"terminal-{slug}{suffix}.svg").write_text(terminal_segment(kind,mobile),encoding="utf-8")
