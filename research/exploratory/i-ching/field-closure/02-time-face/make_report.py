"""Build the PDF from the accompanying notes with Pandoc and pdfLaTeX."""
import re, subprocess, shutil
from pathlib import Path
root = Path(__file__).resolve().parent
work = root/'build'
work.mkdir(exist_ok=True)
for folder,breaks in [('time',('How an incident','Does the existing','A single-face')),('capacity',('A bound for',)),('inventory',('How much inventory','Why physical mass'))]:
    src = (root/folder/'README.md').read_text()
    src=re.sub(r'\[([^\]]+)\]\((?!https:)[^)]*\)',r'\1',src)
    tex=subprocess.check_output(['pandoc','-f','markdown','-t','latex','--wrap=none'],input=src,text=True)
    for a,b in [('ε',r'\(\epsilon\)'),('η',r'\(\eta\)'),('α',r'\(\alpha\)'),('−','-')]:
        tex=tex.replace(a,b)
    for label in breaks:
        tex=tex.replace('\\subsection{'+label,'\\clearpage\n\\subsection{'+label)
    tex=tex.replace(r'\begin{longtable}',r'\begingroup\small\sffamily\begin{longtable}').replace(r'\end{longtable}',r'\end{longtable}\endgroup')
    (work/(folder+'.tex')).write_text(tex)
shutil.copy(root/'report.tex',work/'report.tex')
for _ in range(2):
    subprocess.run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','report.tex'],cwd=work,check=True,stdout=(work/'compile.txt').open('w'))
shutil.copy(work/'report.pdf',root/'GFD-TIME-face.pdf')
