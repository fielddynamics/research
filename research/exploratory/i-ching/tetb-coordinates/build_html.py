"""Build a self-contained report from the checked Markdown, SVGs and atlas."""
import base64
import html
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent
body = subprocess.check_output(
    ["pandoc", "-f", "gfm+tex_math_dollars", "--mathml", "--no-highlight", "--wrap=none",
     "-t", "html5", "README.md"], cwd=root, text=True)
if 'class="math display"' not in body and '<math' not in body:
    raise ValueError('Expected MathML')


def uri(name, mime):
    return 'data:' + mime + ';base64,' + base64.b64encode((root/name).read_bytes()).decode()


def asset(match):
    name = match.group(1)
    if name.startswith(("https://", "#")):
        return match.group()
    if name == 'atlas.html':
        return 'href="#atlas"'
    if name == 'synthesis.html':
        return 'href="#top"'
    return 'download="' + name + '" href="' + uri(name,'application/octet-stream') + '"'


body = re.sub(r'href="([^"]+)"',asset,body)
body = re.sub(r'src="(figures/[^"]+)"',lambda m:'src="'+uri(m[1],'image/svg+xml')+'"',body)
body = body.replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
atlas = html.escape((root/'atlas.html').read_text(),quote=True)
embed = f'''<aside id="atlas"><iframe title="Hexagram coordinates in 3D" srcdoc="{atlas}"
onload="this.style.height=this.contentDocument.body.offsetHeight+32+'px';
new ResizeObserver(()=>this.style.height=this.contentDocument.body.offsetHeight+32+'px').observe(this.contentDocument.body)"></iframe></aside>'''
body = body.replace('<h2 id="8-',embed+'<h2 id="8-')
body = re.sub('<p><a href="#top">.*?</p>','',body,count=1)
head = """<!doctype html>
<html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hexagram coordinates for the TetB chamber · Field Dynamics</title>
<style>
*{box-sizing:border-box}html{scroll-padding-top:15px}body{margin:auto;color:#19364a;font:18px/1.68 Georgia,serif;background:#fcfcf9}
main{max-width:890px;margin:30px auto 80px;padding:0 24px}
header{background:#133349;color:#fff;padding:18px 6vw;display:flex;gap:15px;justify-content:space-between;flex-wrap:wrap;align-items:center}
header,nav,h2,h3,table,main>p:first-of-type{font-family:system-ui,sans-serif}
header,main>p:first-of-type{font-size:12px;letter-spacing:.11em;text-transform:uppercase}
nav{display:flex;gap:19px;flex-wrap:wrap;font-size:14px;text-transform:none;letter-spacing:0}nav a{color:#e7f5f2}
a{color:#026c67;text-underline-offset:3px}main>p:first-of-type{color:#056660}
h1{font:normal clamp(34px,5vw,55px)/1.1 Georgia;margin:42px 0 20px}
main>p:nth-of-type(3){background:#e7f3f0;border-left:4px solid #00695f;padding:18px 24px}
h2{font-size:clamp(23px,3.7vw,29px);line-height:1.22;margin:50px 0 19px;border-top:1px solid #a8bebd;padding-top:22px}
h3{font-size:20px}img{width:100%;height:auto;display:block;margin:28px auto;background:white;border:1px solid #d0dfdf}
table{width:100%;border-collapse:collapse;background:white;font-size:14px}td,th{padding:8px 10px;text-align:left;border-bottom:1px solid #dce6eb;white-space:nowrap}
th{background:#14374b;color:#fff}tr:nth-child(even){background:#f1f5f5}
.scroll,pre,math[display=block]{overflow-x:auto;max-width:100%}math[display=block]{padding:15px 0;color:#006558}
pre{background:#133349;color:#f4f9fd;font-size:15px;padding:14px 18px}
aside{width:min(1110px,96vw);position:relative;left:50%;transform:translateX(-50%);background:#f7f7f1}
iframe{width:100%;height:1030px;display:block;border:0}
@media(max-width:570px){main{padding:0 17px}body{font-size:17px}nav{gap:10px}img{margin:15px 0}}
@media print{header,aside{display:none}body{font-size:11pt}main{padding:0}h2,h3{break-after:avoid}img,table{break-inside:avoid}}
</style>
<body id="top"><header><b>Field dynamics &nbsp; / &nbsp; Exploratory research</b><nav>
<a href="#3-the-five-shells-and-the-twelve-buried-contacts">Shells</a>
<a href="#5-two-rank-17-constructions-disagree">Pairings</a>
<a href="#atlas">Interactive atlas ↓</a>
<a href="#8-reproduce-the-study">Data</a></nav></header><main>"""
(root/'synthesis.html').write_text(head+body+'</main></body></html>\n')
