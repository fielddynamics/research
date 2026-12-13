"""Build the combined research note with Pandoc and pdfLaTeX after Tests 63 and 64."""
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

REPORTS = Path(__file__).resolve().parent
LAB = REPORTS.parent
FIRST = LAB / "test-63-walsh-binding"
SECOND = LAB / "test-64-core-energy"


def manuscript():
    p = (FIRST / "README.md").read_text()
    q = (SECOND / "README.md").read_text()
    text = (p[:p.index("**Completed")] + p[p.index("## Hypothesis"):p.index("## Reproduction")]
            + "\n\\clearpage\n\n" + q.splitlines()[0] + "\n\n"
            + q[q.index("**Result."):q.index("![Parity")] + q[q.index("## 1."):q.index("Run **python")])
    text = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", text)
    for heading in ["## Observations", "## 2.", "## 3.", "## 5."]:
        text = text.replace(heading, "\n\\clearpage\n\n"+heading)
    text = text.replace("## Observations", "## How well did the inversion predict binding?")
    return text.replace("−", r"\ensuremath{-}") + """

## Data and replication

Mass excesses and marginal uncertainties from AME2020, M. Wang et al., Chinese Physics C **45**, 030003 (2021), DOI 10.1088/1674-1137/abddaf. The companion archive includes the input extracts, Python checks and numerical results for both tests. The same AME2020 values occur in earlier investigations in the Shell Closure Lab. All analyses here are retrospective.
"""


TEMPLATE = r"""
\documentclass[11pt]{article}
\usepackage[paperwidth=8.6in,paperheight=11.7in,margin=.85in,top=.92in,bottom=.9in,headheight=16pt]{geometry}
\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb,lmodern,xcolor,longtable,booktabs,array,calc,fancyhdr,titlesec,hyperref}
\definecolor{ink}{HTML}{132C46}
\definecolor{teal}{HTML}{007C77}
\setlength\parindent{0pt}
\setlength\parskip{6pt}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\color{teal}\sffamily\bfseries FIELD DYNAMICS\quad / \quad SHELL CLOSURE LAB}
\fancyhead[R]{\color{teal}\sffamily TESTS 63 + 64}
\fancyfoot[L]{\small\sffamily\color{teal}WALSH MODES AND NUCLEAR BINDING\quad / \quad RESEARCH NOTE}
\fancyfoot[R]{\sffamily\thepage}
\setcounter{secnumdepth}{-1}
\titleformat{\section}{\color{ink}\sffamily\LARGE\bfseries}{}{0pt}{}
\titleformat{\subsection}{\color{teal}\sffamily\Large\bfseries}{}{0pt}{}
\renewcommand\arraystretch{1.18}
\providecommand{\tightlist}{\setlength\itemsep{0pt}\setlength\parskip{0pt}}
\usepackage{pdfpages}
\begin{document}
\includepdf[pages=1]{chart.pdf}
\color{ink}
\setcounter{page}{2}
\input{body}
\end{document}
"""


def build():
    with TemporaryDirectory() as tmp:
        path = Path(tmp)
        shutil.copyfile(SECOND / "walsh-mev.pdf", path / "chart.pdf")
        (path / "report.tex").write_text(TEMPLATE)
        subprocess.run(["pandoc", "-t", "latex", "-o", "body.tex"], input=manuscript(),
                       text=True, cwd=path, check=True)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "report.tex"],
                       cwd=path, check=True)
        shutil.copyfile(path / "report.pdf", REPORTS / "walsh-mev-63-64.pdf")


if __name__ == "__main__":
    build()
