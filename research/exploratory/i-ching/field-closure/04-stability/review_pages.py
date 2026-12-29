from pathlib import Path
import fitz
from PIL import Image
d=fitz.open('GFD-signed-aperture-stability.pdf')
sheet=Image.new("RGB",(3*372,((len(d)+2)//3)*522),'#eeeeee')
for i,p in enumerate(d):
 pix=p.get_pixmap(matrix=fitz.Matrix(.61,.61))
 sheet.paste(Image.frombytes("RGB",(pix.width,pix.height),pix.samples),((i%3)*372,(i//3)*522))
 print(i+1,len(p.get_text()),len(p.get_links()))
sheet.save("build/pages.png")
