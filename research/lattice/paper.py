import re,subprocess
from pathlib import Path
s=Path('README.md').read_text().replace('![Comparison of the manual landmarks and the exact lattice](comparison.png)','![](comparison.png){width=100%}')
s=re.sub('(?=^## [2-3]\\.)',lambda m:'\\newpage\n\n',s,flags=re.M)
subprocess.run(['pandoc','-f','markdown','-H','header.tex','-V','geometry:margin=0.77in','-V','fontsize=10pt',
                '-V','colorlinks=true','-V','urlcolor=deep','-o','lattice.pdf'],input=s,text=True,check=True)
