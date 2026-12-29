from pathlib import Path
import re,subprocess,shutil
root=Path(__file__).resolve().parent
work=root/'build'
work.mkdir(exist_ok=True)
for name,sections in [('cube',['The parity gate','How much of a hexagram','What a second']),('clock',['Exact phase response','Which Pascal']),('native',['Why a signed','Finite-time measurements'])]:
    s=(root/name/'README.md').read_text()
    s=re.sub(r'\[([^\]]*)\]\((?!https:)[^)]*\)',r'\1',s)
    tex=subprocess.check_output(['pandoc','-f','markdown','-t','latex','--wrap=none'],input=s,text=True)
    for label in sections:
        pos=tex.index(r'\subsection{'+label)
        tex=tex[:pos]+r'\clearpage'+'\n'+tex[pos:]
    tex=tex.replace(r'\begin{longtable}',r'\begingroup\small\sffamily\begin{longtable}').replace(r'\end{longtable}',r'\end{longtable}\endgroup')
    (work/(name+'.tex')).write_text(tex)
shutil.copy(root/'report.tex',work/'report.tex')
for _ in range(2):
    subprocess.run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','report.tex'],cwd=work,check=True,stdout=(work/'compile.txt').open('w'))
shutil.copy(work/'report.pdf',root/'GFD-hexagram-closure.pdf')
