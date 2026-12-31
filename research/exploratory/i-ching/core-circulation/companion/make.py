from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text().split('% Save the actual shipped')[0]
s=s.replace('@@SERIES@@','Gravity Field Dynamics').replace('@@TITLE@@','Circulation in the Octahedral Core').replace('@@AUTHOR@@','GFD Research Companion').replace('Volume @@VOL@@','Companion')
s=s.replace('\\recordbodytrue','').replace('\\recordbodyfalse','')
s+=r'''
\newcommand{\partrow}[3]{\par\vspace{5pt plus 1fil}{\sffamily\bfseries\color{ink}\hyperref[#1]{#2}\hfill{\small\color{accent}\hyperref[#1]{p.~\pageref*{#1}}}\par}
\vspace{2pt}{\color{soft!55}\hrule height .45pt}\nobreak #3\par}
\newcommand{\sect}[3]{\clearpage\phantomsection\label{#1}\pdfbookmark[1]{#3}{bm#1}\section*{#3}}
\newcommand{\cont}[1]{\clearpage\subsection*{#1}}
\newcommand{\fig}[3]{\par\vspace{6pt}\noindent\includegraphics[width=\linewidth]{art/#1.pdf}\par\nobreak{\small Figure #2. #3\par}\vspace{4pt}}
\newcommand{\crw}[2]{{\sffamily\small\color{ink}\contentsrow{#1}{#2}}}
\newcommand{\chap}[2]{\vspace{4pt}{\sffamily\bfseries\color{accent}\contentsrow{#1}{#2}}}
\newcommand{\rr}{\mathbb R}
\newcommand{\ff}{\mathbb F}
\newcommand{\itm}[1]{\textsf{\textbf{\color{ink}#1}}}
\newcommand{\code}[1]{\texttt{#1}}
\newcommand{\ex}[1]{\mathrm{e}^{#1}}
\begin{document}
\normalsize
\input{body}
\end{document}
'''
Path('book.tex').write_text(s)
