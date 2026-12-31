mkdir -p pages
pdftoppm -scale-to 560 -png ../../GFD-Circulation-in-the-Octahedral-Core.pdf pages/p
python - <<'PY'
from PIL import Image
from pathlib import Path
pages=sorted(Path('pages').glob('p-*.png'))
for n in range(0,len(pages),9):
 c=Image.new('RGB',(3*379,3*566),'#cccccc')
 for i,p in enumerate(pages[n:n+9]):
  c.paste(Image.open(p),(i%3*379,i//3*566))
 c.save(f'view{n}.jpg',quality=91)
PY
