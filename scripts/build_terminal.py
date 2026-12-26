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
    body+=line('money-tracker',pad,88,18,'name',True)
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
    desc='Currently building: Money Tracker, an offline Android expense tracker in beta; and Typing Roguelite, a typing-powered combat prototype.'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>Currently building</title><desc>{desc}</desc><style>{STYLE}</style>{body}</svg>'

def terminal_segment(kind,mobile=False):
    import xml.etree.ElementTree as ET
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    root=ET.fromstring(terminal(mobile))
    # Native README anchors wrap separate images, making each visible project
    # row clickable. Subtly tinted crops sit inside one native terminal table.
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
    # Keep the treatment quiet: a low-opacity wash and a short edge marker.
    # Explicit crop coordinates preserve the existing text and clickable rows.
    if kind != "header":
        ns="{http://www.w3.org/2000/svg}"
        accent="#2f9e88" if kind=="money" else "#7b78c9"
        background=ET.Element(ns+"rect",{
            "x":"0","y":str(top),"width":str(width),"height":str(height),
            "rx":"5","fill":accent,"fill-opacity":"0.055"})
        edge=ET.Element(ns+"rect",{
            "x":"0","y":str(top+16),"width":"2","height":str(height-32),
            "rx":"1","fill":accent,"fill-opacity":"0.28"})
        root.insert(0,background)
        root.insert(1,edge)
        # Original project-specific linework, faded toward the reading area.
        defs=ET.Element(ns+"defs")
        fade=ET.SubElement(defs,ns+"linearGradient",{"id":"texture-fade"})
        for offset,opacity in [("0%","0"),("42%","0"),("68%","0.28"),("100%","1")]:
            ET.SubElement(fade,ns+"stop",{"offset":offset,"stop-color":"white","stop-opacity":opacity})
        mask=ET.SubElement(defs,ns+"mask",{"id":"texture-mask","maskUnits":"userSpaceOnUse","x":"0","y":str(top),"width":str(width),"height":str(height)})
        ET.SubElement(mask,ns+"rect",{"x":"0","y":str(top),"width":str(width),"height":str(height),"fill":"url(#texture-fade)"})
        motif=ET.Element(ns+"g",{"mask":"url(#texture-mask)","stroke":accent,"stroke-width":"1","fill":"none","opacity":"0.19","aria-hidden":"true"})
        def mark(tag,**attrs):
            return ET.SubElement(motif,ns+tag,{k.replace("_","-"):str(v) for k,v in attrs.items()})
        if kind=="money":
            # Ledger ruling, a receipt with a torn edge, and stacked coins.
            for y in range(top+10,top+height,18):
                mark("path",d=f"M{width-360} {y}H{width}",opacity=".36")
            for x in range(width-330,width,56):
                mark("path",d=f"M{x} {top}V{top+height}",stroke_dasharray="2 5",opacity=".3")
            x,y=width-92,top+8
            receipt=mark("g",transform=f"rotate(-10 {x+28} {y+33})")
            ET.SubElement(receipt,ns+"path",{"d":f"M{x} {y}h54v61l-6 -4 -6 4 -6 -4 -6 4 -6 -4 -6 4 -6 -4 -6 4Z","stroke-width":"1.3"})
            for dy,length in [(12,30),(20,36),(28,23),(40,34),(49,19)]:
                ET.SubElement(receipt,ns+"path",{"d":f"M{x+9} {y+dy}h{length}","stroke-width":"1.2"})
            for dx,dy in [(0,0),(6,-5)]:
                mark("ellipse",cx=width-146+dx,cy=top+height-22+dy,rx=18,ry=9)
        else:
            # Arena grid, small enemy pixels, targeting marks and key outlines.
            for x in range(width-340,width,24):
                mark("path",d=f"M{x} {top}V{top+height}",opacity=".18")
            for y in range(top+8,top+height,24):
                mark("path",d=f"M{width-340} {y}H{width}",opacity=".18")
            for x,dy,size in [(width-268,22,5),(width-220,45,7),(width-173,17,4),(width-124,56,5)]:
                cy=top+dy
                mark("path",d=f"M{x} {cy-size}l{size} {size} -{size} {size} -{size} -{size}Z",fill=accent,stroke="none")
                mark("rect",x=x-10,y=cy-10,width=20,height=20,stroke_dasharray="3 5",opacity=".45")
            x,y=width-62,top+26
            mark("path",d=f"M{x-15} {y}h9m12 0h9M{x} {y-15}v9m0 12v9",stroke_width="1.5")
            for i in range(3):
                x=width-106+i*27
                mark("rect",x=x,y=top+height-34,width=20,height=20,rx=3,stroke_width="1.3")
                mark("path",d=f"M{x+6} {top+height-20}h8",opacity=".7")
        root.insert(2,defs)
        root.insert(3,motif)
    root.set("height",str(height))
    root.set("viewBox",f"0 {top} {width} {height}")
    root.find("{http://www.w3.org/2000/svg}title").text={
        "header":"Currently building",
        "money":"Money Tracker — Android beta",
        "typing":"Typing Roguelite — prototype"
    }[kind]
    return ET.tostring(root,encoding="unicode")
if __name__=="__main__":
    target=ROOT/'assets/building'
    target.mkdir(parents=True,exist_ok=True)
    for mobile in (False,True):
        suffix="-mobile" if mobile else ""
        for kind in ("header","money","typing"):
            (target/f"terminal-{kind}{suffix}.svg").write_text(terminal_segment(kind,mobile),encoding="utf-8")
