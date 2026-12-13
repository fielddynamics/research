import re,subprocess
from pathlib import Path
s=Path('README.md').read_text().replace('![Two shell responses and radius between vertices](shells.png)','![](shells.png){width=100%}')
s=re.sub('(?=^## [1-4]\\.)',lambda m:'\\newpage\n\n',s,flags=re.M)
subprocess.run(['pandoc','-f','markdown','-H','header.tex','-V','geometry:margin=0.77in','-V','fontsize=10pt',
                '-V','colorlinks=true','-V','urlcolor=deep','-o','shells.pdf'],input=s,text=True,check=True)
