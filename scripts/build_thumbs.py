"""Compose SoccerFunnyMots thumbnails (1080x1920) from Flow images plus text layers, then render
them with headless Chrome so Poppins 900 and the colour emoji match the video.

Usage:  python -I build_thumbs.py <06_thumbnails dir> [--out <05_render dir>]
Reads <dir>/thumbs.json:
{
  "A_hug": {
    "image": "raw/A_hug.jpg", "position": "center 70%", "shade": true,
    "layers": [
      {"text": "MESSI 🐐", "color": "y", "top": 150, "size": 210},
      {"text": "KINDEST GOAT<br>EVER 🤍😇", "color": "w", "top": 390, "size": 108},
      {"text": "“love u Leo”", "color": "m", "top": 1700, "size": 96, "rotate": -6, "left": 300},
      {"text": "2007 🛁", "color": "w", "top": 70, "size": 96, "pill": true}
    ]
  }
}
color: y = yellow #FFE14D, w = white, m = magenta #FF4FD8 (the dialogue colours).
pill = black capsule behind the text (labels such as years).  shade = dark gradient at the top.
Writes <dir>/thumb_<name>.png and copies each one to --out if given.
"""
import json, os, shutil, subprocess, sys

CHROME_PATHS = [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"]
COLORS = {"y": "#FFE14D", "w": "#fff", "m": "#FF4FD8"}

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@800;900&display=block');
@font-face{font-family:"Emoji";src:local("Segoe UI Emoji"),local("Apple Color Emoji"),local("Noto Color Emoji");}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.t{position:absolute;left:0;right:0;text-align:center;font-family:Poppins,"Emoji";font-weight:900;
   line-height:1.0;letter-spacing:-1px;white-space:nowrap;
   text-shadow:6px 6px 0 #000,-6px 6px 0 #000,6px -6px 0 #000,-6px -6px 0 #000,
               0 8px 0 #000,0 -8px 0 #000,8px 0 0 #000,-8px 0 0 #000,0 14px 30px rgba(0,0,0,.6)}
.pill{display:inline-block;background:rgba(0,0,0,.78);border-radius:60px;padding:14px 44px 20px;text-shadow:none}
.shade{position:absolute;left:0;right:0;top:0;height:760px;background:linear-gradient(rgba(0,0,0,.55),rgba(0,0,0,0))}
"""


def layer_html(L):
    style = (f"top:{L['top']}px;font-size:{L['size']}px;color:{COLORS.get(L.get('color', 'w'), L.get('color'))};"
             f"left:{L.get('left', 0)}px;right:{L.get('right', 0)}px;")
    if L.get("rotate"):
        style += f"transform:rotate({L['rotate']}deg);"
    inner = f"<span class='pill'>{L['text']}</span>" if L.get("pill") else L["text"]
    return f"<div class='t' style='{style}'>{inner}</div>"


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    d = os.path.abspath(sys.argv[1])
    out = os.path.abspath(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else None
    chrome = next((p for p in CHROME_PATHS if os.path.exists(p)), None) or sys.exit("Chrome not found")
    spec = json.load(open(os.path.join(d, "thumbs.json"), encoding="utf-8"))
    os.makedirs(os.path.join(d, "_html"), exist_ok=True)
    for name, t in spec.items():
        body = (f"<div class='bg' style=\"background-image:url('{t['image']}');"
                f"background-position:{t.get('position', 'center')}\"></div>")
        if t.get("shade"):
            body += "<div class='shade'></div>"
        body += "".join(layer_html(L) for L in t["layers"])
        html = os.path.join(d, f"_{name}.html")
        with open(html, "w", encoding="utf-8") as f:
            f.write(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head>"
                    f"<body>{body}</body></html>")
        png = os.path.join(d, f"thumb_{name}.png")
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--user-data-dir={os.path.join(d, '_html', 'chrome')}",
                        "--window-size=1080,1920", "--virtual-time-budget=6000",
                        f"--screenshot={png}", "file:///" + html.replace(os.sep, "/")],
                       check=True, capture_output=True)
        if out:
            shutil.copy(png, out)
        print(name, "->", png)


if __name__ == "__main__":
    main()
