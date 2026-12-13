import re,subprocess
from pathlib import Path
s=Path('README.md').read_text().replace('![Selected sites and ranks on invariant inputs](recovery.png)','![](recovery.png){width=94%}')
s=re.sub('(?=^## [1-3]\\.)',lambda m:'\\newpage\n\n',s,flags=re.M)
subprocess.run(['pandoc','-f','markdown','-H','header.tex','-V','geometry:margin=0.77in','-V','fontsize=10pt',
                '-V','colorlinks=true','-V','urlcolor=deep','-o','recovery.pdf'],input=s,text=True,check=True)
