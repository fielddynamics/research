from pathlib import Path
import subprocess, shutil
root=Path(__file__).resolve().parent
work=root/'build'
work.mkdir(exist_ok=True)
s=(root/'analysis.md').read_text()
tex=subprocess.check_output(['pandoc','-f','markdown','-t','latex','--wrap=none'],input=s,text=True)
for label,section in [('What the angular','02 / PORT GEOMETRY'),
                      ('Derivation and independent','03 / ANGULAR MOMENTS'),
                      ('A clock field','04 / SPHERICAL SOURCES'),
                      ('From a rate','05 / DYNAMICAL RESPONSE'),
                      ('A controlled','06 / MEASUREMENT')]:
    pos=tex.index(r'\subsection{'+label)
    tex=tex[:pos]+r'\clearpage\renewcommand{\partname}{'+section.replace(' / ',r' \quad / \quad ')+r'}'+'\n'+tex[pos:]
tex=tex.replace(r'\begin{longtable}',r'\begingroup\small\sffamily\begin{longtable}').replace(r'\end{longtable}',r'\end{longtable}\endgroup')
tex=tex.replace(r'\textbf{What the comparison establishes.',r'\input{response}'+'\n'+r'\textbf{What the comparison establishes.')
shutil.copy(root/'response.tex',work/'response.tex')
(work/'analysis.tex').write_text(tex)
shutil.copy(root/'report.tex',work/'report.tex')
for _ in range(2):
    subprocess.run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','report.tex'],cwd=work,check=True,stdout=(work/'compile.txt').open('w'))
shutil.copy(work/'report.pdf',root/'GFD-clock-and-circulation.pdf')
