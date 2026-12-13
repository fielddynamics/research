import re,subprocess
from pathlib import Path
s=Path('README.md').read_text().replace('![Three rays on the equipotential](radii.png)','![](radii.png){width=100%}')
s=re.sub('(?=^## [1-5]\\.)',lambda m:'\\newpage\n\n',s,flags=re.M)
subprocess.run(['pandoc','-f','markdown','-H','header.tex','-V','geometry:margin=0.77in','-V','fontsize=10pt',
                '-V','colorlinks=true','-V','urlcolor=deep','-o','contours.pdf'],input=s,text=True,check=True)
