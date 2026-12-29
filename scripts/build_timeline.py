"""Build the profile's linked dev timeline segments (standard library only).
Year labels follow public repository creation metadata, not graduation/release
dates or claims about when Jake first learned a language.
"""
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
ROWS=[
("flask-activity","2025","Python + Flask web exercises.",["Python + Flask","web exercises."]),
("DAR-LTCMS","2026","Laravel + PostgreSQL workflows for DAR.",["Laravel + PostgreSQL","workflows for DAR."]),
("wordspace","","React interfaces, typing feedback and local drafts.",["React interfaces, typing","feedback and local drafts."]),
("typing-roguelite","","Godot combat, upgrades and game balance.",["Godot combat, upgrades","and game balance."]),
("budget-tracker","","Flutter, state management and local data.",["Flutter, state management","and local data."])
]
STYLE="""
text{font-family:ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace}
.ink{fill:#1f2328}.muted{fill:#59636e}.name{fill:#0969da}.line{stroke:#d1d9e0;stroke-width:1}.node{fill:#fff;stroke:#8c959f;stroke-width:1.5}.prompt{fill:#1a7f37}
@media(prefers-color-scheme:dark){.ink{fill:#e6edf3}.muted{fill:#9ba6b2}.name{fill:#79c0ff}.line{stroke:#30363d}.node{fill:#0d1117;stroke:#6e7681}.prompt{fill:#3fb950}}
"""
def text(value,x,y,size,cls="ink",bold=False):
    weight=' font-weight="600"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}"{weight}>{escape(value)}</text>'
def svg(w,h,body,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title><style>{STYLE}</style>{body}</svg>'
def build(mobile=False):
    width=400 if mobile else 880
    suffix="-mobile" if mobile else ""
    header=text("$",20 if mobile else 28,30,16,"prompt")
    header+=text("dev timeline",43 if mobile else 51,30,16)
    (ROOT/"assets/timeline"/f"header{suffix}.svg").write_text(svg(width,46,header,"Dev timeline"),encoding="utf-8")
    for i,(repo,year,description,mobile_lines) in enumerate(ROWS):
        h=100 if mobile else 78
        axis=68 if mobile else 110
        left=91 if mobile else 138
        body=text(year,12 if mobile else 28,29,12,"muted")
        y1=27 if i==0 else 0
        y2=27 if i==len(ROWS)-1 else h
        body+=f'<path d="M{axis} {y1}V{y2}" class="line"/><circle cx="{axis}" cy="26" r="4" class="node"/>'
        body+=text(repo,left,31,17 if mobile else 20,"name",True)
        for j,line in enumerate(mobile_lines if mobile else [description]):
            body+=text(line,left,58+j*20,14 if mobile else 16,"muted")
        (ROOT/"assets/timeline"/f"{repo}{suffix}.svg").write_text(svg(width,h,body,repo+" — "+description),encoding="utf-8")
if __name__=="__main__":
    (ROOT/"assets/timeline").mkdir(parents=True,exist_ok=True)
    build();build(True)
