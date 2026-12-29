from pathlib import Path
import subprocess, shutil
root=Path(__file__).resolve().parent
work=root/'build'
work.mkdir(exist_ok=True)
s=(root/'analysis.md').read_text()
tex=subprocess.check_output(['pandoc','-f','markdown','-t','latex','--wrap=none'],input=s,text=True)
for label,section in [('What the three','02 / MEASUREMENTS AND RELAXATION'),
                      ('An exact periodic','03 / ROTATING FRAME'),
                      ('A certified growing','04 / STABILITY BOUNDARIES'),
                      ('What happens in the nonlinear','05 / DYNAMICAL TESTS'),
                      ('What happens to the suffix','06 / SUFFIX MEASUREMENTS'),
                      ('A test that couples','07 / DEPTH AND TIME')]:
    pos=tex.index(r'\subsection{'+label)
    tex=tex[:pos]+r'\clearpage\renewcommand{\partname}{'+section.replace(' / ',r' \quad / \quad ')+r'}'+'\n'+tex[pos:]
tex=tex.replace(r'\begin{longtable}',r'\begingroup\small\sffamily\begin{longtable}').replace(r'\end{longtable}',r'\end{longtable}\endgroup')
(work/'analysis.tex').write_text(tex)
shutil.copy(root/'report.tex',work/'report.tex')
for _ in range(2):
    subprocess.run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','report.tex'],cwd=work,check=True,stdout=(work/'compile.txt').open('w'))
shutil.copy(work/'report.pdf',root/'GFD-signed-aperture-stability.pdf')
